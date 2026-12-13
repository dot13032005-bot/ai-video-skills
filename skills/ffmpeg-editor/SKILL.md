---
name: ffmpeg-editor
description: Cắt đoạn video theo mốc thời gian, chuẩn hóa độ phân giải/FPS, điều chỉnh tốc độ khung hình, chèn phụ đề cứng và ghép nối video bằng FFmpeg trên Windows PowerShell.
---

# FFmpeg Video Editor Skill

Khi cần cắt, chỉnh sửa hoặc ghép nối video cục bộ bằng FFmpeg trên Windows:
1. Cắt đoạn theo mốc thời gian: `ffmpeg -y -ss <start> -to <end> -i "<input>" -an -c:v libx264 -r 30 -pix_fmt yuv420p "<output>"`
2. Chuẩn hóa khung hình ngang 16:9 (`1920x1080`) hoặc dọc 9:16 (`1080x1920`) bằng bộ lọc `scale` + `pad` để tránh lỗi khi ghép nhiều đoạn.
3. Co/giãn tốc độ hình ảnh khớp với thời lượng âm thanh mới bằng bộ lọc `setpts=<ratio>*PTS`.
4. Nối nhiều đoạn đã chuẩn hóa bằng `ffmpeg -y -f concat -safe 0 -i "concat_list.txt" -c copy "final.mp4"`.
