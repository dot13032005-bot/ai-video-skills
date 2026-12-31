import os, glob, subprocess, shutil

BASE = r"D:\ai-video-studio"
ASSETS_DIR = os.path.join(BASE, "assets")
AUDIO_DIR = os.path.join(BASE, "output", "ep1_audio")
TEMP_DIR = os.path.join(BASE, "output", "temp_clips")
OUT_VIDEO = os.path.join(BASE, "output", "ep1_the_runaway_giant_bamboo.mp4")

os.makedirs(TEMP_DIR, exist_ok=True)

exts = ("*.png", "*.jpg", "*.jpeg", "*.webp")
images = []
for ext in exts:
    images.extend(glob.glob(os.path.join(ASSETS_DIR, "**", ext), recursive=True))
images = sorted(set(images))

if not images:
    raise SystemExit("Khong tim thay file anh nao trong D:\\ai-video-studio\\assets! Hay kiem tra lai thu muc assets.")

audios = sorted(glob.glob(os.path.join(AUDIO_DIR, "scene_*.mp3")))
if not audios:
    raise SystemExit("Khong tim thay file audio trong D:\\ai-video-studio\\output\\ep1_audio!")

print(f"Tim thay {len(images)} anh va {len(audios)} file am thanh.")

def pick_image(audio_path, idx):
    name = os.path.basename(audio_path).lower()
    parts = name.split("_")
    if len(parts) >= 2:
        scene_tag = f"{parts[0]}_{parts[1]}"
        for img in images:
            if scene_tag in os.path.basename(img).lower():
                return img
    for char in ["bao", "pip", "barney", "momo", "leo", "cappy"]:
        if char in name:
            matches = [img for img in images if char in os.path.basename(img).lower()]
            if matches:
                return matches[idx % len(matches)]
    return images[idx % len(images)]

def get_duration(media_path):
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", media_path
    ]
    return float(subprocess.check_output(cmd).decode().strip())

clip_paths = []
for idx, aud in enumerate(audios):
    img = pick_image(aud, idx)
    dur = get_duration(aud) + 0.35
    frames = max(1, int(dur * 30))
    clip_out = os.path.join(TEMP_DIR, f"clip_{idx:02d}.mp4")
    print(f"[{idx+1}/{len(audios)}] {os.path.basename(aud)} ({dur:.2f}s) <- {os.path.basename(img)}")

    if idx % 2 == 0:
        zoom_expr = "min(zoom+0.0008,1.12)"
    else:
        zoom_expr = "max(1.12-0.0008*on,1.0)"

    vf = (
        f"scale=1280:720:force_original_aspect_ratio=decrease,"
        f"pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=black,"
        f"zoompan=z='{zoom_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1280x720:fps=30,"
        f"format=yuv420p"
    )

    cmd = [
        "ffmpeg", "-y", "-loop", "1", "-i", img, "-i", aud,
        "-vf", vf, "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", clip_out
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    clip_paths.append(clip_out)

concat_txt = os.path.join(TEMP_DIR, "concat.txt")
with open(concat_txt, "w", encoding="utf-8") as f:
    for c in clip_paths:
        f.write(f"file '{c.replace(os.sep, '/')}'\n")

subprocess.run([
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt,
    "-c:v", "libx264", "-preset", "fast", "-crf", "20",
    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT_VIDEO
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

shutil.rmtree(TEMP_DIR, ignore_errors=True)
total_dur = get_duration(OUT_VIDEO)
print(f"\nHOAN THANH! Video da xuat tai: {OUT_VIDEO} (Thoi luong: {total_dur:.1f}s)")
