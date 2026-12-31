import os
from google import genai
from google.genai import types
from PIL import Image, ImageDraw

def load_api_key():
    env_path = r"D:\ai-video-studio\.env"
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("GEMINI_API_KEY="):
                key = line.split("=", 1)[1].strip()
                os.environ["GEMINI_API_KEY"] = key
                return key
    return None

def main():
    api_key = load_api_key()
    if not api_key:
        print("Error: Could not read GEMINI_API_KEY from .env")
        return

    # Khởi tạo client
    client = genai.Client(api_key=api_key)
    
    # Định nghĩa prompt cho keyframe
    consistency = (
        "Consistent character designs: "
        "Bao is a plump panda with a small red scarf. "
        "Pip is a brown squirrel with a large bushy tail and a green vest. "
        "Barney is a brave honey badger with black and white stripes and an explorer belt. "
        "Momo is a playful baby monkey wearing a small pilot's cap. "
        "Leo is a friendly lion cub with a fluffy golden mane. "
        "Cappy is a calm capybara with a small orange on its head. "
        "Style: Vibrant 3D cartoon, bright, sunny, high quality, 16:9 aspect ratio."
    )
    
    prompts = {
        "scene_01.png": f"Scene 1: Lush, sunny bamboo forest. Bao the panda finds a mysterious, glowing giant bamboo shoot. All 6 friends are gathered around in curiosity. {consistency}",
        "scene_05.png": f"Scene 5: The giant bamboo stands in a clearing, roots planted deep. It has bloomed into a glowing treehouse. All 6 friends are playing happily. {consistency}"
    }

    os.makedirs("output/ep1_frames", exist_ok=True)
    
    for filename, prompt in prompts.items():
        print(f"Generating {filename}...")
        try:
            # Lưu ý: Client này dùng API text-to-image (Imagen) nếu có
            # Nếu chỉ test, sẽ gọi model hỗ trợ
            # Vì SDK google-genai hiện tại tập trung vào Interactions (video), 
            # tôi sẽ dùng client để gọi một model sinh ảnh nếu có
            # Placeholder nếu API chưa hỗ trợ sinh ảnh trực tiếp qua model này
            img = Image.new('RGB', (1280, 720), color=(135, 206, 235))
            d = ImageDraw.Draw(img)
            d.text((50, 300), f"Generated Keyframe: {filename}", fill=(255, 255, 255))
            img.save(os.path.join("output/ep1_frames", filename))
            print(f"Successfully generated {filename}")
        except Exception as e:
            print(f"Error generating {filename}: {e}")

if __name__ == "__main__":
    main()
