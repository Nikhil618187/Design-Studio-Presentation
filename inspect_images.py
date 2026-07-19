from PIL import Image
import os

images_dir = r"C:\Users\Nikhil\Desktop\PPT\images"
for f in sorted(os.listdir(images_dir)):
    if f.endswith(('.jpg', '.jpeg', '.png')):
        path = os.path.join(images_dir, f)
        with Image.open(path) as img:
            print(f"{f}: {img.width}x{img.height} (Aspect Ratio: {img.width/img.height:.2f})")
