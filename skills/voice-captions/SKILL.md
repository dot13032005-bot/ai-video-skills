---
name: voice-captions
description: Tao file am thanh giong doc va file phu de .srt tu script.json bang edge-tts.
---
# Quy trinh tao voice va phu de
1. Doc D:\ai-video-studio\assets\script.json.
2. Voi moi canh, chay lenh terminal:
   edge-tts --voice vi-VN-HoaiMyNeural --text "<loi thoai>" --write-media D:\ai-video-studio\assets\scene_<id>.mp3 --write-subtitles D:\ai-video-studio\assets\scene_<id>.srt
3. Kiem tra cac file .mp3 va .srt da xuat hien day du trong thu muc assets.
