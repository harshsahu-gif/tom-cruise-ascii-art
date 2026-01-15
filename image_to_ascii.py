# Minor II Project
# ASCII Art using Image Processing

from PIL import Image


def draw(character, times):
    result = ""
    count = 0

    while count < times:
        result = result + character
        count = count + 1

    return result


def convert_pixel_to_ascii(pixel_value):

    if pixel_value < 30:
        return "@"
    elif pixel_value < 60:
        return "%"
    elif pixel_value < 90:
        return "#"
    elif pixel_value < 120:
        return "*"
    elif pixel_value < 150:
        return "+"
    elif pixel_value < 180:
        return "="
    elif pixel_value < 210:
        return "-"
    elif pixel_value < 235:
        return ":"
    else:
        return " "


def generate_ascii(image_name):

    image = Image.open(image_name)
    image = image.convert("L")

    output_width = 90

    original_width = image.width
    original_height = image.height

    ratio = original_height / original_width
    output_height = int(output_width * ratio * 0.6)

    image = image.resize((output_width, output_height))

    pixels = list(image.getdata())

    pixel_index = 0
    row = 0

    while row < output_height:

        line = ""
        column = 0

        while column < output_width:

            pixel_value = pixels[pixel_index]
            ascii_character = convert_pixel_to_ascii(pixel_value)

            line = line + draw(ascii_character, 1)

            pixel_index = pixel_index + 1
            column = column + 1

        print(line)
        row = row + 1


generate_ascii("tom.jpg")
