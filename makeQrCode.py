import qrcode
from PIL import Image, ImageDraw, ImageFont

# Link do zakodowania w kodzie QR
link = "https://allegro.pl/oferta/the-ordinary-granactive-retinoid-2-emulsja-r-17682433858"
description = ""  # Ustaw na "" lub None, jeśli nie chcesz opisu

# Tworzenie instancji obiektu QRCode
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=6,
    border=0,
)

qr.add_data(link)
qr.make(fit=True)
qr_img = qr.make_image(fill='black', back_color='white').convert("RGB")

if description:  # jeśli opis istnieje i nie jest pusty
    # Wymiary QR
    qr_width, qr_height = qr_img.size

    # Czcionka i rozmiar
    font_path = "C:/Windows/Fonts/arial.ttf"
    font_size = 40
    font = ImageFont.truetype(font_path, font_size)

    # Obliczenie rozmiaru tekstu
    text_bbox = font.getbbox(description)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]

    # Nowy obraz z miejscem na tekst
    padding = 10
    total_height = qr_height + text_height + padding
    new_img = Image.new('RGB', (qr_width, total_height), 'white')
    draw = ImageDraw.Draw(new_img)

    # Rysowanie tekstu
    text_position = ((qr_width - text_width) // 2, 5)
    draw.text(text_position, description, font=font, fill='black')

    # Wklejenie QR pod tekstem
    new_img.paste(qr_img, (0, text_height + padding))
    output_img = new_img
else:
    # Jeśli brak opisu — użyj samego kodu QR
    output_img = qr_img

# Zapisanie obrazu
output_img.save("qrcode_with_description.png")
print("Kod QR został zapisany jako qrcode_with_description.png")
