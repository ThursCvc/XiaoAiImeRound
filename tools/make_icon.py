from PIL import Image, ImageChops, ImageDraw, ImageFilter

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

# Recover the keyboard panel from the original icon, then recolor it with the
# original icon's blue background gradient.
panel = Image.new("RGBA", source.size)
alpha_mask = Image.new("L", source.size)
src = source.load()
dst = panel.load()
mask_pixels = alpha_mask.load()
for y in range(source.height):
    for x in range(source.width):
        r, _, _, _ = src[x, y]
        alpha = max(0.0, min(1.0, (r - 8) / 125.0))
        t = y / (source.height - 1)
        mask_pixels[x, y] = round(alpha * 255)
        dst[x, y] = (*lerp((0, 194, 255), (0, 96, 240), t), round(alpha * 255))

key_boxes = []
for y0, y1 in ((155, 205), (233, 283), (310, 360)):
    if y0 == 310:
        xs = [(100, 151), (166, 346), (361, 412)]
    else:
        xs = [(100, 151), (166, 216), (231, 281), (296, 346), (361, 412)]
    for x0, x1 in xs:
        # Inset the key caps so the blue keyboard border stays visible.
        key_boxes.append((x0 + 2, y0 + 2, x1 - 2, y1 - 2))

# Soft key shadow.
shadow_mask = Image.new("L", source.size, 0)
shadow_draw = ImageDraw.Draw(shadow_mask)
for x0, y0, x1, y1 in key_boxes:
    shadow_draw.rounded_rectangle((x0, y0 + 3, x1, y1 + 3), radius=12, fill=90)
shadow_mask = shadow_mask.filter(ImageFilter.GaussianBlur(3))
shadow = Image.new("RGBA", source.size, (0, 60, 120, 0))
shadow.putalpha(shadow_mask)
panel.alpha_composite(shadow)

# Keys keep a white top and only 20% of the original blue bottom gradient.
key_color = Image.new("RGBA", source.size)
key_pixels = key_color.load()
for y0, y1 in ((155, 205), (233, 283), (310, 360)):
    for y in range(y0, y1 + 1):
        t = (y - y0) / (y1 - y0)
        color = lerp((255, 255, 255), (210, 236, 255), t)
        for x in range(source.width):
            key_pixels[x, y] = (*color, 255)
key_mask = Image.new("L", source.size, 0)
key_draw = ImageDraw.Draw(key_mask)
for x0, y0, x1, y1 in key_boxes:
    key_draw.rounded_rectangle((x0, y0, x1, y1), radius=12, fill=255)
panel.paste(key_color, (0, 0), key_mask)

# High-light along the keyboard panel edge: bright cyan at the top,
# fading toward the bottom like the original icon.
panel_binary = alpha_mask.point(lambda value: 255 if value > 128 else 0)
edge = ImageChops.subtract(
    panel_binary.filter(ImageFilter.MaxFilter(5)),
    panel_binary.filter(ImageFilter.MinFilter(5)),
)

glow = Image.new("RGBA", source.size, (125, 225, 255, 0))
glow.putalpha(edge.filter(ImageFilter.GaussianBlur(5)).point(lambda value: round(value * 0.55)))
panel.alpha_composite(glow)

edge_color = Image.new("RGBA", source.size)
edge_pixels = edge_color.load()
for y in range(source.height):
    t = y / (source.height - 1)
    edge_pixels_row = lerp((225, 250, 255), (0, 145, 255), t)
    for x in range(source.width):
        edge_pixels[x, y] = edge_pixels_row
edge_color.putalpha(edge)
panel.alpha_composite(edge_color)

# Preview with the module's HyperOS pink/blue gradient background.
mask = Image.new("L", (SIZE, SIZE), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, SIZE - 1, SIZE - 1), radius=112, fill=255)
preview = Image.composite(gradient(SIZE).convert("RGBA"), Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0)), mask)
preview.alpha_composite(panel)
preview.save(r"D:\XiaomiImeRound\assets\icon-preview.png")

# Circular preview for launcher-style masks.
circle_mask = Image.new("L", (SIZE, SIZE), 0)
ImageDraw.Draw(circle_mask).ellipse((0, 0, SIZE - 1, SIZE - 1), fill=255)
circle = Image.composite(gradient(SIZE).convert("RGBA"), Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0)), circle_mask)
circle.alpha_composite(panel)
circle.save(r"D:\XiaomiImeRound\assets\icon-circle-preview.png")

# The actual module icon (raster to avoid Adaptive Icon renderer differences).
preview.save(f"{OUT_DIR}/mipmap-xxxhdpi/ic_launcher.png")
preview.save(f"{OUT_DIR}/mipmap-xxxhdpi/ic_launcher_round.png")
