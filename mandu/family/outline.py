"""Add the colored ring + white sticker border, crop, and build a preview sheet."""
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
RAW, OUT = os.path.join(HERE, "raw"), os.path.join(HERE, "png")
os.makedirs(OUT, exist_ok=True)
colors = json.load(open(os.path.join(HERE, "outline_colors.json")))
EXPRS = ["basic", "happy", "flustered", "touched", "angry"]
KID_EXTRA = ["sleepy", "eating", "wow", "crying", "love", "pout"]
LABELS = {"sleepy": "졸림", "eating": "냠냠", "wow": "우와", "crying": "엉엉", "love": "하트", "pout": "삐짐", "basic": "기본", "happy": "신남", "flustered": "당황", "touched": "감동", "angry": "화남"}

COLOR_PX, WHITE_PX, PAD = 18, 16, 6


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def disk(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def sticker(path, color):
    im = np.array(Image.open(path).convert("RGBA"))
    m = COLOR_PX + WHITE_PX + PAD
    im = cv2.copyMakeBorder(im, m, m, m, m, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    a = (im[:, :, 3] > 8).astype(np.uint8) * 255
    # close small gaps so the outline hugs the silhouette smoothly
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, disk(10))
    ring = cv2.dilate(a, disk(COLOR_PX))
    white = cv2.dilate(ring, disk(WHITE_PX))
    ring = cv2.GaussianBlur(ring, (3, 3), 0)
    white = cv2.GaussianBlur(white, (3, 3), 0)
    h, w = a.shape
    base = np.zeros((h, w, 4), np.uint8)
    base[..., :3] = 255
    base[..., 3] = white
    col = np.zeros((h, w, 4), np.uint8)
    col[..., :3] = hex_rgb(color)
    col[..., 3] = ring
    out = Image.alpha_composite(Image.fromarray(base), Image.fromarray(col))
    out = Image.alpha_composite(out, Image.fromarray(im))
    return out.crop(out.getbbox())


def main():
    for cid, color in colors.items():
        for e in EXPRS + (KID_EXTRA if cid == 'mandu_kid' else []):
            sticker(os.path.join(RAW, f"{cid}_{e}.png"), color).save(os.path.join(OUT, f"{cid}_{e}.png"))

    # preview: original | 5 expressions
    originals = sys.argv[1:]  # optional, same order as colors
    cell, lab = 190, 34
    cols = 6 if originals else 5
    W, H = 40 + 230 + cols * cell, 110 + len(colors) * (cell + 10)
    sheet = Image.new("RGB", (W, H), "#FFF8EE")
    d = ImageDraw.Draw(sheet)
    font_b = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 30, index=1)
    font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 17, index=1)
    font_s = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15, index=1)
    d.text((40, 28), "만두 가족 표정 세트 (기존 스타일 리드로잉)", font=font_b, fill="#3B2A20")
    heads = (["기존"] if originals else []) + [LABELS[e] for e in EXPRS]
    for i, t in enumerate(heads):
        d.text((270 + i * cell + cell / 2, 88), t, font=font, fill="#8a6d55", anchor="mm")

    def paste(img, x, y):
        img = img.copy()
        img.thumbnail((cell - 22, cell - 22), Image.LANCZOS)
        sheet.paste(img, (int(x + (cell - img.width) / 2), int(y + (cell - img.height) / 2)), img)

    for r, (cid, color) in enumerate(colors.items()):
        y = 110 + r * (cell + 10)
        d.rounded_rectangle((24, y, W - 24, y + cell), 18, fill="white")
        d.text((44, y + cell / 2), cid.split("_", 1)[1], font=font_b, fill=hex_rgb(color), anchor="lm")
        c = 0
        if originals:
            paste(Image.open(originals[r]).convert("RGBA"), 270, y)
            c = 1
        for i, e in enumerate(EXPRS):
            paste(Image.open(os.path.join(OUT, f"{cid}_{e}.png")), 270 + (c + i) * cell, y)
    sheet.save(os.path.join(HERE, "preview_family.png"))

    # kid sheet: all 11 expressions, larger
    allk = EXPRS + KID_EXTRA
    kc = 230
    ks = Image.new("RGB", (40 + 6 * kc, 100 + 2 * (kc + 40)), "#FFF8EE")
    kd = ImageDraw.Draw(ks)
    kd.text((30, 24), "kid 표정 세트 (기본 5 + 아이 전용 6)", font=font_b, fill="#3B2A20")
    for i, e in enumerate(allk):
        r_, c_ = divmod(i, 6)
        x, y = 20 + c_ * kc, 90 + r_ * (kc + 40)
        kd.rounded_rectangle((x + 6, y, x + kc - 6, y + kc + 30), 18, fill="white" if e in EXPRS else "#FFF1D6")
        img = Image.open(os.path.join(OUT, f"mandu_kid_{e}.png"))
        img.thumbnail((kc - 30, kc - 30), Image.LANCZOS)
        ks.paste(img, (int(x + (kc - img.width) / 2), int(y + 8 + (kc - 30 - img.height) / 2)), img)
        kd.text((x + kc / 2, y + kc + 8), LABELS[e], font=font, fill="#8a6d55", anchor="mm")
    ks.save(os.path.join(HERE, "preview_kid.png"))


if __name__ == "__main__":
    main()
