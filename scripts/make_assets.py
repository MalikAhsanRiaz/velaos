#!/usr/bin/env python3
"""Generate VelaOS wallpapers + desktop concept mockup with PIL."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H = 1920, 1080

def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for n in names:
        try: return ImageFont.truetype(n, size)
        except Exception: pass
    return ImageFont.load_default()

def lerp(a, b, t): return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))

def gradient(stops, angle=35, glow=None, seed=7):
    """Multi-stop diagonal gradient with soft glow blobs + grain."""
    img = Image.new("RGB", (W, H))
    px = img.load()
    rad = math.radians(angle); dx, dy = math.cos(rad), math.sin(rad)
    maxd = abs(W*dx) + abs(H*dy)
    for y in range(H):
        for x in range(0, W, 2):
            t = (x*dx + y*dy) / maxd
            t = max(0.0, min(1.0, t))
            seg = t * (len(stops)-1); i = min(int(seg), len(stops)-2)
            c = lerp(stops[i], stops[i+1], seg-i)
            px[x, y] = c
            if x+1 < W: px[x+1, y] = c
    if glow:
        overlay = Image.new("RGB", (W, H), (0, 0, 0))
        d = ImageDraw.Draw(overlay)
        for (cx, cy, r, col) in glow:
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=col)
        overlay = overlay.filter(ImageFilter.GaussianBlur(220))
        img = Image.blend(img, Image.new("RGB", (W, H), (0,0,0)), 0)  # copy
        from PIL import ImageChops
        img = ImageChops.screen(img, overlay)
    # subtle diagonal light streaks
    streak = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(streak)
    for i in range(5):
        x0 = -400 + i*520
        d.polygon([(x0, H), (x0+260, H), (x0+900, 0), (x0+640, 0)],
                  fill=(255, 255, 255, 14))
    img = Image.alpha_composite(img.convert("RGBA"), streak).convert("RGB")
    # grain
    rnd = random.Random(seed)
    noise = Image.effect_noise((W//2, H//2), 14).resize((W, H)).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.035)
    return img

WALLS = {
    "vela-aurora.png": ([(10,16,48),(16,90,110),(64,190,170),(120,90,200)],
                         [(420,260,420,(0,90,80)),(1560,820,480,(60,30,110))]),
    "vela-dusk.png":   ([(24,16,54),(110,44,92),(226,110,80),(250,190,110)],
                         [(1500,300,440,(120,50,20)),(360,880,420,(50,20,80))]),
    "vela-mint.png":   ([(8,42,52),(14,120,110),(90,210,170),(210,245,220)],
                         [(480,820,460,(0,100,70)),(1600,240,400,(40,90,60))]),
    "vela-graphite.png": ([(10,12,20),(26,32,48),(52,64,88),(90,110,140)],
                         [(1500,820,460,(20,30,60)),(380,240,380,(10,20,40))]),
}

def rounded(draw, box, r, **kw): draw.rounded_rectangle(box, radius=r, **kw)

def mockup(base):
    img = base.convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    # top bar
    d.rounded_rectangle([28, 22, W-28, 76], 18, fill=(14,18,30,150),
                        outline=(255,255,255,60), width=1)
    d.text((52, 36), "VelaOS", font=font(26, True), fill=(240,246,255,255))
    d.text((W-330, 38), "Tue 30 Dec   21:45", font=font(24), fill=(230,238,255,255))
    # window card
    wx, wy, ww, wh = 300, 170, 860, 560
    d.rounded_rectangle([wx+10, wy+16, wx+ww+10, wy+wh+16], 26, fill=(0,0,0,90))
    d.rounded_rectangle([wx, wy, wx+ww, wy+wh], 26, fill=(18,24,40,205),
                        outline=(255,255,255,70), width=1)
    for i, c in enumerate([(255,95,86),(255,189,46),(39,201,63)]):
        d.ellipse([wx+28+i*34, wy+24, wx+50+i*34, wy+46], fill=c+(255,))
    d.text((wx+150, wy+20), "Welcome to VelaOS", font=font(26, True),
           fill=(240,246,255,255))
    lines = ["Your old laptop, feeling new again.",
             "", "•  Fast on 2-4 GB RAM", "•  Debian 13 + Wayland",
             "•  Dock, launcher, clean settings",
             "•  Flatpak apps and gaming ready"]
    y = wy + 110
    for ln in lines:
        d.text((wx+48, y), ln, font=font(30), fill=(214,226,248,255)); y += 52
    d.rounded_rectangle([wx+48, wy+wh-96, wx+300, wy+wh-36], 16,
                        fill=(64,170,255,235))
    d.text((wx+82, wy+wh-82), "Get started", font=font(28, True), fill=(255,255,255,255))
    # launcher card
    lx, ly, lw, lh = 1240, 170, 400, 560
    d.rounded_rectangle([lx+8, ly+14, lx+lw+8, ly+lh+14], 26, fill=(0,0,0,90))
    d.rounded_rectangle([lx, ly, lx+lw, ly+lh], 26, fill=(16,22,38,215),
                        outline=(255,255,255,70), width=1)
    d.rounded_rectangle([lx+28, ly+28, lx+lw-28, ly+88], 16, fill=(255,255,255,34))
    d.text((lx+48, ly+44), "Search apps", font=font(26), fill=(190,202,228,255))
    apps = [("Firefox",(255,140,60)),("Files",(90,170,255)),("Terminal",(60,70,90)),
            ("Music",(230,90,160)),("Photos",(90,210,150)),("Settings",(150,160,190))]
    for i,(name,col) in enumerate(apps):
        cx = lx + 58 + (i % 3)*118; cy = ly + 140 + (i//3)*150
        d.rounded_rectangle([cx, cy, cx+84, cy+84], 22, fill=col+(255,))
        d.text((cx+42, cy+104), name, font=font(21), fill=(228,236,252,255), anchor="ma")
    # dock
    dw, dh = 760, 96; dx, dy = (W-dw)//2, H-dh-34
    d.rounded_rectangle([dx, dy, dx+dw, dy+dh], 28, fill=(14,18,30,165),
                        outline=(255,255,255,70), width=1)
    icons = [(120,200,255),(255,140,60),(90,170,255),(60,70,90),
             (230,90,160),(90,210,150),(150,160,190),(255,95,86)]
    for i,col in enumerate(icons):
        cx = dx + 34 + i*88
        d.rounded_rectangle([cx, dy+16, cx+64, dy+80], 18, fill=col+(255,))
        if i in (0,2,5):
            d.ellipse([cx+26, dy+84, cx+38, dy+92], fill=(255,255,255,230))
    d.text((36, H-58), "Concept mockup", font=font(22), fill=(255,255,255,170))
    return img.convert("RGB")

def main():
    wp = ROOT/"assets/wallpapers"; sp = ROOT/"assets/screenshots"
    wp.mkdir(parents=True, exist_ok=True); sp.mkdir(parents=True, exist_ok=True)
    made = {}
    for name,(stops,glow) in WALLS.items():
        img = gradient(stops, glow=glow, seed=hash(name) % 9999)
        img.save(wp/name); made[name] = img; print("wallpaper", name, img.size)
    m = mockup(made["vela-aurora.png"])
    m.save(sp/"desktop-mockup.png"); print("mockup", m.size)

if __name__ == "__main__":
    main()
