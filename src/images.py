"""ينشئ صورة المشاركة og.jpg والأيقونة.  يتطلب Pillow + arabic_reshaper + python-bidi"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, features
R = pathlib.Path(__file__).resolve().parent.parent / "assets" / "img"
raqm = features.check("raqm")
if not raqm:
    import arabic_reshaper
    from bidi.algorithm import get_display
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", s)
def text(d, xy, t, s, fill):
    if raqm:
        d.text(xy, t, font=F(s), fill=fill, anchor="rm", direction="rtl")
    else:
        d.text(xy, get_display(arabic_reshaper.reshape(t)), font=F(s), fill=fill, anchor="rm")
def drop(d, cx, cy, s, fill):
    d.ellipse([cx - s, cy - s * .35, cx + s, cy + s * 1.65], fill=fill)
    d.polygon([(cx, cy - s * 1.7), (cx - s * .93, cy + s * .28), (cx + s * .93, cy + s * .28)], fill=fill)
im = Image.new("RGB", (1200, 630), "white"); d = ImageDraw.Draw(im)
d.rectangle([600, 0, 1200, 630], fill="#121b2a")
M = R.parent / "media"
for n, pid in enumerate(["relief-valve", "sprinklers", "wafer-check", "hyd-nipple"]):
    tile = Image.open(M / pid / "00.webp").convert("RGB").resize((280, 210))
    im.paste(tile, (10 + (n % 2) * 296, 97 + (n // 2) * 226))
text(d, (1150, 130), "مروان حميدة", 66, "white")
text(d, (1150, 225), "للتجارة والتوريدات", 44, "white")
text(d, (1150, 340), "مهمات الحريق والمحابس والمواسير", 31, "#ffc2c4")
text(d, (1150, 405), "توريد في القاهرة ومصر", 30, "#cfd8e6")
d.rounded_rectangle([700, 465, 1150, 550], 10, fill="#0f7a3d")
d.text((925, 508), "012 0276 2223", font=F(42), fill="white", anchor="mm")
im.save(R / "og.jpg", quality=86, optimize=True)
ic = Image.new("RGB", (512, 512), "#bd1a20"); drop(ImageDraw.Draw(ic), 256, 270, 130, "white"); ic.save(R / "icon-512.png", optimize=True)
print("ok", "raqm" if raqm else "reshaper")
