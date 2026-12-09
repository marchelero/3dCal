#!/usr/bin/env python3
"""Compose Google Play marketing assets for 3dCalc.

Reads raw Flutter-web screenshots from ./raw2x (824x1830, devicePixelRatio=2)
and writes 1080x1920 screenshots, a 1024x500 feature graphic and a 512x512 icon.

Run from this folder:  python compose.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw2x"
OUT = ROOT

# Palette
NAVY_TOP = (7, 20, 38)
NAVY_BOTTOM = (15, 47, 77)
INK = (247, 251, 255)
MUTED = (169, 191, 214)
TEAL = (95, 227, 208)
TEAL_DIM = (42, 74, 102)
BEZEL = (5, 11, 20)
BEZEL_EDGE = (27, 58, 85)

FONT_BOLD = "C:/Windows/Fonts/segoeuib.ttf"
FONT_REG = "C:/Windows/Fonts/segoeui.ttf"

W, H = 1080, 1920


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def vertical_gradient(size: tuple[int, int], top: tuple[int, int, int], bottom: tuple[int, int, int]) -> Image.Image:
    w, h = size
    img = Image.new("RGB", size)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        color = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (w, y)], fill=color)
    return img


def add_glow(img: Image.Image, box: tuple[int, int, int, int], color: tuple[int, int, int, int], blur: int) -> None:
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(overlay).ellipse(box, fill=color)
    overlay = overlay.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(overlay)


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return mask


def hide_scrollbar(img: Image.Image, cover_from: int = 798, clean_sample: int = 792) -> Image.Image:
    """The Flutter web build paints a persistent scrollbar on scrollable pages.
    Duplicate the last clean background column over it. 2x screenshots are 824px wide.
    """
    img = img.convert("RGBA")
    px = img.load()
    w, h = img.size
    if w < cover_from:
        return img
    sample = min(clean_sample, w - 1)
    for y in range(h):
        color = px[sample, y]
        for x in range(cover_from, w):
            px[x, y] = color
    return img


def phone_card(
    screen: Image.Image,
    width: int,
    bezel: int,
    radius: int,
    shadow_blur: int,
    shadow_offset: int,
) -> Image.Image:
    """Return a phone render with a soft shadow, transparent padding included."""
    w = width
    h = round(w * screen.height / screen.width)
    outer_w = w + bezel * 2
    outer_h = h + bezel * 2
    pad = 64
    card = Image.new("RGBA", (outer_w + pad * 2, outer_h + pad * 2), (0, 0, 0, 0))

    shadow = Image.new("RGBA", card.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [pad, pad + shadow_offset, pad + outer_w, pad + outer_h + shadow_offset],
        radius=radius + bezel,
        fill=(0, 0, 0, 165),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(shadow_blur))
    card.alpha_composite(shadow)

    draw = ImageDraw.Draw(card)
    draw.rounded_rectangle(
        [pad, pad, pad + outer_w, pad + outer_h],
        radius=radius + bezel,
        fill=BEZEL,
        outline=BEZEL_EDGE,
        width=2,
    )

    scr = screen.convert("RGBA").resize((w, h), Image.LANCZOS)
    scr.putalpha(rounded_mask((w, h), radius))
    card.alpha_composite(scr, (pad + bezel, pad + bezel))
    return card


def place_phone(
    canvas: Image.Image,
    screen: Image.Image,
    width: int,
    center: tuple[int, int],
    angle: float = 0,
    bezel: int = 14,
    radius: int = 40,
    shadow_blur: int = 30,
    shadow_offset: int = 22,
) -> None:
    card = phone_card(screen, width, bezel, radius, shadow_blur, shadow_offset)
    if angle:
        card = card.rotate(angle, expand=True, resample=Image.BICUBIC)
    x = round(center[0] - card.width / 2)
    y = round(center[1] - card.height / 2)
    canvas.alpha_composite(card, (x, y))


def draw_centered(draw: ImageDraw.ImageDraw, y: int, text: str, fnt: ImageFont.FreeTypeFont, fill: tuple[int, int, int]) -> None:
    bbox = draw.textbbox((0, 0), text, font=fnt)
    x = (W - (bbox[2] - bbox[0])) // 2
    draw.text((x, y), text, font=fnt, fill=fill)


MARKETING = [
    {
        "raw": "02-express@2x.png",
        "out": "01_cotiza_en_segundos.png",
        "line1": "Cotiza en",
        "line2": "segundos",
        "sub1": "Peso, tiempo y filamento.",
        "sub2": "Tu precio, listo al instante.",
    },
    {
        "raw": "03-advanced@2x.png",
        "out": "02_multiples_filamentos.png",
        "line1": "Múltiples filamentos",
        "line2": "en una sola pieza",
        "sub1": "PLA, PETG y más, con tiempo",
        "sub2": "y precio por material.",
    },
    {
        "raw": "04-detail@2x.png",
        "out": "03_resumen_claro.png",
        "line1": "Un resumen que",
        "line2": "lo explica todo",
        "sub1": "Material, tiempo, descuentos",
        "sub2": "y total para tu cliente.",
    },
    {
        "raw": "05-history@2x.png",
        "out": "04_historial_a_mano.png",
        "line1": "Tus cotizaciones",
        "line2": "siempre a mano",
        "sub1": "Busca, filtra y marca lo vendido.",
        "sub2": "Todo en tu teléfono.",
    },
    {
        "raw": "06-dashboard@2x.png",
        "out": "05_dashboard_taller.png",
        "line1": "Mira cómo crece",
        "line2": "tu taller",
        "sub1": "Ventas, conversión, ganancia",
        "sub2": "y materiales más usados.",
    },
    {
        "raw": "01-home@2x.png",
        "out": "06_tu_taller_en_el_bolsillo.png",
        "line1": "Tu taller 3D",
        "line2": "en el bolsillo",
        "sub1": "Cotiza sin internet. Tus datos",
        "sub2": "son tuyos, siempre.",
    },
]


def compose_marketing(item: dict) -> None:
    screen = Image.open(RAW / item["raw"])
    if item["raw"] in {"02-express@2x.png", "03-advanced@2x.png", "06-dashboard@2x.png"}:
        screen = hide_scrollbar(screen)
    if item["raw"] == "04-detail@2x.png":
        # Drop the clipped "ACCIONES" label at the very bottom of the sheet.
        screen = screen.crop((0, 0, screen.width, screen.height - 44))

    canvas = vertical_gradient((W, H), NAVY_TOP, NAVY_BOTTOM).convert("RGBA")
    add_glow(canvas, (250, 720, 830, 1560), (95, 227, 208, 30), 150)
    add_glow(canvas, (-150, -120, 450, 430), (53, 130, 190, 30), 130)

    draw = ImageDraw.Draw(canvas)

    icon = Image.open(ROOT / "icon_source.png").convert("RGBA")
    icon.thumbnail((46, 46), Image.LANCZOS)
    canvas.alpha_composite(icon, (72, 58))
    draw.text((128, 62), "3dCalc", font=font(FONT_BOLD, 36), fill=INK)

    draw.text((72, 160), item["line1"], font=font(FONT_BOLD, 78), fill=INK)
    draw.text((72, 254), item["line2"], font=font(FONT_BOLD, 78), fill=TEAL)

    sub_font = font(FONT_REG, 34)
    draw.text((72, 392), item["sub1"], font=sub_font, fill=MUTED)
    draw.text((72, 436), item["sub2"], font=sub_font, fill=MUTED)

    # Screen is 580x1288; phone outer is 608x1316.
    place_phone(canvas, screen, width=580, center=(540, 1174), angle=0)

    draw_centered(draw, 1848, "100% local · Sin conexión · Android", font(FONT_REG, 24), (127, 154, 181))

    canvas.convert("RGB").save(OUT / item["out"], optimize=True)
    print("wrote", item["out"])


def compose_feature() -> None:
    fw, fh = 1024, 500
    canvas = vertical_gradient((fw, fh), NAVY_TOP, NAVY_BOTTOM).convert("RGBA")
    add_glow(canvas, (540, -180, 1100, 520), (95, 227, 208, 38), 120)
    add_glow(canvas, (600, 180, 1000, 620), (53, 130, 190, 36), 100)

    draw = ImageDraw.Draw(canvas)

    icon = Image.open(ROOT / "icon_source.png").convert("RGBA")
    icon.thumbnail((38, 38), Image.LANCZOS)
    canvas.alpha_composite(icon, (56, 42))
    draw.text((104, 45), "3dCalc", font=font(FONT_BOLD, 30), fill=INK)

    draw.text((56, 112), "Cotiza tus", font=font(FONT_BOLD, 50), fill=INK)
    draw.text((56, 168), "impresiones 3D", font=font(FONT_BOLD, 50), fill=TEAL)

    sub_font = font(FONT_REG, 21)
    draw.text((56, 252), "Filamento, tiempo y precio.", font=sub_font, fill=MUTED)
    draw.text((56, 280), "Todo claro. 100% local.", font=sub_font, fill=MUTED)

    draw.rounded_rectangle([56, 338, 268, 382], radius=22, fill=(14, 43, 71, 255), outline=TEAL_DIM, width=1)
    draw.text((79, 348), "Hecho para tu taller", font=font(FONT_BOLD, 18), fill=(190, 214, 231))

    back = Image.open(RAW / "02-express@2x.png")
    back = hide_scrollbar(back)
    front = Image.open(RAW / "04-detail@2x.png")

    place_phone(canvas, back, width=200, center=(650, 286), angle=-7, bezel=8, radius=26, shadow_blur=18, shadow_offset=12)
    place_phone(canvas, front, width=230, center=(850, 248), angle=5, bezel=8, radius=26, shadow_blur=22, shadow_offset=14)

    canvas.convert("RGB").save(OUT / "feature_graphic_1024x500.png", optimize=True)
    print("wrote feature_graphic_1024x500.png")


def compose_icon() -> None:
    size = 512
    canvas = vertical_gradient((size, size), (11, 32, 56), NAVY_TOP).convert("RGBA")
    add_glow(canvas, (80, 120, 450, 490), (95, 227, 208, 42), 90)

    cube = Image.open(ROOT / "icon_source.png").convert("RGBA")
    cube = cube.resize((470, round(470 * cube.height / cube.width)), Image.LANCZOS)
    x = (size - cube.width) // 2
    y = (size - cube.height) // 2 + 4
    canvas.alpha_composite(cube, (x, y))

    canvas.convert("RGB").save(OUT / "icon_512.png", optimize=True)
    print("wrote icon_512.png")


def main() -> None:
    for item in MARKETING:
        compose_marketing(item)
    compose_feature()
    compose_icon()


if __name__ == "__main__":
    main()
