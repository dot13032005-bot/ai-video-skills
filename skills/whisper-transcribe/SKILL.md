---
name: whisper-transcribe
description: Trích xuất lời thoại kèm mốc thời gian chính xác ra file phụ đề .srt từ video hoặc âm thanh gốc bằng OpenAI Whisper trên Windows để làm cơ sở chọn cảnh cắt.
---

# Whisper Transcribe Skill

Khi người dùng cần lấy mốc thời gian và nội dung từ một file video nguồn (`D:\ai-video-studio\assets\source.mp4`), hãy xuất lệnh chạy Whisper cục bộ (không cần API key):
1. Cài đặt (nếu chưa có): `pip install -U openai-whisper`
2. Bóc băng xuất `.srt`:
   `whisper "D:\ai-video-studio\assets\source.mp4" --model base --output_format srt --output_dir "D:\ai-video-studio\assets"`
   *(Thêm `--language vi` nếu video nói tiếng Việt, hoặc `--language en` nếu nói tiếng Anh).*
3. Đọc file `D:\ai-video-studio\assets\source.srt` vừa tạo để đối chiếu từng đoạn nội dung và mốc giờ (`HH:MM:SS,mmm --> HH:MM:SS,mmm`) với kịch bản mới của người dùng.
