from PIL import Image

# ASCII characters from dark to light
ASCII_CHARS = "@#S%?*+;:,."

def resize_image(image, new_width=100):
    width, height = image.size
    ratio = height / width
    new_height = int(new_width * ratio * 0.55)
    return image.resize((new_width, new_height))

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image):
    pixels = image.getdata()
    ascii_str = ""
    for pixel in pixels:
        ascii_str += ASCII_CHARS[pixel // 25]
    return ascii_str

def image_to_ascii(image_path):
    try:
        image = Image.open(image_path)
    except:
        print("❌ Image not found")
        return

    image = resize_image(image)
    image = grayify(image)

    ascii_str = pixels_to_ascii(image)

    img_width = image.width
    ascii_img = ""
    for i in range(0, len(ascii_str), img_width):
        ascii_img += ascii_str[i:i + img_width] + "\n"

    print(ascii_img)

    # Save to file
    with open("varun_dhawan_ascii.txt", "w") as f:
        f.write(ascii_img)

# 🔹 Replace with your downloaded image path
image_to_ascii("varun.jpg.jpg" \
"")
