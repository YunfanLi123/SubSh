import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "android" / "res"
SIZES = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

S = 512
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
grad = Image.new("RGBA", (S, S), (0, 0, 0, 0))
px = grad.load()
for y in range(S):
    for x in range(S):
        t = (x * 0.55 + y * 0.45) / S
        px[x, y] = (255, int(42 + t * 88), int(84 - t * 34), 255)

pad, radius = 22, 118
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle([pad, pad, S - pad, S - pad], radius=radius, fill=255)
img.paste(grad, (0, 0), mask)

overlay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.ellipse([-70, -150, S + 70, int(S * 0.52)], fill=(255, 255, 255, 42))
bar_y = 372
od.rounded_rectangle([146, bar_y, 206, bar_y + 18], radius=9, fill=(255, 224, 66, 245))
od.rounded_rectangle([222, bar_y, 290, bar_y + 18], radius=9, fill=(134, 224, 72, 245))
od.rounded_rectangle([306, bar_y, 366, bar_y + 18], radius=9, fill=(56, 204, 255, 245))
clipped = Image.new("RGBA", (S, S), (0, 0, 0, 0))
clipped.paste(overlay, (0, 0), mask)
img = Image.alpha_composite(img, clipped)

draw = ImageDraw.Draw(img)
font_candidates = [
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
font_path = next((p for p in font_candidates if os.path.exists(p)), None)
font = ImageFont.truetype(font_path, 134) if font_path else ImageFont.load_default()

text = "SubSh"
bbox = draw.textbbox((0, 0), text, font=font)
tx = (S - (bbox[2] - bbox[0])) // 2 - bbox[0]
ty = int(S * 0.45) - (bbox[3] - bbox[1]) // 2 - bbox[1]
draw.text((tx, ty + 6), text, font=font, fill=(140, 12, 34, 110))
draw.text((tx, ty), text, font=font, fill=(255, 255, 255, 255))

for folder, sz in SIZES.items():
    out_dir = RES_DIR / folder
    out_dir.mkdir(parents=True, exist_ok=True)
    img.resize((sz, sz), Image.Resampling.LANCZOS).save(out_dir / "ic_launcher.png", format="PNG")
print("Icons generated.")
