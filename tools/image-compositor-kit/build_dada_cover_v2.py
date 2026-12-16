"""Build Cover V2 (1800x766 / 900x383):
- Layered multi-scene torn-paper collage background ("一层一层撕开的感觉") using 5 distinct
  Google Flow scenes from the train journey, each separated by jagged fibrous torn-paper rims,
  peeking kraft backing strips, and physical drop shadows!
- Bold horizontal train locomotive paper-cut sticker bursting in from the left edge!
- MUCH LARGER commanding Dadaism torn-newspaper headline ("翻过这一年的日历 / 轮机陪你奔赴 12.19")
  with organic hand-drawn red calendar circle on 12.19!
- Local output only (NO WeChat upload).
"""
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

BASE_DIR = r"./workspace\jmu-kaoyan-train"
DADA_DIR = os.path.join(BASE_DIR, "images", "dada_final")
DL_DIR = r"./assets_sandbox\browser_sandbox\downloads"
HW_DIR = os.path.join(BASE_DIR, "images", "hw")
F_VINTAGE = r"C:\Windows\Fonts\STZHONGS.TTF"

W, H = 1800, 766


def fv(sz): return ImageFont.truetype(F_VINTAGE, sz)


def tsize(draw, txt, f):
    bb = draw.textbbox((0, 0), txt, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def fit_cover(im: Image.Image, tw: int, th: int, align_y: float = 0.5) -> Image.Image:
    tar = tw / th
    sar = im.width / im.height
    if sar > tar:
        nw = int(round(im.height * tar))
        x0 = (im.width - nw) // 2
        im = im.crop((x0, 0, x0 + nw, im.height))
    else:
        nh = int(round(im.width / tar))
        y0 = int(round((im.height - nh) * align_y))
        im = im.crop((0, y0, im.width, y0 + nh))
    return im.resize((tw, th), Image.Resampling.LANCZOS)


def make_torn_layer(scene_rgb: Image.Image, x_left_top: float, x_left_bot: float, seed: int) -> Image.Image:
    """Create a full-canvas RGBA layer whose left edge is organically hand-torn diagonally
    from (x_left_top, 0) to (x_left_bot, H), complete with:
      1) soft physical drop shadow cast leftward onto the layer below,
      2) peeking warm kraft paper backing lip (10-18px jagged),
      3) white fibrous torn paper rim (5-8px),
      4) crisp scene artwork."""
    rng = np.random.default_rng(seed)
    n_pts = 95
    ys = np.linspace(0, H, n_pts)
    base_xs = np.linspace(x_left_top, x_left_bot, n_pts)
    # Multi-frequency organic paper tear wobble
    wob = (
        14.0 * np.sin(ys * 0.015 + seed)
        + 7.0 * np.cos(ys * 0.043 + seed * 1.7)
        + rng.uniform(-6.5, 6.5, size=n_pts)
    )
    tear_xs = base_xs + wob

    # Kraft under-lip protruding slightly further left (10..20px)
    kraft_wob = rng.uniform(9.0, 20.0, size=n_pts) + 5.0 * np.sin(ys * 0.025 + seed + 2.0)
    kraft_xs = tear_xs - kraft_wob

    # White fibrous torn rim protruding 5..9px left of the ink cut
    rim_xs = tear_xs - rng.uniform(4.5, 9.0, size=n_pts)

    def poly_right(xs_arr):
        return [(float(x), float(y)) for x, y in zip(xs_arr, ys)] + [(W + 20, H), (W + 20, 0)]

    # 1. Drop shadow
    m_kraft = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m_kraft).polygon(poly_right(kraft_xs), fill=255)
    sh = Image.new("RGBA", (W, H), (24, 18, 12, 0))
    sh.putalpha(m_kraft.filter(ImageFilter.GaussianBlur(10.0)).point(lambda a: int(a * 0.44)))

    # 2. Kraft backing lip with warm paper noise
    k_noise = rng.normal(0, 7.0, (H, W, 1))
    k_arr = np.clip(np.full((H, W, 3), (206, 182, 146), dtype=np.float32) + k_noise, 0, 255).astype(np.uint8)
    kraft = Image.fromarray(k_arr, "RGB").convert("RGBA")
    kraft.putalpha(m_kraft.filter(ImageFilter.GaussianBlur(0.5)))

    # 3. White fibrous rim
    m_rim = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m_rim).polygon(poly_right(rim_xs), fill=255)
    rim = Image.new("RGBA", (W, H), (249, 245, 236, 0))
    rim.putalpha(m_rim.filter(ImageFilter.GaussianBlur(0.6)))

    # 4. Scene clipped cleanly inside tear_xs
    m_scene = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m_scene).polygon(poly_right(tear_xs), fill=255)
    sc = scene_rgb.convert("RGBA")
    sc.putalpha(m_scene.filter(ImageFilter.GaussianBlur(0.5)))

    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(sh, (-9, 4))
    out.alpha_composite(kraft, (0, 0))
    out.alpha_composite(rim, (0, 0))
    out.alpha_composite(sc, (0, 0))
    return out


