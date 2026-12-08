from PIL import Image

# Characters that represent different intensities (light to dark)
ASCII_CHARS = ['@', '#', 'S', '%', '?', '*', '+', ';', ':', ',', '.']


# Resizing image
def resize_image(image, new_width=100):
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(aspect_ratio * new_width * 0.35)  # 0.55 adjusts for terminal aspect
    resized_image = image.resize((new_width, new_height))
    return resized_image


# Converting pixels to grayscale
def grayify(image):
    return image.convert("L")


# Map pixels to ASCII
def pixels_to_ascii(image):
    pixels = image.getdata()
    ascii_str = ''.join([ASCII_CHARS[pixel // 25] for pixel in pixels])
    return ascii_str


# Combining everything
def convert_image_to_ascii(image_path, output_width=100):
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"Unable to open image file. Error: {e}")
        return

    image = resize_image(image, output_width)
    image = grayify(image)
    ascii_str = pixels_to_ascii(image)

    # Format string into image width
    pixel_count = len(ascii_str)
    ascii_img = "\n".join([ascii_str[i:i + output_width] for i in range(0, pixel_count, output_width)])

    return ascii_img


if __name__ == "__main__":
    path = input("Enter path to image: ")
    output_width = int(input("Enter output width: ") or 100)
    ascii_art = convert_image_to_ascii(path, output_width)
    print(ascii_art)
    with open("ascii_output.txt", "w") as f:
        f.write(ascii_art)
