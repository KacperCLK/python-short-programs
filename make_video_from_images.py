import cv2
import os
import time

def create_video(images_folder, output_video_path, fps=5):
    image_files = [f for f in os.listdir(images_folder) if f.endswith('.jpg') or f.endswith('.png')]
    image_files.sort()  # Upewnij się, że pliki są posortowane w odpowiedniej kolejności

    first_image = cv2.imread(os.path.join(images_folder, image_files[0]))
    height, width, _ = first_image.shape

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # Format kodeka wideo, można dostosować do preferencji
    video_writer = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

    start_time = time.time()  # Rozpocznij pomiar czasu

    for image_file in image_files:
        image_path = os.path.join(images_folder, image_file)
        frame = cv2.imread(image_path)
        video_writer.write(frame)

    video_writer.release()

    end_time = time.time()  # Zakończ pomiar czasu
    elapsed_time = end_time - start_time
    print(f"Czas wykonania funkcji create_video: {elapsed_time} sekundy")


if __name__ == "__main__":
    images_folder = r"C:\Users\kacpe\OneDrive\Pulpit\Python\pdf24_KC\tkinter_windows\Nowy folder"
    output_video_path = r"C:\Users\kacpe\OneDrive\Pulpit\Python\pdf24_KC\tkinter_windows\Nowy folder\video.mp4"
    create_video(images_folder, output_video_path)
