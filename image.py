import base64
import os
import requests
import json

AI_API_BASE = "https://api.thucchien.ai"
AI_API_KEY = "sk-ojxRdEj9wP3mShvCQQyyXA"

def generate_image(aspect_ratio, image_path):
    response = requests.post(
        url=f"{AI_API_BASE}/images/generations",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {AI_API_KEY}"
        },
        data=json.dumps({
            "model": "imagen-4",
            "prompt": f"""
Tôi cần tạo một hình ảnh ví dụ minh hoạ. Hãy tạo 1 hình ảnh mô tả về một icon mô tả một doanh nghiệp, công ty. Style của hình ảnh nên theo diện icon, phù hợp để chèn vào 1 phần trong infographic

Yêu cầu của ảnh: một hình ảnh duy nhất minh hoạ, không đi kèm bất cứ ký tự hay chữ cái nào, hình ảnh nên thể hiện được nguy cơ của việc chia sẻ thông tin, dữ liệu cá nhân không kiểm soát, màu cho background là màu trắng
""",
            "n": 1,
            "aspect_ratio": aspect_ratio,
        })
    )


    if response.status_code == 200:
        result = response.json()
        os.makedirs(os.path.dirname(image_path), exist_ok=True)
        img = result["data"][0]


        b64_data = img["b64_json"]
        image_data = base64.b64decode(b64_data)


        with open(image_path, "wb") as f:
            f.write(image_data)


        print(f"✅ Saved image: {image_path}")


        return True
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
        return False

generate_image(
    aspect_ratio="1:1",
    image_path="./tmp8.png"
)