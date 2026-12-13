---
name: script-writer
description: Tạo kịch bản video ngắn theo từng cảnh (scene_id, narration, image_prompt, duration) xuất ra định dạng JSON chuẩn UTF-8 để dựng video tự động.
---

# Script Writer Skill

Khi người dùng yêu cầu viết kịch bản video ngắn (kể chuyện, thiếu nhi, kiến thức, review...), hãy chia kịch bản thành 4–6 cảnh ngắn (mỗi cảnh 6–10 giây) và xuất ra mảng JSON chuẩn với các trường:
- `scene_id`: Số thứ tự cảnh (1, 2, 3...)
- `narration`: Lời thoại tiếng Việt tự nhiên, ngắn gọn, có dấu đầy đủ.
- `image_prompt`: Câu lệnh tạo ảnh bằng tiếng Anh.
- `duration`: Thời lượng cảnh tính bằng giây (số nguyên).

## Quy tắc viết `image_prompt` (Bắt buộc áp dụng)
1. **Viết thành đoạn văn xuôi mạch lạc (2–3 câu)** như ghi chú của đạo diễn; **tuyệt đối không** liệt kê chuỗi từ khóa rời rạc ngăn cách bằng dấu phẩy (ví dụ: không viết `cute squirrel, watercolor, 4k, 16:9`).
2. **Đủ các yếu tố cốt lõi theo thứ tự:**
   - **Subject (Chủ thể):** Mô tả cụ thể nhân vật/vật thể chính (tuổi, ngoại hình, trang phục, biểu cảm) và giữ nhất quán mô tả nhân vật xuyên suốt mọi cảnh.
   - **Action / State (Hành động/trạng thái):** Nhân vật đang làm gì hoặc tương tác thế nào trong cảnh.
   - **Setting / Context (Bối cảnh/thời điểm):** Không gian, chi tiết hậu cảnh, thời gian trong ngày hoặc mùa.
   - **Lighting, Camera & Style (Ánh sáng, góc máy & phong cách):** Hướng sáng, góc nhìn/khung hình và chất liệu nghệ thuật (ví dụ: tranh minh họa sách thiếu nhi màu nước ấm áp), kết thúc bằng bố cục khung hình rộng 16:9 (`in a wide 16:9 composition`).
3. **Lưu ý:** Nội dung `image_prompt` không chứa chữ viết/phụ đề chèn trong ảnh.
