# -*- coding: utf-8 -*-
"""Render an organic cinnabar-vermilion hand-stamped watercolor seal and multiply-blend it
into any perspective-tilted target ellipse on an AI-generated watercolor card."""
import argparse
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\STZHONGS.TTF",
    r"C:\Windows\Fonts\simkai.ttf",
    r"C:\Windows\Fonts\STXINGKA.TTF",
    r"C:\Windows\Fonts\simsun.ttc",
    r"C:\Windows\Fonts\msyhbd.ttc",
]


def find_font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_sparkle(draw, cx, cy, r, color):
    pts = [
        (cx, cy - r), (cx + r * 0.24, cy - r * 0.24),
        (cx + r, cy), (cx + r * 0.24, cy + r * 0.24),
        (cx, cy + r), (cx - r * 0.24, cy + r * 0.24),
        (cx - r, cy), (cx - r * 0.24, cy - r * 0.24),
    ]
    draw.polygon(pts, fill=color)


def make_handstamped_seal_rgba(title, sub, org, size=640, seed=202612):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = size // 2, size // 2
    vermilion = (204, 38, 28, 250)
    vermilion_mid = (198, 44, 34, 232)
    vermilion_soft = (206, 56, 44, 210)

    r_out, r_in = 282, 254
    d.ellipse((cx - r_out, cy - r_out, cx + r_out, cy + r_out), outline=vermilion, width=14)
    d.ellipse((cx - r_in, cy - r_in, cx + r_in, cy + r_in), outline=vermilion_mid, width=6)

    for deg in range(0, 360, 15):
        rad = math.radians(deg)
        px = cx + math.cos(rad) * 268
        py = cy + math.sin(rad) * 268
        dr = 5.0 if deg % 45 == 0 else 2.8
        d.ellipse((px - dr, py - dr, px + dr, py + dr), fill=vermilion)

    # Top anchor emblem
    ay = cy - 174
    d.ellipse((cx - 12, ay - 28, cx + 12, ay - 4), outline=vermilion, width=6)
    d.line([(cx, ay - 4), (cx, ay + 40)], fill=vermilion, width=7)
    d.line([(cx - 28, ay + 8), (cx + 28, ay + 8)], fill=vermilion, width=6)
    d.arc((cx - 36, ay - 2, cx + 36, ay + 44), start=15, end=165, fill=vermilion, width=7)

    # Bottom wave lines
    for dy_w, amp, w_len in [(158, 8, 148), (180, 7, 108)]:
        pts = [(cx + x_off, cy + dy_w + math.sin(x_off / 18.0) * amp) for x_off in range(-w_len, w_len + 1, 6)]
        d.line(pts, fill=vermilion_mid, width=6)

    d.line([(cx - 208, cy - 84), (cx + 208, cy - 84)], fill=vermilion_soft, width=4)
    d.line([(cx - 196, cy + 112), (cx + 196, cy + 112)], fill=vermilion_soft, width=4)

    f_main = find_font(98)
    f_sub = find_font(56)
    f_tiny = find_font(30)
    d.text((cx, cy - 22), title, font=f_main, fill=vermilion, anchor="mm", stroke_width=2, stroke_fill=vermilion)
    if sub:
        d.text((cx, cy + 62), sub, font=f_sub, fill=vermilion, anchor="mm", stroke_width=1, stroke_fill=vermilion)
    if org:
        d.text((cx, cy - 110), org, font=f_tiny, fill=vermilion_mid, anchor="mm", stroke_width=1, stroke_fill=vermilion_mid)

    # Organic paper-grain mottling so paper fibers shine through red ink
    rng = np.random.default_rng(seed)
    noise_small = rng.uniform(0.76, 1.06, (size // 4, size // 4)).astype(np.float32)
    noise_im = Image.fromarray((np.clip(noise_small, 0, 1) * 255).astype(np.uint8), "L").resize(
        (size, size), Image.Resampling.BILINEAR
    )
    fine_noise = rng.uniform(0.84, 1.04, (size, size)).astype(np.float32)
    grain = (np.array(noise_im, dtype=np.float32) / 255.0) * fine_noise
    yy, xx = np.mgrid[0:size, 0:size]
    edge_var = 0.92 + 0.10 * np.sin(xx / 48.0) * np.cos(yy / 44.0)

    bleed = img.filter(ImageFilter.GaussianBlur(0.7))
    arr = np.array(bleed, dtype=np.float32)
    arr[:, :, 3] = np.clip(arr[:, :, 3] * grain * edge_var, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def stamp_onto_base(base_path, out_path, title, sub, org, cx, cy, target_w, target_h, tilt=-14, card_rot=-6):
    im = Image.open(base_path).convert("RGB")
    w, h = im.size
    base = ImageEnhance.Brightness(im).enhance(1.03)
    base = ImageEnhance.Color(base).enhance(1.07)
    base_arr = np.array(base, dtype=np.float32)

    seal = make_handstamped_seal_rgba(title, sub, org, size=640)
    seal = seal.rotate(tilt, resample=Image.Resampling.BICUBIC, expand=False)
    seal_proj = seal.resize((target_w, target_h), Image.Resampling.LANCZOS)
    if card_rot:
        seal_proj = seal_proj.rotate(card_rot, resample=Image.Resampling.BICUBIC, expand=True)

    sw, sh = seal_proj.size
    seal_canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    seal_canvas.paste(seal_proj, (cx - sw // 2, cy - sh // 2), seal_proj)
    s_arr = np.array(seal_canvas, dtype=np.float32)

    alpha = (s_arr[:, :, 3:4] / 255.0) * 0.94
    s_rgb = s_arr[:, :, :3]
    mult_rgb = (base_arr * s_rgb) / 255.0
    blended = mult_rgb * 0.72 + s_rgb * 0.28
    out_arr = base_arr * (1.0 - alpha) + blended * alpha

    yy, xx = np.mgrid[0:h, 0:w]
    dx = (xx - cx) / (target_w * 0.85)
    dy = (yy - cy) / (target_h * 0.85)
    halo = np.exp(-(dx * dx + dy * dy) * 1.55) * 0.14
    gold = np.array([255.0, 228.0, 148.0], dtype=np.float32)
    out_arr = out_arr * (1.0 - halo[:, :, None] * 0.18) + gold[None, None, :] * (halo[:, :, None] * 0.36)

    out_im = Image.fromarray(np.clip(out_arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rx, ry = int(target_w * 0.52), int(target_h * 0.56)
    stars = [
        (cx - rx, cy - ry, 14, (242, 174, 58, 225)),
        (cx + rx, cy - ry, 13, (216, 76, 56, 220)),
        (cx + rx + 12, cy + ry - 20, 12, (242, 174, 58, 220)),
        (cx - rx, cy + ry - 10, 11, (226, 102, 66, 210)),
        (cx, cy - ry - 38, 10, (246, 184, 68, 215)),
    ]
    for sx, sy, sr, scol in stars:
        draw_sparkle(d, sx, sy, sr, scol)
    out_im = Image.alpha_composite(out_im, ov).convert("RGB")

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    out_im.save(out_path, "PNG", optimize=True)
    print(f"Stamped watercolor seal -> {out_path} ({os.path.getsize(out_path)/1024:.1f} KB)")


def main():
    p = argparse.ArgumentParser(description="Stamp perspective-aligned watercolor seal onto AI card")
    p.add_argument("--base", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--title", required=True, help="Main 4-char seal text (e.g. 周六顺风)")
    p.add_argument("--sub", default="", help="Secondary line (e.g. · 一次通关 ·)")
    p.add_argument("--org", default="", help="Top micro label (e.g. 集美轮机 · 蓝鲸灵)")
    p.add_argument("--cx", type=int, required=True)
    p.add_argument("--cy", type=int, required=True)
    p.add_argument("--w", type=int, default=264)
    p.add_argument("--h", type=int, default=198)
    p.add_argument("--tilt", type=float, default=-14.0)
    p.add_argument("--card-rot", type=float, default=-6.0)
    args = p.parse_args()
    stamp_onto_base(args.base, args.out, args.title, args.sub, args.org, args.cx, args.cy, args.w, args.h, args.tilt, args.card_rot)


if __name__ == "__main__":
    main()
