"""رسومات SVG توضيحية للمنتجات (تُستخدم لحين إضافة الصور الأصلية)."""

RED, BLUE, BRASS, STEEL, DARK, YEL, ORG = "url(#r)", "url(#b)", "url(#g)", "url(#s)", "url(#k)", "url(#y)", "#ff7a1a"


def _grad(i, a, b, c):
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/>'
            f'<stop offset=".48" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>')


def defs():
    """تعريف التدرجات مرة واحدة في كل صفحة."""
    g = (_grad("r", "#ff7a66", "#e0281c", "#7d0b0b") + _grad("b", "#6fb4ff", "#1763d6", "#0a2a66")
         + _grad("g", "#ffe7a3", "#d19a35", "#6e4a10") + _grad("s", "#f4f7fb", "#9aa7b8", "#3e4857")
         + _grad("k", "#7b8493", "#2c323d", "#0c0e13") + _grad("y", "#fff08a", "#ffc400", "#a97400"))
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{g}</defs></svg>'


def rect(x, y, w, h, f, r=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'


def circ(x, y, r, f, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'


def path(d, f="none", s=None, w=0, extra=""):
    st = f' stroke="{s}" stroke-width="{w}"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {extra}/>'


def bolts(x, ys):
    return "".join(circ(x, y, 3.4, "#fff", 'opacity=".55"') for y in ys)


def flanges(f, y=118, h=100):
    return (rect(34, y, 24, h, f) + rect(242, y, 24, h, f)
            + bolts(46, (y + 14, y + h - 14)) + bolts(254, (y + 14, y + h - 14)))


def wheel(cx, cy, w, f):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{w*.24:.0f}" fill="none" stroke="{f}" stroke-width="11"/>'
            + path(f"M{cx-w} {cy}H{cx+w}", s=f, w=6) + circ(cx, cy, 9, STEEL))


def gate(c):
    return (flanges(c) + rect(58, 138, 184, 60, c, 14) + path("M105 140L118 92H182L195 140Z", c)
            + rect(108, 82, 84, 14, c) + path("M128 84V52M172 84V52M126 54H174", s=c, w=10)
            + rect(144, 24, 12, 64, STEEL) + wheel(150, 44, 54, c)
            + path("M80 152H220", s="#fff", w=4, extra='opacity=".25"')
            + '<text x="150" y="176" text-anchor="middle" font-size="17" font-weight="800" fill="#fff" opacity=".85" font-family="Arial">GLOBEL</text>')


def sprinkler():
    teeth = "".join(f'<rect x="146" y="26" width="8" height="26" rx="3" fill="{BRASS}" transform="rotate({a} 150 78)"/>'
                    for a in range(-75, 76, 25))
    return (teeth + circ(150, 78, 26, BRASS) + path("M124 190C104 160 112 112 150 82C188 112 196 160 176 190", s=BRASS, w=13)
            + rect(143, 100, 14, 86, "#ff2d2d", 7) + rect(147, 106, 4, 70, "#fff", 2).replace("/>", ' opacity=".5"/>')
            + rect(112, 186, 76, 26, BRASS) + rect(124, 212, 52, 44, BRASS)
            + path("M124 224H176M124 236H176M124 248H176", s="#5a3b0a", w=3))


def check_red():
    return (flanges(RED) + path("M58 135H100C108 88 192 88 200 135H242V200H58Z", RED) + rect(96, 92, 108, 16, RED)
            + "".join(circ(x, 100, 4, "#fff", 'opacity=".55"') for x in (110, 135, 165, 190))
            + path("M110 168H188M168 152L190 168L168 184", s="#fff", w=8, extra='stroke-linecap="round" stroke-linejoin="round" opacity=".85"'))


def gauge_face(cx, cy, r):
    return (circ(cx, cy, r, STEEL) + circ(cx, cy, r - 10, "#f8fafc")
            + f'<circle cx="{cx}" cy="{cy}" r="{r-22}" fill="none" stroke="#22b35e" stroke-width="7" pathLength="100" stroke-dasharray="40 100" transform="rotate(150 {cx} {cy})"/>'
            + f'<circle cx="{cx}" cy="{cy}" r="{r-22}" fill="none" stroke="#e0281c" stroke-width="7" pathLength="100" stroke-dasharray="18 100" transform="rotate(327 {cx} {cy})"/>'
            + path(f"M{cx} {cy}L{cx+r*.42:.0f} {cy-r*.4:.0f}", s="#111", w=5, extra='stroke-linecap="round" class="needle" ' + f'style="transform-origin:{cx}px {cy}px"')
            + circ(cx, cy, 7, "#111"))


def relief():
    return (flanges(RED, 160, 90) + rect(58, 175, 184, 60, RED, 16) + path("M90 180C90 110 210 110 210 180Z", RED)
            + rect(138, 62, 24, 66, BRASS) + rect(128, 52, 44, 16, BRASS) + rect(146, 30, 8, 26, STEEL)
            + path("M138 100H72V165M162 100H228V165", s=BRASS, w=8) + gauge_face(72, 86, 34))


def alarm():
    return (rect(118, 40, 64, 220, RED, 10) + rect(100, 34, 100, 22, RED) + rect(100, 244, 100, 22, RED)
            + rect(104, 110, 92, 92, RED, 22) + circ(150, 156, 25, DARK) + circ(150, 156, 9, STEEL)
            + path("M118 90H62V130M182 210H236V250", s=BRASS, w=9) + gauge_face(60, 156, 32) + gauge_face(236, 110, 32)
            + path("M182 110H204", s=BRASS, w=9))


def wye():
    arm = rect(-24, -92, 48, 92, BRASS) + rect(-32, -112, 64, 28, STEEL) + rect(-30, -78, 60, 12, BRASS)
    return (f'<g transform="translate(150 152) rotate(-36)">{arm}</g><g transform="translate(150 152) rotate(36)">{arm}</g>'
            + circ(150, 154, 34, BRASS) + rect(112, 164, 76, 90, BRASS) + rect(104, 186, 92, 20, BRASS)
            + rect(104, 238, 92, 26, BRASS) + circ(150, 154, 10, "#6e4a10"))


def ball(handle=YEL, label="GLOBEL"):
    return (rect(40, 150, 62, 82, STEEL) + rect(198, 150, 62, 82, STEEL) + rect(95, 140, 110, 102, STEEL, 40)
            + rect(137, 112, 26, 34, STEEL) + path("M126 112L252 60C266 55 276 78 262 86L172 124Z", handle)
            + circ(150, 116, 11, DARK)
            + f'<text x="204" y="92" text-anchor="middle" font-size="15" font-weight="800" fill="#222" transform="rotate(-22 204 86)" font-family="Arial">{label}</text>')


def wafer():
    return (circ(150, 150, 112, BLUE) + circ(150, 150, 80, STEEL)
            + path("M146 74C100 82 76 112 76 150S100 218 146 226ZM154 74C200 82 224 112 224 150S200 218 154 226Z", BLUE)
            + rect(143, 62, 14, 176, STEEL, 7) + bolts(60, (150,)) + bolts(240, (150,)))


def butterfly():
    lugs = "".join(circ(x, y, 17, BLUE) + circ(x, y, 6, "#07122b") for x, y in ((82, 142), (218, 142), (82, 242), (218, 242), (150, 270)))
    return (lugs + circ(150, 192, 82, BLUE) + circ(150, 192, 56, DARK) + f'<ellipse cx="150" cy="192" rx="18" ry="54" fill="{STEEL}"/>'
            + rect(138, 62, 24, 60, BLUE) + rect(106, 56, 88, 16, STEEL)
            + path("M150 56L270 30", s=STEEL, w=13, extra='stroke-linecap="round"') + path("M156 42L248 22", s=STEEL, w=6))


def strainer():
    return (flanges(BLUE, 82) + rect(58, 104, 184, 58, BLUE, 12)
            + f'<g transform="rotate(42 168 160)">{rect(138, 150, 60, 96, BLUE, 8)}{rect(130, 240, 76, 22, BLUE)}{circ(168, 266, 9, STEEL)}</g>'
            + path("M92 133H150M130 120L150 133L130 146", s="#fff", w=6, extra='opacity=".8"'))


def brass_gate():
    return (rect(54, 180, 56, 74, BRASS) + rect(190, 180, 56, 74, BRASS) + rect(104, 170, 92, 94, BRASS, 22)
            + rect(124, 122, 52, 56, BRASS) + rect(116, 112, 68, 18, BRASS) + rect(144, 62, 12, 54, BRASS) + wheel(150, 62, 62, RED))


def bronze_check():
    return (rect(46, 110, 208, 92, BRASS, 12) + rect(32, 100, 52, 112, BRASS, 6) + rect(216, 100, 52, 112, BRASS, 6)
            + rect(112, 192, 78, 46, BRASS, 8) + rect(102, 230, 98, 20, BRASS)
            + path("M104 140H190M168 124L192 140L168 156", s="#3d2906", w=7)
            + '<text x="150" y="186" text-anchor="middle" font-size="20" font-weight="800" fill="#3d2906" font-family="Arial">PN16</text>')


def tube(x, y, ln):
    return (rect(x, y, ln, 44, DARK, 6) + f'<ellipse cx="{x+ln}" cy="{y+22}" rx="15" ry="22" fill="{STEEL}"/>'
            + f'<ellipse cx="{x+ln}" cy="{y+22}" rx="9" ry="15" fill="#05070a"/>' + rect(x + 20, y - 1, 16, 46, BLUE, 2))


def pipes():
    return tube(30, 196, 200) + tube(66, 196 - 48, 188) + tube(48, 100, 176) + tube(88, 52, 158) + tube(76, 244 - 2, 196).replace('y="242"', 'y="242"')


def buttweld():
    return (path("M52 250V170C52 100 108 52 180 52H206", s=DARK, w=56) + path("M206 24V80M24 250H80", s=STEEL, w=7)
            + rect(130, 176, 140, 54, DARK) + rect(172, 124, 56, 70, DARK) + path("M130 176V230M270 176V230M172 124H228", s=STEEL, w=7))


def threaded():
    thread = lambda x, y, w: "".join(path(f"M{x} {y+i*7}H{x+w}", s="#c4ccd8", w=2, extra='opacity=".6"') for i in range(4))
    return (path("M58 128V96C58 70 80 52 108 52H138", s=DARK, w=48) + rect(30, 120, 56, 22, DARK) + rect(130, 24, 22, 56, DARK)
            + rect(176, 40, 74, 34, DARK) + thread(176, 45, 74) + rect(164, 74, 98, 34, STEEL, 4) + rect(176, 108, 74, 34, DARK) + thread(176, 113, 74)
            + rect(40, 192, 140, 52, DARK) + rect(84, 160, 52, 50, DARK) + rect(32, 186, 22, 64, DARK) + rect(166, 186, 22, 64, DARK) + rect(78, 150, 64, 20, DARK)
            + circ(236, 214, 44, DARK) + circ(236, 214, 22, "#05070a") + circ(236, 214, 32, "none", f'stroke="{STEEL}" stroke-width="4"'))


def nipple():
    def one(x, y, s):
        t = "".join(path(f"M{k} {-30}L{k-7} 30", s="#3e4857", w=3) for k in (-62, -50, -38, 50, 62, 74))
        return (f'<g transform="translate({x} {y}) scale({s})">' + rect(-76, -30, 60, 60, STEEL, 3) + rect(30, -30, 56, 60, STEEL, 3) + t
                + path("M-22 -44H34L44 0L34 44H-22L-32 0Z", STEEL) + path("M-26 -14H38M-26 18H38", s="#fff", w=3, extra='opacity=".6"') + "</g>")
    return one(142, 92, 1.1) + one(112, 208, .85) + one(234, 222, .6)


def gauge():
    return rect(134, 222, 32, 38, BRASS) + rect(124, 254, 52, 20, BRASS) + gauge_face(150, 130, 108)


def pswitch():
    return (rect(78, 54, 144, 164, STEEL, 14) + rect(92, 68, 116, 70, BLUE, 8) + rect(104, 152, 92, 50, "#eef2f7", 6)
            + '<text x="150" y="110" text-anchor="middle" font-size="19" font-weight="800" fill="#fff" font-family="Arial">1–10 bar</text>'
            + path("M116 166H184M116 178H170M116 190H178", s="#64748b", w=4)
            + rect(132, 218, 36, 26, BRASS) + rect(142, 244, 16, 28, BRASS) + circ(235, 100, 13, DARK))


def fswitch():
    return (rect(30, 214, 240, 50, RED, 6) + rect(124, 196, 52, 24, STEEL) + rect(64, 56, 172, 142, RED, 18)
            + rect(82, 76, 136, 66, "#fff", 8).replace("/>", ' opacity=".12"/>') + circ(150, 170, 10, STEEL)
            + '<text x="150" y="118" text-anchor="middle" font-size="22" font-weight="800" fill="#fff" font-family="Arial">FLOW</text>'
            + bolts(80, (72, 182)) + bolts(220, (72, 182)))


def air():
    return (rect(134, 34, 32, 30, BRASS) + path("M80 150C80 80 112 62 150 62S220 80 220 150Z", RED) + rect(62, 146, 176, 24, RED, 6)
            + "".join(circ(x, 158, 4.5, "#fff", 'opacity=".55"') for x in (80, 122, 178, 220))
            + path("M82 170H218L180 236H120Z", RED) + rect(118, 232, 64, 38, RED))


def meter():
    return (flanges(BLUE, 160, 90) + rect(58, 178, 184, 54, BLUE, 16) + circ(150, 130, 84, BLUE) + circ(150, 130, 66, "#f8fafc")
            + rect(108, 98, 84, 24, "#111827", 3)
            + '<text x="150" y="116" text-anchor="middle" font-size="17" fill="#fff" font-family="monospace">00482</text>'
            + circ(128, 154, 14, "none", 'stroke="#e0281c" stroke-width="3"') + circ(172, 154, 14, "none", 'stroke="#111" stroke-width="3"')
            + path("M128 154L136 146M172 154L164 148", s="#e0281c", w=3))


ART = {
    "sprinkler": sprinkler, "gate_red": lambda: gate(RED), "gate_blue": lambda: gate(BLUE), "check_red": check_red,
    "relief": relief, "alarm": alarm, "wye": wye, "ball": ball, "gas": lambda: ball(YEL, "SIRAY"), "wafer": wafer,
    "butterfly": butterfly, "strainer": strainer, "brass_gate": brass_gate, "bronze_check": bronze_check, "pipes": pipes,
    "buttweld": buttweld, "threaded": threaded, "nipple": nipple, "gauge": gauge, "pswitch": pswitch,
    "fswitch": fswitch, "air": air, "meter": meter,
}


def svg(name, label=""):
    a = f'role="img" aria-label="رسم توضيحي: {label}"' if label else 'aria-hidden="true"'
    return f'<svg class="art" viewBox="0 0 300 290" {a}>{ART[name]()}</svg>'
