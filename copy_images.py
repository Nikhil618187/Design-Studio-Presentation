import os
import shutil

src_dir = r"C:\Users\Nikhil\Downloads\Case Study"
dest_dir = r"C:\Users\Nikhil\Desktop\PPT\images"

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

files = os.listdir(src_dir)
for f in files:
    src_path = os.path.join(src_dir, f)
    # Fix the typo in animatoin-5.jpg while copying to keep naming uniform
    dest_name = f
    if f == "animatoin-5.jpg":
        dest_name = "animation-5.jpg"
    dest_path = os.path.join(dest_dir, dest_name)
    shutil.copy2(src_path, dest_path)
    print(f"Copied {f} to {dest_name}")
