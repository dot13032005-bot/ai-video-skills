import os
import subprocess
from pathlib import Path

# Thư mục nguồn và đích
input_dir = Path(r"D:\ai-video-studio\output\ep1_audio")
output_dir = Path(r"D:\ai-video-studio\output\ep1_subtitles")

if not output_dir.exists():
    output_dir.mkdir(parents=True, exist_ok=True)

# Tìm các file scene_*.mp3
files = list(input_dir.glob("scene_*.mp3"))

# Sắp xếp theo tên cảnh (00 -> 16)
files.sort(key=lambda x: x.name)

if not files:
    print(f"Không tìm thấy file scene_*.mp3 nào trong {input_dir}")
else:
    whisper_exe = r"D:\ai-tools\whisper-env\Scripts\whisper.exe"

    for file in files:
        print(f"Đang xử lý {file.name}...")
        # Gọi whisper trực tiếp bằng file thực thi trong môi trường
        # Sử dụng model base, chạy trên CPU, xuất định dạng srt và json
        cmd = [
            whisper_exe,
            str(file),
            "--model", "base",
            "--device", "cpu",
            "--output_dir", str(output_dir),
            "--output_format", "all" # Xuất tất cả bao gồm srt, json, txt, vtt, tsv
        ]
        try:
            subprocess.run(cmd, check=True)
            print(f"Xong {file.name}")
        except subprocess.CalledProcessError as e:
            print(f"Lỗi khi xử lý {file.name}: {e}")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")

print("Hoàn thành quá trình chuyển văn bản cho Episode 1.")
