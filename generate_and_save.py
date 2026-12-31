#!/usr/bin/env python3
"""
generate_and_save.py

Generate images using Google Gemini/Imagen API (free tier) or MuAPI fallback,
and save results to D:\\ai-video-studio\\assets\\generated.

Configuration is read from .env in the same directory:
    GEMINI_API_KEY=your_google_ai_studio_key
    MUAPI_API_KEY=your_muapi_key   # optional fallback

Usage:
    python generate_and_save.py "A futuristic samurai in neon alley" --model gemini --filename ep01_scene01_border.png
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

# ── Resolve project root & output dir ────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_ROOT / "assets" / "generated"
ENV_FILE = PROJECT_ROOT / ".env"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_env(path: Path) -> dict:
    """Manually parse .env (no external dotenv dependency)."""
    env = {}
    if not path.exists():
        return env
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        env[key.strip()] = value.strip().strip('"').strip("'")
    return env


ENV = load_env(ENV_FILE)

# ── API key resolution ───────────────────────────────────────────────────────
# GEMINI_API_KEYS: comma-separated list of Google AI Studio keys (auto-rotate on 429).
# GEMINI_API_KEY: single key or comma-separated list (fallback).
_gemini_keys_raw = ENV.get("GEMINI_API_KEYS") or os.getenv("GEMINI_API_KEYS") or ""
if not _gemini_keys_raw:
    _gemini_keys_raw = ENV.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY") or ""

GEMINI_API_KEYS = [k.strip() for k in _gemini_keys_raw.split(",") if k.strip()]

# Round-robin cursor over the key list.
_gemini_cursor = 0


def _next_gemini_key() -> str:
    """Return the next Gemini API key, rotating on each call."""
    global _gemini_cursor
    if not GEMINI_API_KEYS:
        raise RuntimeError("GEMINI_API_KEY or GEMINI_API_KEYS not set in .env or environment.")
    key = GEMINI_API_KEYS[_gemini_cursor % len(GEMINI_API_KEYS)]
    _gemini_cursor += 1
    return key


MUAPI_API_KEY = ENV.get("MUAPI_API_KEY") or os.getenv("MUAPI_API_KEY")


# ── Google Gemini / Imagen helpers ───────────────────────────────────────────
GEMINI_BASE = "https://generativelanguage.googleapis.com/v1beta"

IMAGEN_MODEL = "gemini-2.5-flash-image"  # Google AI Studio image-capable model


def gemini_generate_image(prompt: str, model: str = IMAGEN_MODEL, aspect_ratio: str = "1:1") -> str:
    """Call Google AI Studio generateContent API and return the first image URL or base64 data.
    Automatically rotates through GEMINI_API_KEYS on HTTP 429 (quota exceeded).
    Supports two key formats:
      - AIzaSy...  -> query parameter ?key=
      - AQ.*       -> Bearer token in Authorization header"""
    if not GEMINI_API_KEYS:
        raise RuntimeError("GEMINI_API_KEY or GEMINI_API_KEYS not set in .env or environment.")

    import requests  # import locally so missing dep fails gracefully

    last_error = None
    tried_keys = 0
    max_keys = len(GEMINI_API_KEYS)

    while tried_keys < max_keys:
        api_key = _next_gemini_key()

        # Detect key format and build request accordingly
        if api_key.startswith("AIza"):
            # Traditional API key - query parameter
            url = f"{GEMINI_BASE}/models/{model}:generateContent?key={api_key}"
            headers = {"Content-Type": "application/json"}
        else:
            # OAuth access token (AQ.*) or other - Bearer token
            url = f"{GEMINI_BASE}/models/{model}:generateContent"
            headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}

        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {},
        }

        resp = requests.post(url, json=payload, headers=headers, timeout=120)

        if resp.status_code == 429:
            last_error = RuntimeError(f"Gemini API quota exceeded for key ending ...{api_key[-4:]}")
            tried_keys += 1
            continue

        if not resp.ok:
            raise RuntimeError(f"Gemini API error {resp.status_code}: {resp.text[:300]}")

        data = resp.json()
        candidates = data.get("candidates", [])
        if not candidates:
            raise RuntimeError(f"No candidates returned: {json.dumps(data)[:300]}")

        parts = candidates[0].get("content", {}).get("parts", [])
        for part in parts:
            if "inlineData" in part:
                return part["inlineData"].get("data", "")
            if "imageUrl" in part:
                return part["imageUrl"].get("url", "")

        raise RuntimeError(f"No image data in response: {json.dumps(data)[:300]}")

    # All keys exhausted
    raise last_error or RuntimeError("All Gemini API keys exceeded quota.")


def save_b64_image(b64_data: str, filename: str) -> Path:
    import base64

    out_path = OUTPUT_DIR / filename
    out_path.write_bytes(base64.b64decode(b64_data))
    return out_path


def download_url_image(url: str, filename: str) -> Path:
    import requests

    resp = requests.get(url, timeout=120)
    resp.raise_for_status()
    out_path = OUTPUT_DIR / filename
    out_path.write_bytes(resp.content)
    return out_path


# ── MuAPI fallback ───────────────────────────────────────────────────────────
MUAPI_BASE = "https://api.muapi.ai"


def muapi_generate_image(prompt: str, model: str = "nano-banana-pro", aspect_ratio: str = "1:1") -> str:
    """Call MuAPI and return the image URL."""
    if not MUAPI_API_KEY:
        raise RuntimeError("MUAPI_API_KEY not set in .env or environment.")

    import requests

    url = f"{MUAPI_BASE}/api/v1/{model}"
    payload = {
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
    }

    resp = requests.post(
        url,
        json=payload,
        headers={"Content-Type": "application/json", "x-api-key": MUAPI_API_KEY},
        timeout=120,
    )
    if not resp.ok:
        raise RuntimeError(f"MuAPI submit error {resp.status_code}: {resp.text[:300]}")

    data = resp.json()
    request_id = data.get("request_id") or data.get("id")
    if not request_id:
        # Some endpoints return result directly
        return data.get("outputs", [{}])[0].get("url", "") or data.get("url", "")

    # Poll for result
    poll_url = f"{MUAPI_BASE}/api/v1/predictions/{request_id}/result"
    for _ in range(60):
        time.sleep(2)
        poll = requests.get(
            poll_url,
            headers={"x-api-key": MUAPI_API_KEY},
            timeout=30,
        )
        if not poll.ok:
            continue
        result = poll.json()
        status = str(result.get("status", "")).lower()
        if status in ("completed", "succeeded", "success"):
            return result.get("outputs", [{}])[0].get("url", "") or result.get("url", "")
        if status in ("failed", "error"):
            raise RuntimeError(f"MuAPI generation failed: {result.get('error', 'unknown')}")

    raise RuntimeError("MuAPI polling timed out.")


# ── Main ─────────────────────────────────────────────────────────────────────
def main() -> int:
    parser = argparse.ArgumentParser(description="Generate image and save to assets/generated")
    parser.add_argument("prompt", help="Text prompt for image generation")
    parser.add_argument("--model", default="gemini", choices=["gemini", "muapi"],
                        help="Provider: gemini (default) or muapi")
    parser.add_argument("--filename", default=None,
                        help="Output filename (default: auto-generated)")
    parser.add_argument("--aspect-ratio", default="1:1",
                        help="Aspect ratio string (e.g. 16:9, 9:16, 1:1)")
    args = parser.parse_args()

    if not args.filename:
        safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in args.prompt[:40])
        args.filename = f"{safe}.png"

    out_path = OUTPUT_DIR / args.filename
    if out_path.exists():
        print(f"[WARN] File already exists, overwriting: {out_path}")

    try:
        if args.model == "gemini":
            result = gemini_generate_image(args.prompt, aspect_ratio=args.aspect_ratio)
            if result.startswith("http"):
                saved = download_url_image(result, args.filename)
            else:
                saved = save_b64_image(result, args.filename)
        else:
            image_url = muapi_generate_image(args.prompt, model="nano-banana-pro",
                                             aspect_ratio=args.aspect_ratio)
            saved = download_url_image(image_url, args.filename)

        print(f"[OK] Saved: {saved}")
        return 0

    except Exception as exc:  # noqa: BLE001
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
