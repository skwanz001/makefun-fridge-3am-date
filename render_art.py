#!/usr/bin/env python3
"""Build-time art renderer (Pillow). Produces fridge.png, the shipped image.

Story: 3 a.m. inside the fridge. Two leftover halves -- an avocado and a
lemon -- are on a candlelit date, sharing one spaghetti strand, while a
pickle waiter solemnly pours ketchup like wine. No words: the joke is the
scene itself. main.py (stdlib only) copies the rendered PNG to /output.
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample, downscale to 1024 at the end
W = 1024 * S
img = Image.new("RGB", (W, W), (10, 18, 34))
d = ImageDraw.Draw(img, "RGBA")


def b(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def pt(x, y):
    return (x * S, y * S)


def ell(box, **kw):
    d.ellipse(b(*box), **kw)


def rrect(box, r, **kw):
    d.rounded_rectangle(b(*box), radius=r * S, **kw)


def line(pts, fill, w=4):
    d.line([pt(x, y) for x, y in pts], fill=fill, width=int(w * S), joint="curve")


def poly(pts, **kw):
    d.polygon([pt(x, y) for x, y in pts], **kw)


def arc(box, a0, a1, fill, w=5):
    d.arc(b(*box), a0, a1, fill=fill, width=int(w * S))


def lerp(c1, c2, t):
    return tuple(int(a + (bb - a) * t) for a, bb in zip(c1, c2))


# ---------- fridge interior ----------
for y in range(1024):                      # cold dark gradient, warmer centre
    t = y / 1024
    d.line([(0, y * S), (W, y * S)], fill=lerp((16, 34, 58), (6, 12, 26), t))
rrect((34, 30, 990, 994), 46, fill=(23, 52, 74), outline=(120, 190, 215), width=5 * S)
rrect((62, 58, 962, 966), 36, fill=(18, 44, 66))
# back-wall panel seams
for x in (300, 512, 724):
    line([(x, 70), (x, 950)], (255, 255, 255, 18), 3)
# top shelf + floor shelf
for y in (252, 868):
    rrect((62, y, 962, y + 16), 8, fill=(150, 205, 225, 235))
    rrect((62, y + 16, 962, y + 26), 6, fill=(70, 120, 150, 160))

# bulb glow (top centre) -- the fridge light they are dating under
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r, a in [(430, 26), (330, 34), (240, 44), (160, 60), (95, 85)]:
    gd.ellipse(b(512 - r, 118 - r, 512 + r, 118 + r), fill=(255, 214, 130, a))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
rrect((486, 58, 538, 84), 8, fill=(90, 110, 130))          # socket
ell((478, 78, 546, 150), fill=(255, 236, 175), outline=(255, 200, 90), width=4 * S)
ell((496, 92, 524, 128), fill=(255, 255, 240))

# clock on the back wall: exactly 3:00
ell((104, 92, 212, 200), fill=(238, 246, 248), outline=(40, 70, 95), width=6 * S)
for ang in range(0, 360, 30):
    x1 = 158 + 42 * math.sin(math.radians(ang)); y1 = 146 - 42 * math.cos(math.radians(ang))
    x2 = 158 + 48 * math.sin(math.radians(ang)); y2 = 146 - 48 * math.cos(math.radians(ang))
    line([(x1, y1), (x2, y2)], (40, 70, 95), 4)
line([(158, 146), (158, 112)], (30, 50, 75), 7)            # minute hand up
line([(158, 146), (190, 146)], (200, 60, 60), 9)           # hour hand on 3
ell((150, 138, 166, 154), fill=(30, 50, 75))

# top shelf: sleepy eggs in a carton, peeking at the date
rrect((660, 196, 920, 256), 10, fill=(196, 164, 120), outline=(140, 108, 70), width=4 * S)
for i, ex in enumerate((706, 786, 866)):
    ell((ex - 34, 128, ex + 34, 214), fill=(250, 244, 228), outline=(205, 190, 160), width=3 * S)
    if i == 1:      # middle egg awake, watching
        ell((ex - 16, 168, ex - 4, 184), fill=(35, 35, 45))
        ell((ex + 6, 168, ex + 18, 184), fill=(35, 35, 45))
        arc((ex - 10, 182, ex + 12, 200), 15, 165, (35, 35, 45), 4)
    else:           # neighbours asleep
        arc((ex - 20, 166, ex - 2, 182), 15, 165, (120, 105, 85), 4)
        arc((ex + 4, 166, ex + 22, 182), 15, 165, (120, 105, 85), 4)
# a jar on the top-left shelf
rrect((268, 140, 348, 252), 14, fill=(120, 60, 90, 190), outline=(190, 220, 235), width=4 * S)
rrect((262, 122, 354, 146), 8, fill=(200, 70, 70))
ell((292, 176, 326, 214), fill=(230, 110, 140, 200))

# ---------- the pickle waiter (right, deadpan, pouring ketchup like wine) ----------
px = 880
rrect((px - 52, 372, px + 52, 800), 52, fill=(74, 148, 66), outline=(38, 92, 40), width=5 * S)
for bx, by in [(px - 26, 470), (px + 18, 540), (px - 14, 640), (px + 28, 700), (px - 34, 730)]:
    ell((bx - 9, by - 13, bx + 9, by + 13), fill=(110, 185, 92))
# face: heavy-lidded, unimpressed, staring at viewer
for ex in (px - 24, px + 24):
    ell((ex - 15, 428, ex + 15, 458), fill=(255, 255, 250))
    ell((ex - 7, 440, ex + 7, 456), fill=(30, 35, 30))
    line([(ex - 16, 430), (ex + 16, 430)], (38, 92, 40), 7)
line([(px - 16, 492), (px + 16, 492)], (38, 92, 40), 6)     # flat mouth
# bow tie + towel over arm
poly([(px, 528), (px - 34, 512), (px - 34, 546)], fill=(30, 30, 40))
poly([(px, 528), (px + 34, 512), (px + 34, 546)], fill=(30, 30, 40))
ell((px - 8, 520, px + 8, 538), fill=(55, 55, 70))
rrect((px + 38, 560, px + 86, 680), 10, fill=(240, 244, 246), outline=(180, 195, 205), width=3 * S)
line([(px + 46, 600), (px + 78, 600)], (200, 70, 70), 5)
# ---------- avocado half (left date) ----------
ax, ay = 318, 540
# pear body: dark skin, pale flesh, pit
d.pieslice(b(ax - 128, ay - 210, ax + 128, ay + 190), 0, 360, fill=(34, 92, 44))
ell((ax - 150, ay - 60, ax + 150, ay + 230), fill=(34, 92, 44))
ell((ax - 104, ay - 182, ax + 104, ay + 158), fill=(168, 214, 120))
ell((ax - 128, ay - 34, ax + 128, ay + 204), fill=(168, 214, 120))
ell((ax - 82, ay - 150, ax + 82, ay + 132), fill=(205, 235, 160))
ell((ax - 80, ay - 6, ax + 80, ay + 178), fill=(205, 235, 160))
# pit, low centre -- his belly / heart
ell((ax - 52, ay + 58, ax + 52, ay + 178), fill=(122, 78, 42), outline=(88, 54, 28), width=4 * S)
ell((ax - 34, ay + 78, ax - 6, ay + 116), fill=(160, 112, 66))
# leaf sprout + face gazing right at the lemon
poly([(ax, ay - 196), (ax - 52, ay - 252), (ax + 6, ay - 226)], fill=(70, 160, 80), outline=(40, 110, 55))
poly([(ax + 4, ay - 198), (ax + 58, ay - 244), (ax + 22, ay - 214)], fill=(88, 180, 92), outline=(40, 110, 55))
for ex in (ax - 34, ax + 38):
    ell((ex - 17, ay - 96, ex + 17, ay - 58), fill=(255, 255, 250))
    ell((ex + 2, ay - 86, ex + 17, ay - 64), fill=(30, 35, 30))   # pupils toward lemon
    ell((ex + 6, ay - 84, ex + 12, ay - 76), fill=(255, 255, 255))
arc((ax - 6, ay - 58, ax + 52, ay - 12), 20, 140, (60, 80, 40), 6)  # smitten smile
ell((ax - 86, ay - 52, ax - 40, ay - 22), fill=(245, 130, 130, 170))  # blush
ell((ax + 58, ay - 52, ax + 102, ay - 22), fill=(245, 130, 130, 170))
# bow tie under the chin
poly([(ax + 6, ay + 34), (ax - 40, ay + 16), (ax - 40, ay + 54)], fill=(200, 48, 58))
poly([(ax + 6, ay + 34), (ax + 52, ay + 16), (ax + 52, ay + 54)], fill=(200, 48, 58))
ell((ax - 4, ay + 26, ax + 16, ay + 44), fill=(150, 30, 40))

# ---------- lemon half (right date) ----------
lx, ly = 648, 556
ell((lx - 142, ly - 168, lx + 142, ly + 196), fill=(240, 190, 32), outline=(196, 148, 18), width=5 * S)
ell((lx - 118, ly - 144, lx + 118, ly + 172), fill=(252, 226, 110))
ell((lx - 98, ly - 124, lx + 98, ly + 152), fill=(250, 210, 64))
# segment membranes radiating from centre
cx, cy = lx, ly + 14
for ang in range(0, 360, 45):
    ex = cx + 92 * math.cos(math.radians(ang)); ey = cy + 130 * math.sin(math.radians(ang))
    line([(cx, cy), (ex, ey)], (252, 236, 160), 7)
ell((cx - 14, cy - 14, cx + 14, cy + 14), fill=(252, 236, 160))
# leaf hair + face gazing left at the avocado
poly([(lx - 8, ly - 158), (lx - 78, ly - 214), (lx + 8, ly - 196)], fill=(70, 160, 80), outline=(40, 110, 55))
poly([(lx + 10, ly - 156), (lx + 74, ly - 200), (lx + 30, ly - 178)], fill=(88, 180, 92), outline=(40, 110, 55))
for ex in (lx - 42, lx + 30):
    ell((ex - 17, ly - 92, ex + 17, ly - 54), fill=(255, 255, 250))
    ell((ex - 17, ly - 82, ex - 2, ly - 60), fill=(30, 35, 30))   # pupils toward avocado
    ell((ex - 13, ly - 80, ex - 7, ly - 72), fill=(255, 255, 255))
    for k in range(3):                                            # lashes
        line([(ex - 14 + k * 13, ly - 92), (ex - 20 + k * 13, ly - 108)], (60, 50, 20), 5)
arc((lx - 52, ly - 54, lx + 6, ly - 8), 20, 140, (140, 105, 20), 6)
ell((lx - 104, ly - 48, lx - 58, ly - 18), fill=(245, 130, 130, 170))
ell((lx + 56, ly - 48, lx + 100, ly - 18), fill=(245, 130, 130, 170))
# pearl necklace along the rind
for i in range(7):
    ang = math.radians(38 + i * 17)
    nx = lx + 104 * math.cos(ang); ny = ly + 14 + 140 * math.sin(ang)
    ell((nx - 10, ny - 10, nx + 10, ny + 10), fill=(250, 248, 240), outline=(200, 195, 180), width=2 * S)

# arm reaching left, holding the ketchup bottle tilted over the lemon's glass
line([(px - 44, 600), (px - 96, 520)], (74, 148, 66), 26)
# ketchup bottle drawn along an axis: base up by his hand, cap down-left
# over the glass, so the pour reads instantly.
base, cap = (px - 48, 468), (702, 592)
ux, uy = cap[0] - base[0], cap[1] - base[1]
ln = math.hypot(ux, uy); ux, uy = ux / ln, uy / ln
vx, vy = -uy, ux                                   # perpendicular


def along(t, off):
    return (base[0] + ux * t + vx * off, base[1] + uy * t + vy * off)


poly([along(0, -31), along(128, -31), along(168, -14), along(168, 14),
      along(128, 31), along(0, 31)], fill=(214, 48, 44), outline=(140, 24, 22))
ell((base[0] - 31, base[1] - 31, base[0] + 31, base[1] + 31), fill=(214, 48, 44))
poly([along(168, -15), along(192, -15), along(192, 15), along(168, 15)],
     fill=(245, 240, 230), outline=(170, 160, 140))          # cap, pointing down
poly([along(32, -23), along(100, -23), along(100, 23), along(32, 23)],
     fill=(250, 244, 226))                                    # label
tc = along(66, 0)
ell((tc[0] - 16, tc[1] - 16, tc[0] + 16, tc[1] + 16), fill=(214, 48, 44))
poly([along(50, -6), along(40, -18), along(60, -16)], fill=(70, 150, 70))
ell((px - 94, 436, px - 64, 466), fill=(74, 148, 66), outline=(38, 92, 40), width=4 * S)  # hand gripping the base
# the pour: a solemn red stream into the lemon's glass on the table
line([(694, 600), (690, 652)], (220, 55, 50), 7)
ell((678, 646, 702, 660), fill=(220, 55, 50))


# ---------- the table between them ----------
tx, ty = 492, 712
# pedestal: an upturned yogurt tub
poly([(tx - 84, ty + 34), (tx + 84, ty + 34), (tx + 116, ty + 158), (tx - 116, ty + 158)],
     fill=(228, 236, 242), outline=(160, 180, 195))
poly([(tx - 96, ty + 96), (tx + 96, ty + 96), (tx + 106, ty + 128), (tx - 106, ty + 128)],
     fill=(90, 150, 200))
# checked cloth top
cloth = Image.new("RGBA", (W, W), (0, 0, 0, 0))
cd = ImageDraw.Draw(cloth)
cd.ellipse(b(tx - 262, ty - 62, tx + 262, ty + 62), fill=(250, 246, 238))
for gx in range(tx - 262, tx + 262, 52):
    cd.rectangle(b(gx, ty - 62, gx + 26, ty + 62), fill=(214, 70, 70, 165))
for gy in range(ty - 62, ty + 62, 31):
    cd.rectangle(b(tx - 262, gy, tx + 262, gy + 15), fill=(214, 70, 70, 165))
mask = Image.new("L", (W, W), 0)
ImageDraw.Draw(mask).ellipse(b(tx - 262, ty - 62, tx + 262, ty + 62), fill=255)
img.paste(cloth, (0, 0), mask)
d = ImageDraw.Draw(img, "RGBA")
arc((tx - 262, ty - 62, tx + 262, ty + 62), 0, 360, (170, 60, 60), 5)

# spaghetti plate, centre of the table
ell((tx - 118, ty - 44, tx + 118, ty + 30), fill=(248, 250, 252), outline=(175, 195, 210), width=4 * S)
ell((tx - 92, ty - 34, tx + 92, ty + 20), fill=(238, 228, 205))
for i in range(9):   # noodle swirls
    ox = tx - 70 + (i % 3) * 62; oy = ty - 26 + (i // 3) * 18
    arc((ox, oy, ox + 58, oy + 30), 180, 360, (240, 196, 92), 8)
    arc((ox + 6, oy + 8, ox + 52, oy + 34), 0, 180, (228, 172, 70), 7)
for mx, my in [(tx - 52, ty - 22), (tx + 38, ty - 30), (tx - 4, ty + 2)]:   # meatballs
    ell((mx - 24, my - 20, mx + 24, my + 20), fill=(150, 84, 52), outline=(110, 58, 34), width=3 * S)
    ell((mx - 12, my - 12, mx + 2, my - 2), fill=(182, 116, 78))
ell((tx - 66, ty - 40, tx - 40, ty - 22), fill=(80, 165, 85))   # basil
ell((tx + 52, ty - 12, tx + 78, ty + 6), fill=(80, 165, 85))

# ONE strand, mouth to mouth (the whole romance in a line)
strand = []
for i in range(41):
    t = i / 40
    x = (ax + 44) + (lx - 62 - (ax + 44)) * t
    y = (ay - 30) + (ly - 26 - (ay - 30)) * t + 118 * math.sin(math.pi * t) ** 1.4
    strand.append((x, y))
line(strand, (240, 196, 92), 9)
line([(x, y - 3) for x, y in strand], (252, 222, 140), 4)

# candle in a cheese wedge, behind the plate
chx, chy = tx, ty - 58
poly([(chx - 58, chy), (chx + 58, chy), (chx + 58, chy - 44)], fill=(248, 198, 64),
     outline=(205, 155, 30))
for hx, hy, hr in [(chx + 26, chy - 16, 11), (chx - 18, chy - 10, 8), (chx + 44, chy - 34, 7)]:
    ell((hx - hr, hy - hr, hx + hr, hy + hr), fill=(228, 172, 48))
rrect((chx - 11, chy - 118, chx + 11, chy - 40), 8, fill=(250, 244, 228), outline=(205, 190, 160), width=3 * S)
line([(chx - 11, chy - 92), (chx + 11, chy - 104)], (214, 70, 70), 7)
line([(chx - 11, chy - 64), (chx + 11, chy - 76)], (214, 70, 70), 7)
# flame + halo
halo = Image.new("RGBA", (W, W), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
for r, a in [(150, 30), (105, 42), (66, 58)]:
    hd.ellipse(b(chx - r, chy - 150 - r, chx + r, chy - 150 + r), fill=(255, 190, 90, a))
img.paste(Image.alpha_composite(img.convert("RGBA"), halo).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
poly([(chx, chy - 178), (chx - 17, chy - 128), (chx + 17, chy - 128)], fill=(255, 166, 48))
ell((chx - 17, chy - 146, chx + 17, chy - 114), fill=(255, 166, 48))
ell((chx - 8, chy - 140, chx + 8, chy - 116), fill=(255, 226, 140))

# tiny glasses of "wine" (ketchup) by each plate setting
for gx in (tx - 196, 690):
    gy = ty - 6 if gx < tx else ty - 26
    poly([(gx - 26, gy - 34), (gx + 26, gy - 34), (gx + 16, gy + 8), (gx - 16, gy + 8)],
         fill=(210, 235, 245, 110), outline=(220, 240, 250))
    poly([(gx - 21, gy - 16), (gx + 21, gy - 16), (gx + 15, gy + 6), (gx - 15, gy + 6)],
         fill=(214, 48, 44))
    line([(gx, gy + 8), (gx, gy + 34)], (220, 240, 250), 5)
    line([(gx - 20, gy + 36), (gx + 20, gy + 36)], (220, 240, 250), 5)

# hearts drifting up from the candle
def heart(cx, cy, s, col):
    ell((cx - s, cy - s * 0.7, cx, cy + s * 0.3), fill=col)
    ell((cx, cy - s * 0.7, cx + s, cy + s * 0.3), fill=col)
    poly([(cx - s * 0.92, cy), (cx + s * 0.92, cy), (cx, cy + s * 1.25)], fill=col)

heart(tx - 74, 392, 26, (244, 92, 116, 235))
heart(tx + 66, 356, 20, (244, 92, 116, 210))
heart(tx + 6, 300, 15, (250, 130, 150, 190))

# dim neighbours on the floor shelf, pretending not to watch
rrect((104, 742, 196, 868), 10, fill=(225, 235, 242), outline=(150, 175, 195), width=4 * S)
poly([(104, 742), (150, 700), (196, 742)], fill=(90, 150, 200))
rrect((104, 826, 196, 850), 6, fill=(90, 150, 200))
ell((126, 776, 142, 794), fill=(35, 45, 60)); ell((158, 776, 174, 794), fill=(35, 45, 60))
arc((134, 796, 168, 820), 15, 165, (35, 45, 60), 4)        # milk carton, quietly jealous

img = img.resize((1024, 1024), Image.LANCZOS)
img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
img.save("fridge.png", optimize=True)
print("wrote fridge.png", img.size)
