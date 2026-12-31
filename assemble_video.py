import os
import subprocess

def get_duration(file_path):
    result = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration", 
        "-of", "default=noprint_wrappers=1:nokey=1", file_path
    ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return float(result.stdout)

audio_dir = "output/ep1_audio"
audio_files = sorted([f for f in os.listdir(audio_dir) if f.endswith(".mp3")])

# Tạo danh sách ghép audio
with open("concat_audio.txt", "w", encoding="utf-8") as f:
    for audio in audio_files:
        f.write(f"file '{os.path.join(audio_dir, audio)}'\n")

# Ghép toàn bộ audio
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "concat_audio.txt", "-c", "copy", "temp_full_audio.mp3"])

total_duration = get_duration("temp_full_audio.mp3")
print(f"Total duration: {total_duration}s")

# Tính toán thời điểm chuyển cảnh (5 cảnh chia đều hoặc theo logic kịch bản)
# Cảnh 1: 0-15s, Cảnh 2: 15-30s, Cảnh 3: 30-50s, Cảnh 4: 50-70s, Cảnh 5: 70s-hết
# Tạo filter complex cho ffmpeg
# zoompan filter để tạo hiệu ứng chuyển động nhẹ
scenes = [
    ("output/ep1_frames/scene_1.png", 15),
    ("output/ep1_frames/scene_2.png", 15),
    ("output/ep1_frames/scene_3.png", 20),
    ("output/ep1_frames/scene_4.png", 20),
    ("output/ep1_frames/scene_5.png", total_duration - 70)
]

# Tạo video từ ảnh với hiệu ứng đơn giản
filter_str = ""
for i, (img, dur) in enumerate(scenes):
    filter_str += f"[{i}:v]scale=1280:720,setsar=1,fade=t=in:st=0:d=1,fade=t=out:st={dur-1}:d=1[v{i}];"

inputs = []
for img, dur in scenes:
    inputs.extend(["-loop", "1", "-t", str(dur), "-i", img])

v_concat = "".join([f"[v{i}]" for i in range(len(scenes))])
filter_str += f"{v_concat}concat=n={len(scenes)}:v=1:a=0[outv]"

cmd = [
    "ffmpeg", "-y"
] + inputs + [
    "-i", "temp_full_audio.mp3",
    "-filter_complex", filter_str,
    "-map", "[outv]", "-map", "len(scenes):a", # Audio là input cuối cùng
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
    "output/ep1_the_runaway_giant_bamboo.mp4"
]

# Sửa lại map audio trong lệnh ffmpeg
cmd = [
    "ffmpeg", "-y"
] + inputs + [
    "-i", "temp_full_audio.mp3",
    "-filter_complex", filter_str,
    "-map", "[outv]", "-map", f"{len(scenes)}:a",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "24", "-c:a", "aac",
    "output/ep1_the_runaway_giant_bamboo.mp4"
]

subprocess.run(cmd)
print("Video completed.")
