import os, io
from PIL import Image
import rembg
from concurrent.futures import ThreadPoolExecutor

input_folder = r"C:\Users\Welcome\Downloads\New folder (5)"
output_folder = r"C:\Users\Welcome\Desktop\New folder"
os.makedirs(output_folder, exist_ok=True)

# ✅ Fast model load karo ek hi baar
session = rembg.new_session(model_name="u2netp")

def process_image(file_name):
    try:
        if file_name.lower().endswith(('.png', '.jpg', '.jpeg')):
            input_path = os.path.join(input_folder, file_name)
            output_path = os.path.join(output_folder, file_name)

            with open(input_path, "rb") as f:
                img_data = f.read()

            # ✅ Background remove with fast model
            result = rembg.remove(img_data, session=session)

            img = Image.open(io.BytesIO(result)).convert("RGBA")
            white_bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
            final_img = Image.alpha_composite(white_bg, img)

            final_img.convert("RGB").save(output_path, "JPEG")
            print(f"✅ {file_name} processed")
    except Exception as e:
        print(f"❌ Error: {file_name} – {e}")

# ⚡ MULTI-THREADING for speed
with ThreadPoolExecutor(max_workers=8) as executor:
    executor.map(process_image, os.listdir(input_folder))

print("\n🎉 Sab images ka background FAST MODE me white ho gaya!")

