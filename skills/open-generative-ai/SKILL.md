---
name: open-generative-ai
description: Điều phối tạo ảnh và video AI qua local server Open Generative AI (cổng 3005) và quản lý file đầu ra tại assets/generated.
---

# Open Generative AI Skill

## Cấu hình hệ thống
- **Server URL:** `http://localhost:3005` (Cổng `3001` được giữ cố định cho `FreeLLMAPI`).
- **Thư mục lưu file đầu ra:** `D:\ai-video-studio\assets\generated`
- **Script hỗ trợ:** `D:\ai-video-studio\generate_and_save.py` (chỉ dùng khi đã cấu hình provider/key còn hạn mức).

## Quy trình thực hiện khi người dùng yêu cầu tạo ảnh/video
1. Kiểm tra xem cổng `3005` đã hoạt động chưa. Nếu chưa, nhắc người dùng chạy `npm run dev -- -p 3005` trong `D:\ai-tools\open-generative-ai`.
2. Tạo prompt tối ưu (nhân vật, bối cảnh, tỷ lệ khung hình) để người dùng tạo ảnh/asset trực tiếp trên giao diện `http://localhost:3005`, hoặc kiểm tra/xử lý các file đã xuất trong `D:\ai-video-studio\assets\generated`.
3. Đảm bảo mọi file ảnh/video đưa vào quy trình dựng đều nằm trong `D:\ai-video-studio\assets\generated` theo đúng quy ước đặt tên của dự án.
