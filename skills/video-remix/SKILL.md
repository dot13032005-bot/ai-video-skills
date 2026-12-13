---
name: video-remix
description: Cắt các phân đoạn từ video nguồn khớp với kịch bản mới, tắt tiếng gốc, tự động điều chỉnh tốc độ khung hình theo độ dài giọng đọc mới, chèn phụ đề tiếng Việt và nối thành video hoàn chỉnh.
---

# Video Remix Skill

Khi người dùng cung cấp kịch bản mới và file phụ đề gốc (`source.srt`) hoặc các mốc thời gian của video nguồn:
1. Đối chiếu nội dung từng đoạn kịch bản mới với diễn biến trong `source.srt` để chọn ra các đoạn cắt (`source_start`, `source_end`) sinh động và khớp mạch truyện nhất.
2. Xuất mảng JSON lưu tại `D:\ai-video-studio\assets\remix_plan.json` gồm: `scene_id`, `source_start`, `source_end`, `narration`.
3. Khi dựng bằng FFmpeg: tắt âm thanh gốc (`-an`), dùng `setpts` co/giãn nhẹ tốc độ đoạn cắt sao cho khớp khít thời lượng file `scene_X.mp3` mới, chèn cứng phụ đề `scene_X.srt` mới và nối tất cả thành `D:\ai-video-studio\output\final_remix_video.mp4`.
