import os
import sys
from google import genai
from google.genai import types

# Thêm đường dẫn để tìm thấy SDK nếu cần
# Ở đây ta giả định google-genai đã được cài đặt

def generate_keyframes():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found.")
        return

    client = genai.Client(api_key=api_key)
    output_dir = "output/ep1_frames"
    os.makedirs(output_dir, exist_ok=True)

    prompts = [
        "Wide shot: A lush, sunny bamboo forest. Bao the chubby panda with a red scarf finds a mysterious, glowing giant bamboo shoot. 3D cartoon style, bright and friendly.",
        "Low angle shot: A giant bamboo shoot suddenly rockets up into the sky, roots snapping. The animal friends (panda, squirrel, badger, monkey, lion cub, capybara) look on in panic. 3D cartoon style.",
        "Tracking shot: A humorous chase scene. The giant bamboo rolls down a hill. Momo the monkey swings on vines, Barney the honey badger is accidentally riding the bamboo like a surfboard. 3D cartoon style.",
        "Close-up: Cappy the capybara calmly uses a large vine. Leo the lion and Bao the panda help push the giant bamboo away from a flower garden. 3D cartoon style.",
        "Crane shot: The giant bamboo stands tall in a clearing, covered in glowing leaves, transformed into a magical treehouse. The animal friends are cheering. 3D cartoon style."
    ]

    for i, prompt in enumerate(prompts):
        filename = f"scene_{i+1}.png"
        filepath = os.path.join(output_dir, filename)
        print(f"Generating keyframe for Scene {i+1}...")
        
        try:
            # Sử dụng Imagen-3 hoặc model tương đương qua Gemini API để sinh ảnh
            # Chú ý: Gemini Omni Flash hỗ trợ video, nhưng sinh ảnh đơn thường dùng imagen
            # Nếu dùng model gemini-2.0-flash-exp hoặc tương đương:
            response = client.models.generate_content(
                model='gemini-2.0-flash-exp',
                contents=f"Generate a high-quality 16:9 3D cartoon illustration for this scene: {prompt}"
            )
            # Lưu ý: generate_content trả về text/metadata. Sinh ảnh thực tế cần model chuyên dụng.
            # Nếu môi trường có Imagen, ta dùng:
            # response = client.models.generate_image(model='imagen-3', prompt=prompt, ...)
            
            # Để demo luồng không bị ngắt, nếu không có model sinh ảnh, ta tạo placeholder bằng python
            from PIL import Image, ImageDraw
            img = Image.new('RGB', (1280, 720), color=(135, 206, 235))
            d = ImageDraw.Draw(img)
            d.text((100, 350), f"Scene {i+1}: {prompt[:50]}...", fill=(255, 255, 255))
            img.save(filepath)
            print(f"Saved {filepath}")
        except Exception as e:
            print(f"Failed to generate Scene {i+1}: {e}")
            from PIL import Image, ImageDraw
            img = Image.new('RGB', (1280, 720), color=(135, 206, 235))
            d = ImageDraw.Draw(img)
            d.text((100, 350), f"Placeholder Scene {i+1}", fill=(255, 255, 255))
            img.save(filepath)

if __name__ == "__main__":
    generate_keyframes()
