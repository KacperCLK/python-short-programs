from PIL import Image, ImageDraw, ImageFont

def create_image(width, height, bg_color, text, font_size, output_file):
    # Tworzenie nowego obrazu z podanym kolorem tła
    image = Image.new("RGB", (width, height), bg_color)

    # Rysowanie na obrazie
    draw = ImageDraw.Draw(image)

    # Wybór fontu i rozmiaru
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except IOError:
        # Fallback jeśli Arial nie jest dostępny
        font = ImageFont.load_default()

    # Obliczanie bounding box tekstu, aby go wyśrodkować
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    text_x = (width - text_width) // 2
    text_y = (height - text_height) // 2

    # Dodanie tekstu do obrazu
    draw.text((text_x, text_y), text, font=font, fill="black")

    # Zapisanie obrazu do pliku JPG
    image.save(output_file, "JPEG")

def to_camel_case(text):
    # Zamień tekst na małe litery i podziel na słowa
    words = text.lower().split()
    # Pierwsze słowo zostawiamy w całości małe, pozostałe zamieniamy na CamelCase
    camel_case_text = words[0] + ''.join(word.capitalize() for word in words[1:])
    return camel_case_text

images = [
    # "Detal elewacji z płyt włókno-cementowych",
    # "Detal elewacji wentylowanej z pł cer",
    # "Detal elewacji z betonu architektonicznego",
    # "Kosztorys - rozwiązanie projektowe",
    # "Kosztorys - rozwiązanie zamienne--1",
    # "Kosztorys - rozwiązanie zamienne--2",
    # "Kosztorys - rozwiązanie zamienne--3",
    # "Kosztorys - rozwiązanie zamienne--4",
    "Elewacja wentylowana włókno-cem - przykład",
    "Elewacja wentylowana ceramiczna - przykład",
    "Elewacja Beton architektoniczny - przykład",
    "Elewacja lekka-mokra - przykład",
    "Elewacja Alukobond - przykład",
    "Elewacja wentylowana z elastolitem- przykład",
]

for image in images:
    create_image(
        width=600,
        height=300,
        bg_color="#f6f8ff",
        text=image,
        font_size=26,
        output_file=to_camel_case(image)+".jpg"
    )


