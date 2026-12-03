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
im = Image.new("RGB", (1200, 630), "#0a0d13"); d = ImageDraw.Draw(im)
for y in range(630):
    t = y / 630; d.line([(0, y), (1200, y)], fill=(int(30 - 20 * t), int(14 + 4 * t), int(18 + 40 * t)))
d.rectangle([0, 600, 1200, 630], fill="#e0281c")
d.rounded_rectangle([70, 190, 310, 430], 60, fill="#e0381c"); drop(d, 190, 310, 62, "white")
text(d, (1130, 150), "مروان حميدة للتجارة والتوريدات", 62, "white")
text(d, (1130, 280), "مهمات الحريق • المحابس • المواسير", 46, "#ffb13d")
text(d, (1130, 370), "توريد في القاهرة ومصر", 42, "#7fdcff")
d.rounded_rectangle([640, 450, 1130, 545], 46, fill="#25d366")
d.text((885, 497), "012 0276 2223", font=F(46), fill="#05230f", anchor="mm")
im.save(R / "og.jpg", quality=86, optimize=True)
ic = Image.new("RGB", (512, 512), "#e0381c"); drop(ImageDraw.Draw(ic), 256, 270, 130, "white"); ic.save(R / "icon-512.png", optimize=True)
print("ok", "raqm" if raqm else "reshaper")
