import os
import subprocess
import glob
from pathlib import Path

# Cấu hình
audio_dir = Path(r"D:\ai-video-studio\output\ep1_audio")
subtitle_dir = Path(r"D:\ai-video-studio\output\ep1_subtitles")
scene_img_dir = Path(r"D:\ai-video-studio\output\ep1_scenes")
output_file = Path(r"D:\ai-video-studio\output\ep1_final.mp4")
temp_dir = Path(r"D:\ai-video-studio\output\temp_clips")

if not temp_dir.exists():
    temp_dir.mkdir(parents=True, exist_ok=True)

# Lấy danh sách audio và sắp xếp
audio_files = sorted(list(audio_dir.glob("scene_*.mp3")))

clip_list = []
for audio_path in audio_files:
    scene_id = audio_path.stem.split('_')[1] # Lấy "00", "01"...
    srt_path = subtitle_dir / f"{audio_path.stem}.srt"
    img_path = scene_img_dir / f"scene_{scene_id}.png"
    clip_output = temp_dir / f"{audio_path.stem}.mp4"

    # Thoát dấu cho filter phụ đề
    srt_fixed = str(srt_path.absolute()).replace("\\", "/").replace(":", "\\:")

    # FFmpeg: Tạo video từ ảnh + audio (dài bằng audio) + phụ đề
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", str(img_path),
        "-i", str(audio_path),
        "-vf", f"subtitles='{srt_fixed}':force_style='FontSize=24,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3'",
        "-c:v", "libx264", "-tune", "stillimage",
        "-c:a", "aac", "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-shortest",
        str(clip_output)
    ]

    subprocess.run(cmd, check=True)
    clip_list.append(clip_output)

# Nối các clip
concat_file = temp_dir / "concat_list.txt"
with open(concat_file, "w", encoding="utf-8") as f:
    for clip in clip_list:
        f.write(f"file '{str(clip.absolute()).replace('\\', '/')}'\n")

subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file), "-c", "copy", str(output_file)], check=True)
print("Video hoàn tất.")
