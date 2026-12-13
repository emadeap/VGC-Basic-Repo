#!/usr/bin/env python3
"""Numbered, phone-readable storyboard sheets from HyperFrames snapshot stills."""
import glob, os, re, sys
from PIL import Image, ImageDraw, ImageFont

ver = sys.argv[1] if len(sys.argv) > 1 else "v1"
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "qc", f"storyboard-{ver}")
LABELS_V1 = [
    (0.0, "S1 Hook"), (4.2, "S2 Revisi"), (10.6, "S3 Draf ke-7"), (14.2, "S4 Soalan"),
    (17.2, "S5 Serah"), (21.8, "S6 Heat press 3D"), (25.4, "S7 Sedondon"),
]
# v2+: scenes retimed to the user's ElevenLabs voiceover
LABELS_V2 = [
    (0.0, "S1 Hook"), (3.9, "S2 Revisi"), (8.45, "S3 Draf ke-7"), (10.8, "S4 Soalan"),
    (13.15, "S5 Serah"), (18.6, "S6 Heat press 3D"), (22.7, "S7 Sedondon"),
]
LABELS = LABELS_V1 if ver == "v1" else LABELS_V2
def scene(t):
    return [n for s, n in LABELS if t >= s - 1e-6][-1]
raws = sorted(glob.glob(os.path.join(root, "raw", "frame-*-at-*.png")), key=lambda p: int(re.search(r"frame-(\d+)", p).group(1)))
fd = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font = ImageFont.truetype(fd, 34); small = ImageFont.truetype(fd, 26)
full = os.path.join(root, "frames"); os.makedirs(full, exist_ok=True)
items = []
for i, p in enumerate(raws, 1):
    t = float(re.search(r"at-([\d.]+)s", p).group(1))
    lab = f"{i:02d} · {scene(t)} · {ver} · {t:05.2f}s"
    im = Image.open(p).convert("RGB")
    out = os.path.join(full, f"{i:02d}_{scene(t).split()[0]}_t{t:05.2f}s_{ver}.jpg")
    im.save(out, quality=90)
    items.append((lab, im))
TW, TH = 520, 924
per = 6
pages = (len(items) + per - 1) // per
for pg in range(pages):
    chunk = items[pg * per:(pg + 1) * per]
    W = 3 * TW + 4 * 20; H = 90 + 2 * (TH + 60) + 3 * 20
    sheet = Image.new("RGB", (W, H), (24, 24, 27))
    d = ImageDraw.Draw(sheet)
    d.text((20, 26), f"VGC-FT01 Heat Press · Storyboard {ver} · helaian {pg + 1}/{pages} · 9:16 · 30 s", font=font, fill=(255, 255, 255))
    for k, (lab, im) in enumerate(chunk):
        x = 20 + (k % 3) * (TW + 20); y = 90 + (k // 3) * (TH + 60 + 20)
        d.text((x, y + 10), lab, font=small, fill=(255, 190, 120))
        sheet.paste(im.resize((TW, TH), Image.LANCZOS), (x, y + 50))
    sheet.save(os.path.join(root, f"contact-sheet-{ver}-p{pg + 1}.jpg"), quality=88)
print(pages, "pages,", len(items), "frames")