def make_torn_clipping(text, font_sz, bg_rgb, fg_rgb, angle, seed, pad_x=24, pad_y=12):
    """Bold hand-torn vintage newspaper clipping with fibrous paper texture & physical shadow."""
    rng = np.random.default_rng(seed)
    f = fv(font_sz)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw, th = tsize(tmp, text, f)
    w, h = tw + pad_x * 2, th + pad_y * 2 + 8
    pad = 18
    cw, ch = w + pad * 2, h + pad * 2

    pts = []
    for t in np.linspace(0, 1, 26):
        pts.append((pad + t * w, pad + rng.uniform(-3.5, 3.5)))
    for t in np.linspace(0, 1, 14)[1:]:
        pts.append((pad + w + rng.uniform(-3.5, 3.5), pad + t * h))
    for t in np.linspace(1, 0, 26)[1:]:
        pts.append((pad + t * w, pad + h + rng.uniform(-3.5, 3.5)))
    for t in np.linspace(1, 0, 14)[1:-1]:
        pts.append((pad + rng.uniform(-3.5, 3.5), pad + t * h))

    mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    noise = rng.normal(0, 6.5, (ch, cw, 1))
    arr = np.clip(np.full((ch, cw, 3), bg_rgb, dtype=np.float32) + noise, 0, 255).astype(np.uint8)
    paper = Image.fromarray(arr, "RGB").convert("RGBA")
    paper.putalpha(mask.filter(ImageFilter.GaussianBlur(0.45)))

    d = ImageDraw.Draw(paper)
    bb = d.textbbox((0, 0), text, font=f)
    tx = pad + (w - (bb[2] - bb[0])) // 2 - bb[0]
    ty = pad + (h - (bb[3] - bb[1])) // 2 - bb[1]
    d.text((tx, ty), text, fill=fg_rgb + (248,), font=f)

    rot = paper.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    sh = Image.new("RGBA", rot.size, (26, 18, 12, 0))
    sh.putalpha(rot.split()[3].filter(ImageFilter.GaussianBlur(5.5)).point(lambda a: int(a * 0.48)))
    out = Image.new("RGBA", (rot.width + 12, rot.height + 14), (0, 0, 0, 0))
    out.alpha_composite(sh, (6, 8))
    out.alpha_composite(rot, (0, 0))
    return out


