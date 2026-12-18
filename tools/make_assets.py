#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark indigo (#818cf8) kanban mission board with five
status columns, mission cards and confidence bars.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#818cf8"
ACCENT2 = "#c084fc"


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


COLUMNS = [
    ("CONCEPT", (100, 116, 139), [("Quiet Comet", 44), ("Tidewater", 38)]),
    ("FUNDED", (56, 189, 248), [("Verdant GH", 83), ("Northlight", 71)]),
    ("BUILDING", hx(ACCENT), [("Ember Probe", 64), ("Dust Runner", 55)]),
    ("TESTING", hx(ACCENT2), [("Solstice Sail", 47), ("Aurora Relay", 78)]),
    ("READY", (52, 211, 153), [("Harbor Module", 92), ("Polar Beacon", 88)]),
]


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (7, 8, 24))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(int(7 + 14 * y / H), int(8 + 12 * y / H), int(24 + 34 * y / H)))
    d.ellipse([-180, -240, 460, 300], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 430, 1380, 920], fill=hx(ACCENT2) + (42,))
    # header pills
    d.rounded_rectangle([48, 34, 620, 90], 28, fill=(255, 255, 255, 18),
                        outline=(165, 180, 252, 90))
    d.text((72, 48), "ARA 1494 · Future Missions Board", font=font(25, True),
           fill=(238, 242, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 90], 28,
                            fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 15, 50), lab, font=font(20, True),
               fill=(20, 18, 51) if i == 0 else (220, 228, 255))
    d.text((52, 112), "10 missions · mean confidence 66% · 5 honest alerts",
           font=font(27, True), fill=(240, 244, 255))
    # kanban columns; highlight sweeps across columns with t
    highlight = int(t * 5) % 5
    col_w, gap, x0, y0 = 212, 14, 48, 176
    for i, (label, color, cards) in enumerate(COLUMNS):
        x = x0 + i * (col_w + gap)
        glow = 90 if i == highlight else 34
        d.rounded_rectangle([x, y0, x + col_w, 700], 22,
                            fill=(10, 12, 40, 190), outline=color + (glow + 120,), width=3)
        d.rectangle([x + 14, y0 + 12, x + col_w - 14, y0 + 18], fill=color)
        d.text((x + 16, y0 + 30), label, font=font(19, True), fill=(238, 242, 255))
        d.ellipse([x + col_w - 48, y0 + 26, x + col_w - 14, y0 + 60],
                  fill=hx(ACCENT) + (70,), outline=(165, 180, 252, 160))
        d.text((x + col_w - 38, y0 + 32), "2", font=font(19, True), fill=(255, 255, 255))
        for j, (name, conf) in enumerate(cards):
            cy = y0 + 84 + j * 168
            d.rounded_rectangle([x + 14, cy, x + col_w - 14, cy + 146], 16,
                                fill=(255, 255, 255, 20), outline=(255, 255, 255, 45))
            d.text((x + 28, cy + 16), name, font=font(19, True), fill=(255, 255, 255))
            d.text((x + 28, cy + 48), "confidence", font=font(16), fill=(185, 194, 245))
            d.rounded_rectangle([x + 28, cy + 84, x + col_w - 28, cy + 102], 9,
                                fill=(255, 255, 255, 35))
            grown = conf * (0.55 + 0.45 * min(1.0, t * 1.6))
            bar_color = (239, 68, 68) if conf < 50 else hx(ACCENT)
            d.rounded_rectangle([x + 28, cy + 84,
                                 x + 28 + (col_w - 56) * grown / 100, cy + 102],
                                9, fill=bar_color)
            d.text((x + 28, cy + 112), f"{conf}%", font=font(20, True),
                   fill=(230, 236, 255))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
