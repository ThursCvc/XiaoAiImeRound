from PIL import Image, ImageDraw, ImageFilter

SRC = r"D:\XiaomiImeRound\assets\Dc.webp"
OUT_DIR = r"D:\XiaomiImeRound\app\src\main\res"
SIZE = 512


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(size):
    left = (250, 218, 241)
    middle = (238, 226, 255)
    right = (196, 216, 255)
    image = Image.new("RGB", (size, size))
    pixels = image.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * (size - 1))
            if t < 0.5:
                color = lerp(left, middle, t * 2)
            else:
                color = lerp(middle, right, (t - 0.5) * 2)
            pixels[x, y] = color
    return image


source = Image.open(SRC).convert("RGBA")
foreground = Image.new("RGBA", source.size)
src = source.load()
dst = foreground.load()
for y in range(source.height):
    for x in range(source.width):
        r, g, b, _ = src[x, y]
        # The original icon has a pure-blue background and a light keyboard.
        # Recover the keyboard as alpha, then keep its original shading.
        alpha = max(0.0, min(1.0, (r - 8) / 125.0))
        dst[x, y] = (r, g, b, round(alpha * 255))

foreground.save(f"{OUT_DIR}/drawable-nodpi/ic_launcher_foreground.png")

# A legacy preview icon: the same keyboard over the HyperOS pink/blue gradient.
preview = gradient(SIZE).convert("RGBA")
mask = Image.new("L", (SIZE, SIZE), 0)
draw = ImageDraw.Draw(mask)
draw.rounded_rectangle((0, 0, SIZE - 1, SIZE - 1), radius=112, fill=255)
preview = Image.composite(preview, Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0)), mask)
preview.alpha_composite(foreground)
preview.save(r"D:\XiaomiImeRound\assets\icon-preview.png")

# Also save a square legacy icon for older/OEM icon loaders.
legacy = gradient(SIZE).convert("RGBA")
legacy.alpha_composite(foreground)
legacy.save(f"{OUT_DIR}/mipmap-anydpi-v26/ic_launcher_legacy.png")
