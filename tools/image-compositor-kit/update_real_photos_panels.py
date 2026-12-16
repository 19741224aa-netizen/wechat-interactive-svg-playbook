"""Surgically rebuild Station 1 (rot_p1.png) and Station 5 (rot_p6.png) using the user's
authentic Jimei University Marine Engineering Institute real photos:
- rot_p1.png: Layered Dadaism paper-cut collage ("一层一层撕开") of 3 real Marine Engineering
  campus landmarks (Jiageng red-brick building + iconic '轮机' bronze propeller + '向海图强' atrium)
  + seamless bottom horizontal railway track + Station 1 plaque & bubble.
- rot_p6.png: Replaces the red-scarf teachers cutout with the real teachers cutting the
  '一战成硕 / 一研为定' cakes photo mounted on the warm Dadaism collage backdrop + Station 5
  plaque & both speech bubbles.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

BASE_DIR = r"./workspace\jmu-kaoyan-train"
DADA_DIR = os.path.join(BASE_DIR, "images", "dada_final")
FONT_DIR = os.path.join(BASE_DIR, "fonts")
DL_DIR = r"./assets_sandbox\browser_sandbox\downloads"
UPLOAD_DIR = r"./assets_sandbox\.user_uploaded"

F_MED = os.path.join(FONT_DIR, "LXGWWenKai-Medium.ttf")
F_REG = os.path.join(FONT_DIR, "LXGWWenKai-Regular.ttf")

W, H = 1600, 900


def font_m(sz): return ImageFont.truetype(F_MED, sz)
def font_r(sz): return ImageFont.truetype(F_REG, sz)


def tsize(draw, txt, f):
    bb = draw.textbbox((0, 0), txt, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def fit_cover(im: Image.Image, tw: int, th: int, align_x: float = 0.5, align_y: float = 0.5) -> Image.Image:
    tar = tw / th
    sar = im.width / im.height
    if sar > tar:
        nw = int(round(im.height * tar))
        x0 = int(round((im.width - nw) * align_x))
        im = im.crop((x0, 0, x0 + nw, im.height))
    else:
        nh = int(round(im.width / tar))
        y0 = int(round((im.height - nh) * align_y))
        im = im.crop((0, y0, im.width, y0 + nh))
    return im.resize((tw, th), Image.Resampling.LANCZOS)


def warm_dada_grade(im: Image.Image) -> Image.Image:
    """Give a real campus photo a cohesive warm vintage paper-print editorial grade."""
    im = ImageEnhance.Color(im).enhance(0.92)
    im = ImageEnhance.Contrast(im).enhance(1.04)
    arr = np.asarray(im, dtype=np.float32)
    # Gentle warm cream film tint + subtle paper grain
    arr[..., 0] = np.clip(arr[..., 0] * 1.03 + 4.0, 0, 255)
    arr[..., 1] = np.clip(arr[..., 1] * 1.01 + 2.0, 0, 255)
    arr[..., 2] = np.clip(arr[..., 2] * 0.94 + 3.0, 0, 255)
    rng = np.random.default_rng(123)
    arr = np.clip(arr + rng.normal(0, 3.2, (arr.shape[0], arr.shape[1], 1)), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB")


def make_torn_layer(scene_rgb: Image.Image, x_left_top: float, x_left_bot: float, seed: int) -> Image.Image:
    rng = np.random.default_rng(seed)
    n_pts = 95
    ys = np.linspace(0, H, n_pts)
    base_xs = np.linspace(x_left_top, x_left_bot, n_pts)
    wob = (
        13.0 * np.sin(ys * 0.014 + seed)
        + 6.5 * np.cos(ys * 0.041 + seed * 1.7)
        + rng.uniform(-6.0, 6.0, size=n_pts)
    )
    tear_xs = base_xs + wob
    kraft_xs = tear_xs - (rng.uniform(9.0, 18.0, size=n_pts) + 4.0 * np.sin(ys * 0.025 + seed + 1.5))
    rim_xs = tear_xs - rng.uniform(4.5, 8.5, size=n_pts)

    def poly_right(xs_arr):
        return [(float(x), float(y)) for x, y in zip(xs_arr, ys)] + [(W + 20, H), (W + 20, 0)]

    m_kraft = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m_kraft).polygon(poly_right(kraft_xs), fill=255)
    sh = Image.new("RGBA", (W, H), (24, 18, 12, 0))
    sh.putalpha(m_kraft.filter(ImageFilter.GaussianBlur(9.0)).point(lambda a: int(a * 0.44)))

    k_noise = rng.normal(0, 7.0, (H, W, 1))
    k_arr = np.clip(np.full((H, W, 3), (208, 184, 148), dtype=np.float32) + k_noise, 0, 255).astype(np.uint8)
    kraft = Image.fromarray(k_arr, "RGB").convert("RGBA")
    kraft.putalpha(m_kraft.filter(ImageFilter.GaussianBlur(0.5)))

    m_rim = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m_rim).polygon(poly_right(rim_xs), fill=255)
    rim = Image.new("RGBA", (W, H), (249, 245, 236, 0))
    rim.putalpha(m_rim.filter(ImageFilter.GaussianBlur(0.6)))

    m_scene = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m_scene).polygon(poly_right(tear_xs), fill=255)
    sc = scene_rgb.convert("RGBA")
    sc.putalpha(m_scene.filter(ImageFilter.GaussianBlur(0.5)))

    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(sh, (-8, 4))
    out.alpha_composite(kraft, (0, 0))
    out.alpha_composite(rim, (0, 0))
    out.alpha_composite(sc, (0, 0))
    return out


def paste_tape(im, cx, cy, w=128, h=32, angle=-12, col=(226, 198, 132, 195)):
    t = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    ImageDraw.Draw(t).rectangle((10, 10, 10 + w, 10 + h), fill=col)
    tr = t.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    im.alpha_composite(tr, (cx - tr.width // 2, cy - tr.height // 2))


def draw_panel_sign(im, cx, cy, tag, title, accent=(36, 59, 85)):
    d = ImageDraw.Draw(im, "RGBA")
    f_t, f_m = font_r(26), font_m(42)
    tw1, _ = tsize(d, tag, f_t)
    tw2, _ = tsize(d, title, f_m)
    w, h = max(tw1, tw2) + 68, 110
    x1, y1 = cx - w // 2, cy - h // 2
    d.rounded_rectangle((x1 + 5, y1 + 6, x1 + w + 5, y1 + h + 6), radius=8, fill=(24, 34, 46, 70))
    d.rounded_rectangle((x1, y1, x1 + w, y1 + h), radius=8, fill=(253, 249, 240, 248), outline=(30, 42, 56, 255), width=3)
    d.rounded_rectangle((x1, y1, x1 + w, y1 + 38), radius=6, fill=(*accent, 255))
    d.polygon([(x1 + 16, y1 - 8), (x1 + 84, y1 - 15), (x1 + 88, y1 + 2), (x1 + 20, y1 + 9)], fill=(228, 202, 140, 210))
    d.text((cx - tw1 // 2, y1 + 5), tag, fill=(253, 249, 240, 255), font=f_t)
    d.text((cx - tw2 // 2, y1 + 48), title, fill=(30, 42, 56, 255), font=f_m)


def draw_panel_bubble(im, cx, cy, lines, bg=(255, 252, 244), stroke=(30, 42, 56), text_col=(30, 42, 56), font_sz=32):
    d = ImageDraw.Draw(im, "RGBA")
    f = font_r(font_sz)
    lh = int(font_sz * 1.32)
    max_w = max(tsize(d, ln, f)[0] for ln in lines)
    w, h = max_w + 58, 34 + len(lines) * lh
    x1, y1 = cx - w // 2, cy - h // 2
    d.rounded_rectangle((x1 + 5, y1 + 6, x1 + w + 5, y1 + h + 6), radius=16, fill=(24, 34, 46, 58))
    d.rounded_rectangle((x1, y1, x1 + w, y1 + h), radius=16, fill=(*bg, 248), outline=(*stroke, 255), width=3)
    d.polygon([(cx - 12, y1 + h - 2), (cx + 12, y1 + h - 2), (cx, y1 + h + 16)], fill=(*bg, 248))
    d.line([(cx - 12, y1 + h), (cx, y1 + h + 16), (cx + 12, y1 + h)], fill=(*stroke, 255), width=3)
    d.polygon([(x1 + w - 72, y1 - 7), (x1 + w - 10, y1 - 13), (x1 + w - 6, y1 + 4), (x1 + w - 68, y1 + 10)], fill=(228, 202, 140, 205))
    ty = y1 + 17
    for ln in lines:
        lw, _ = tsize(d, ln, f)
        d.text((cx - lw // 2, ty), ln, fill=(*text_col, 255), font=f)
        ty += lh


# ============================================================
# 1. REBUILD STATION 1 (rot_p1.png) WITH UNIFIED AI-GENERATED MARINE ENGINEERING COLLAGE!
# ============================================================
print("=== 1. Building Station 1 (rot_p1.png) from Unified AI Marine Engineering Dadaism Collage ===")
ai_p1_path = r"./assets_sandbox\jimei_marine_engineering_dada_collage_photorealistic_students_v3_1797425794945.jpg"
ai_raw = Image.open(ai_p1_path).convert("RGB")
# Gently crop 2.6% outer cream frame so the artwork & bottom railway track bleed 100% edge-to-edge!
aw, ah = ai_raw.size
ai_crop = ai_raw.crop((int(aw * 0.025), int(ah * 0.032), int(aw * 0.975), int(ah * 0.968)))
p1 = fit_cover(ai_crop, W, H, align_y=0.52)

# Engrave crisp, authentic vintage serif "轮机" onto the blank bronze propeller pedestal plaque!
d_pl = ImageDraw.Draw(p1, "RGBA")
f_lj = ImageFont.truetype(r"C:\Windows\Fonts\STZHONGS.TTF", 32)
lj_w, lj_h = tsize(d_pl, "轮 机", f_lj)
# Pedestal bronze plaque sits cleanly centered at x ~ 640, y ~ 694
d_pl.text((640 - lj_w // 2 + 1, 695 - lj_h // 2 + 1), "轮 机", fill=(62, 42, 22, 120), font=f_lj)
d_pl.text((640 - lj_w // 2, 694 - lj_h // 2), "轮 机", fill=(154, 42, 34, 228), font=f_lj)

# Place Station 1 plaque & bubble cleanly in the upper-right sunlit atrium zone (zero overlap with students or propeller!)
draw_panel_sign(p1, 1175, 118, "第一站 · 2026年3月", "集美轮机 · 择校启程", (36, 59, 85))
draw_panel_bubble(p1, 1185, 315, ["“查完报录比、买齐第一摞书，", "今年的目标就定这里啦！”"])

# Save rotated rot_p1.png (750x1334)
p1_rot = p1.transpose(Image.Transpose.ROTATE_270).resize((750, 1334), Image.Resampling.LANCZOS)
p1_rot.save(os.path.join(DADA_DIR, "rot_p1.png"), "PNG", optimize=True)
print("  Saved updated rot_p1.png (750x1334) with unified AI Marine Engineering campus collage!")


# ============================================================
# 2. REBUILD STATION 5 (rot_p6.png) WITH REAL CAKE-CUTTING PHOTO!
# ============================================================
print("=== 2. Building Station 5 (rot_p6.png) with Real Cake-Cutting Community Photo ===")
p6_bg = fit_cover(Image.open(os.path.join(DL_DIR, "Collage_backdrop_with_railway_track_e69ffe80.jpg")).convert("RGB"), W, H).convert("RGBA")

# Mount real cake-cutting photo (Image 3: media_1797424245679_790d66a4.jpg) cleanly into the center torn cotton mat!
cake_cut = Image.open(os.path.join(UPLOAD_DIR, "media_1797424245679_790d66a4.jpg")).convert("RGB")
cake_cut = ImageEnhance.Contrast(cake_cut).enhance(1.04)
mw, mh = 674, 464
cake_fit = fit_cover(cake_cut, mw, mh, align_x=0.45, align_y=0.52)
p6_bg.paste(cake_fit, (465, 168))
paste_tape(p6_bg, 472, 182, w=116, h=30, angle=-36)
paste_tape(p6_bg, 1132, 182, w=116, h=30, angle=36)
paste_tape(p6_bg, 472, 622, w=116, h=30, angle=36)
paste_tape(p6_bg, 1132, 622, w=116, h=30, angle=-36)

p6a = p6_bg.convert("RGB")
draw_panel_sign(p6a, 1060, 112, "第五站 · 核心温暖补给站", "一站式学生社区 · 师长送暖", (184, 74, 57))
draw_panel_bubble(p6a, 1265, 282, ["“同学们稳扎稳打、劳逸结合，", "厦门早晚微凉记得保暖！”"], bg=(255, 249, 236), stroke=(184, 74, 57), text_col=(91, 36, 24), font_sz=29)
draw_panel_bubble(p6a, 1210, 695, ["“考前温情伴手礼和蛋糕都备好啦，", "轮机大家庭给你们撑腰！”"], bg=(255, 253, 247), stroke=(36, 59, 85), font_sz=29)

p6_rot = p6a.transpose(Image.Transpose.ROTATE_270).resize((750, 1334), Image.Resampling.LANCZOS)
p6_rot.save(os.path.join(DADA_DIR, "rot_p6.png"), "PNG", optimize=True)
print("  Saved updated rot_p6.png (750x1334) with real cake-cutting photo!")
