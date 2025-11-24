import os
from datetime import datetime
from shutil import copyfile

def rename_and_sort_images(input_folder, output_folder):
    image_files = [f for f in os.listdir(input_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp'))]

    if not image_files:
        print("Brak plików graficznych w podanym folderze.")
        return

    image_files.sort(key=lambda x: os.path.getmtime(os.path.join(input_folder, x)))

    for i, image_file in enumerate(image_files, start=1):
        original_path = os.path.join(input_folder, image_file)
        new_filename = f"{i:03d}.jpg"
        new_path = os.path.join(output_folder, new_filename)
        copyfile(original_path, new_path)
        # print(f"Przeniesiono {image_file} do {new_filename}")

if __name__ == "__main__":
    input_folder = r"C:\Users\kacpe\OneDrive\Pulpit\Images\Nieprzerobione"
    output_folder = r"C:\Users\kacpe\OneDrive\Pulpit\Images\Przerobine"
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    rename_and_sort_images(input_folder, output_folder)