def draw_red_calendar_circle(canvas_rgba, cx, cy, rx, ry):
    overlay = Image.new("RGBA", canvas_rgba.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for stroke_idx, (w_px, alpha, off_x, off_y, scale_r) in enumerate([
        (13, 240, 0.0, 0.0, 1.0),
        (7, 185, 2.5, 3.0, 0.96),
    ]):
        pts = []
        steps = 120
        start_a = -0.35 + stroke_idx * 0.25
        end_a = start_a + 2 * math.pi + 0.55
        for i in range(steps + 1):
            t = i / steps
            ang = start_a + t * (end_a - start_a)
            wob = 1.0 + 0.032 * math.sin(ang * 3.0 + stroke_idx) + 0.018 * math.cos(ang * 5.0)
            px = cx + off_x + math.cos(ang) * rx * scale_r * wob
            py = cy + off_y + math.sin(ang) * ry * scale_r * wob
            pts.append((px, py))
        od.line(pts, fill=(182, 36, 30, alpha), width=w_px, joint="curve")
    canvas_rgba.alpha_composite(overlay)


# === 1. Load 5 distinct seasonal scenes & composite layered "一层一层撕开" torn background ===
def load_scene(path, ay=0.45, rot90_ccw=False):
    im = Image.open(path).convert("RGB")
    if rot90_ccw:
        im = im.rotate(90, expand=True)
    im = fit_cover(im, W, H, align_y=ay)
    return ImageEnhance.Color(im).enhance(0.93)

loaded = [
    load_scene(os.path.join(DL_DIR, "Students_studying_on_university___7aa513cc.jpg"), 0.45),     # Layer 1: March Jimei red-brick & bougainvillea
    load_scene(os.path.join(DL_DIR, "Student_reviewing_notebook_by_sea_383ca724.jpg"), 0.42),     # Layer 2: Oct Xiamen seawall sunset
    load_scene(os.path.join(DL_DIR, "Student_reviewing_flashcards_by___9f4c2df8.jpg"), 0.45),     # Layer 3: Nov-Dec Longzhou Pond starry night (text-free raw Flow!)
    load_scene(os.path.join(DL_DIR, "Sunrise_collage_over_railway_track_41b6393b.jpg"), 0.42),    # Layer 4: Dec 19 golden sunrise
    load_scene(os.path.join(DL_DIR, "Student_walking_up_university_st__17eb246a.jpg"), 0.40),     # Layer 5: Jiageng exam morning
]

canvas = loaded[0].convert("RGBA")
# Peel Layer 2..5 diagonally across from left to right ("一层一层撕开")
layer_cuts = [
    (loaded[1], 440, 350, 801),
    (loaded[2], 790, 690, 802),
    (loaded[3], 1150, 1050, 803),
    (loaded[4], 1470, 1380, 804),
]
for sc, x_top, x_bot, sd in layer_cuts:
    canvas.alpha_composite(make_torn_layer(sc, x_top, x_bot, sd))

# === 2. Add bottom torn horizontal railway track strip across the full width ===
track_src = Image.open(os.path.join(DL_DIR, "Collage_backdrop_with_railway_track_e69ffe80.jpg")).convert("RGB")
tw_s, th_s = track_src.size
track_strip = track_src.crop((0, int(th_s * 0.81), tw_s, th_s)).resize((W, 132), Image.Resampling.LANCZOS)
rng_t = np.random.default_rng(810)
xs_t = np.linspace(0, W, 110)
ys_t = 16.0 + 4.0 * np.sin(xs_t * 0.018) + rng_t.uniform(-4.5, 4.5, len(xs_t))
m_tr = Image.new("L", (W, 132), 0)
ImageDraw.Draw(m_tr).polygon([(float(x), float(y)) for x, y in zip(xs_t, ys_t)] + [(W, 132), (0, 132)], fill=255)
tr_rgba = track_strip.convert("RGBA")
tr_rgba.putalpha(m_tr.filter(ImageFilter.GaussianBlur(0.5)))
sh_tr = Image.new("RGBA", (W, 132), (18, 14, 10, 0))
sh_tr.putalpha(m_tr.filter(ImageFilter.GaussianBlur(6.0)).point(lambda a: int(a * 0.45)))
canvas.alpha_composite(sh_tr, (0, H - 132 - 5))
canvas.alpha_composite(tr_rgba, (0, H - 132))

# === 3. Add BOLD Horizontal Train Locomotive Sticker on the LEFT side! ===
# train_nose_fullh_rot90.png is rotated 90 deg CW (pointing DOWN). Rotate +90 deg CCW -> points RIGHT!
train_raw = Image.open(os.path.join(HW_DIR, "train_nose_fullh_rot90.png")).convert("RGBA")
train_horiz = train_raw.rotate(90, expand=True, resample=Image.Resampling.BICUBIC)
# Crop tightly to non-transparent bounding box
bb = train_horiz.getbbox()
if bb:
    train_horiz = train_horiz.crop(bb)
# Scale height to ~620px so it sits boldly on the left side riding the bottom railway track!
target_th = 610
target_tw = int(round(train_horiz.width * (target_th / train_horiz.height)))
train_s = train_horiz.resize((target_tw, target_th), Image.Resampling.LANCZOS)
# Physical drop shadow behind train sticker
t_sh = Image.new("RGBA", train_s.size, (20, 16, 12, 0))
t_sh.putalpha(train_s.split()[3].filter(ImageFilter.GaussianBlur(10.0)).point(lambda a: int(a * 0.50)))
tx, ty = -18, H - target_th - 42
canvas.alpha_composite(t_sh, (tx + 12, ty + 10))
canvas.alpha_composite(train_s, (tx, ty))

# === 4. MUCH BIGGER Commanding Dadaism Torn-Newspaper Headline (Right-Center x~580..1740) ===
# Subtle translucent warm parchment halo behind the headline so it pops effortlessly while
# letting all 5 layered torn scenes show through around it!
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(halo).ellipse((520, 60, 1760, 610), fill=(246, 238, 222, 115))
halo = halo.filter(ImageFilter.GaussianBlur(42))
canvas.alpha_composite(halo)

row1 = [
    ("翻过", 104, (28, 42, 60), (249, 243, 232), -2.4, 901, 26, 14),
    ("这一年", 100, (248, 243, 233), (28, 34, 42), 1.4, 902, 24, 14),
    ("的", 82, (236, 224, 200), (28, 34, 42), -1.8, 903, 20, 14),
    ("日历", 106, (168, 44, 36), (250, 245, 236), 2.1, 904, 28, 14),
]
row2 = [
    ("轮机", 104, (32, 50, 74), (249, 243, 232), 1.8, 905, 26, 14),
    ("陪你", 100, (248, 243, 233), (28, 34, 42), -1.6, 906, 24, 14),
    ("奔赴", 100, (238, 226, 204), (28, 34, 42), 1.3, 907, 24, 14),
    ("12.19", 106, (250, 246, 238), (172, 38, 32), -1.4, 908, 26, 14),
]

center_x = 1112
for row_idx, (items, cy_row, gap) in enumerate([(row1, 224, 14), (row2, 428, 14)]):
    clips = [make_torn_clipping(*it) for it in items]
    total_w = sum(c.width for c in clips) + gap * (len(clips) - 1)
    cx = center_x - total_w // 2
    for idx, c in enumerate(clips):
        px = cx
        py = cy_row - c.height // 2
        canvas.alpha_composite(c, (px, py))
        if row_idx == 1 and idx == 3:
            draw_red_calendar_circle(
                canvas,
                px + c.width // 2 - 2,
                py + c.height // 2 - 2,
                c.width // 2 + 10,
                c.height // 2 + 8,
            )
        cx += c.width + gap

# Crisp torn-paper subtitle strip directly underneath Row 2
sub_clip = make_torn_clipping(
    "集美大学轮机工程学院  ·  2026 考研专列",
    36,
    (246, 240, 228),
    (148, 48, 38),
    -0.8,
    909,
    30,
    10,
)
canvas.alpha_composite(sub_clip, (center_x - sub_clip.width // 2, 558))

# Save full-res 1800x766 PNG + 900x383 JPEG locally (NO WeChat upload!)
out_hi = os.path.join(DADA_DIR, "cover_dada_v2_1800x766.png")
out_wx = os.path.join(DADA_DIR, "cover_dada_v2_900x383.jpg")
final_rgb = canvas.convert("RGB")
final_rgb.save(out_hi, "PNG", optimize=True)
final_rgb.resize((900, 383), Image.Resampling.LANCZOS).save(out_wx, "JPEG", quality=93, optimize=True, progressive=True)
print(f"Saved {out_hi} ({os.path.getsize(out_hi)//1024} KB)")
print(f"Saved {out_wx} ({os.path.getsize(out_wx)//1024} KB)")
