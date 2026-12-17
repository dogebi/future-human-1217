#!/usr/bin/env python3
"""Replace on-frame 李尚龙 with 许龙焕 in the 4 quoted stills.
Edits: small gold header on all 4 frames, intro body line, 2027 CTA pill text.
Background under replaced text is rebuilt by vertical interpolation of clean rows.
"""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = pathlib.Path(__file__).resolve().parent.parent
FR = BASE / "assets" / "frames"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SERIF_R = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
GOLD = (226, 180, 84)


def vfill(arr, x0, x1, y0, y1):
    """Rebuild box [x0,x1) x [y0,y1) by vertical linear interpolation between rows y0-1 and y1."""
    top = arr[y0 - 1, x0:x1].astype(np.float32)
    bot = arr[y1, x0:x1].astype(np.float32)
    h = y1 - y0
    for k in range(h):
        t = (k + 1) / (h + 1)
        arr[y0 + k, x0:x1] = np.clip(top * (1 - t) + bot * t, 0, 255).astype(np.uint8)


def text_layer(text, font_path, size, color, tracking=0.0, glow=0.0, glow_color=None, glow_alpha=0.55):
    """Render text with optional per-glyph tracking + soft glow on transparent RGBA canvas."""
    font = ImageFont.truetype(font_path, size, index=2)
    # measure ink bbox
    tmp = Image.new("L", (10, 10))
    d = ImageDraw.Draw(tmp)
    # compute total width
    widths = []
    for ch in text:
        widths.append(d.textlength(ch, font=font))
    total_w = sum(widths) + tracking * (len(text) - 1) if text else 0
    pad = 16
    W = int(total_w + pad * 2 + 8)
    H = int(size * 2 + pad * 2)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(canvas)
    x = pad
    for ch, w in zip(text, widths):
        dr.text((x, pad), ch, font=font, fill=color + (255,))
        x += w + tracking
    ink = canvas.getbbox()
    cropped = canvas.crop(ink)
    if glow > 0:
        g = Image.new("RGBA", (cropped.width + pad * 4, cropped.height + pad * 4), (0, 0, 0, 0))
        g.paste(cropped, (pad * 2, pad * 2))
        ga = g.split()[3].filter(ImageFilter.GaussianBlur(glow)).point(lambda v: int(v * glow_alpha))
        gc = glow_color or color
        glow_img = Image.new("RGBA", g.size, gc + (0,))
        glow_img.putalpha(ga)
        glow_img.alpha_composite(g)
        return glow_img, pad * 2
    return cropped, 0


def paste_text(im, text, font_path, size, color, xy_ink, tracking=0.0, glow=0.0):
    layer, off = text_layer(text, font_path, size, color, tracking=tracking, glow=glow)
    # xy_ink is desired top-left of the *ink* box
    x = int(round(xy_ink[0] - off))
    y = int(round(xy_ink[1] - off))
    im.alpha_composite(layer, (x, y))


def patch_header(path):
    im = Image.open(path).convert("RGB")
    arr = np.array(im)
    orig = arr.copy()
    # wipe existing header text, feathered so the patch edges are invisible;
    # keep the left dot and the right rule (starts near x=435) untouched
    x0, x1, y0, y1 = 286, 430, 80, 124
    vfill(arr, x0, x1, y0, y1)
    # build soft mask: 1 over text bbox (296..426, 88..116), feathered to 0 at patch edge
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
    fx = np.clip((xx - x0) / 10.0, 0, 1) * np.clip((x1 - xx) / 10.0, 0, 1)
    fy = np.clip((yy - y0) / 8.0, 0, 1) * np.clip((y1 - yy) / 8.0, 0, 1)
    # raise mask to 1 across the core text zone
    core = (xx >= 296) & (xx <= 426) & (yy >= 88) & (yy <= 116)
    mask = np.where(core, 1.0, fx * fy)
    arr = (orig.astype(np.float32) * (1 - mask[:, :, None]) + arr.astype(np.float32) * mask[:, :, None]).round().clip(0, 255).astype(np.uint8)
    im = Image.fromarray(arr).convert("RGBA")
    txt = "许龙焕的AI"
    layer, _ = text_layer(txt, SERIF_R, 18, GOLD, tracking=5.2, glow=2.2, glow_color=(228, 175, 70), glow_alpha=0.42)
    alpha = np.array(layer.split()[3])
    ys, xs = np.where(alpha > 40)
    ink_top = ys.min()
    cx = 365.0
    x = int(round(cx - layer.width / 2))
    y = int(round(93 - ink_top))
    im.alpha_composite(layer, (x, y))
    im.convert("RGB").save(path, quality=93)


def patch_body():
    path = FR / "intro.jpg"
    im = Image.open(path).convert("RGB")
    arr = np.array(im)
    # wipe gold name + AI only, keep 我是 (white) and 。 (cream)
    x0, x1, y0, y1 = 205, 538, 566, 650
    vfill(arr, x0, x1, y0, y1)
    im = Image.fromarray(arr).convert("RGBA")
    # gold sample median from original frame roughly (230,186,99)
    paste_text(im, "许龙焕的AI", SERIF_B, 62, (232, 187, 98), (212, 579), tracking=0.0, glow=0)
    im.convert("RGB").save(path, quality=93)


def patch_pill():
    path = FR / "2027.jpg"
    im = Image.open(path).convert("RGB")
    arr = np.array(im)
    # wipe 李尚龙 inside the gold pill, interpolating pill's vertical shading
    x0, x1, y0, y1 = 356, 461, 876, 919
    vfill(arr, x0, x1, y0, y1)
    im = Image.fromarray(arr).convert("RGBA")
    paste_text(im, "许龙焕", SERIF_B, 34, (25, 7, 0), (360, 882), tracking=0.0, glow=0)
    im.convert("RGB").save(path, quality=93)


def main():
    for name in ("table", "2056", "2027"):
        patch_header(FR / f"{name}.jpg")
        print("header patched", name)
    patch_header(FR / "intro.jpg")
    print("header patched intro")
    patch_body()
    patch_pill()
    print("body + pill patched")


if __name__ == "__main__":
    main()
