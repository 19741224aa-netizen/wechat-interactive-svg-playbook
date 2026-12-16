"""Upgrade Opening & Closing posters with:
1. Authentic VINTAGE NEWSPAPER-CLIPPING title tiles (torn/scissor-cut aged newsprint edges,
   faint newsprint column grain, realistic soft drop shadows — ZERO flat digital rectangles!).
2. ONE unified, timeless vintage Chinese newspaper print serif font (STZHONGS.TTF 华文中宋)
   across the title AND all torn-paper note cards!
3. Noticeably LARGER, bolder, more legible typography filling each torn cotton paper card!
"""
import os
import re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_DIR = r"./workspace\jmu-kaoyan-train"
DADA_DIR = os.path.join(BASE_DIR, "images", "dada_final")
DL_DIR = r"./assets_sandbox\browser_sandbox\downloads"

# Unified timeless vintage Chinese newspaper serif (华文中宋)
F_VINTAGE = r"C:\Windows\Fonts\STZHONGS.TTF"
F_VINTAGE_LIGHT = r"C:\Windows\Fonts\STFANGSO.TTF"


def fv(sz): return ImageFont.truetype(F_VINTAGE, sz)
def fvl(sz): return ImageFont.truetype(F_VINTAGE_LIGHT, sz)


def tsize(draw, txt, f):
    bb = draw.textbbox((0, 0), txt, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def multiply_blend_layer(base_rgb: Image.Image, ink_rgba: Image.Image) -> Image.Image:
    b = np.asarray(base_rgb, dtype=np.float32) / 255.0
    o = np.asarray(ink_rgba, dtype=np.float32) / 255.0
    a = o[..., 3:4]
    out = b * (1.0 - a) + (b * o[..., :3]) * a
    return Image.fromarray(np.clip(out * 255.0, 0, 255).astype(np.uint8), "RGB")


def draw_tilted_ink_block(base_rgb: Image.Image, lines: list[str], cx: int, cy: int,
                          font_sz: int = 44, angle: float = 0.0, col=(30, 36, 44),
                          line_mult: float = 1.36) -> Image.Image:
    """Render BIG, crisp unified vintage serif ink and multiply-blend into real AI cotton paper."""
    f = fv(font_sz)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lh = int(font_sz * line_mult)
    max_w = max(tsize(tmp, ln, f)[0] for ln in lines)
    bw, bh = max_w + 48, len(lines) * lh + 28
    blk = Image.new("RGBA", (bw, bh), (255, 255, 255, 0))
    bd = ImageDraw.Draw(blk)
    ty = 12
    for ln in lines:
        lw, _ = tsize(bd, ln, f)
        bd.text(((bw - lw) // 2, ty), ln, fill=(*col, 236), font=f)
        ty += lh
    rot = blk.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    full = Image.new("RGBA", base_rgb.size, (255, 255, 255, 0))
    full.paste(rot, (cx - rot.width // 2, cy - rot.height // 2), rot)
    return multiply_blend_layer(base_rgb, full)


def make_newspaper_clipping_tile(txt: str, bg_rgb: tuple, fg_rgb: tuple, font_sz: int, angle: float, seed: int) -> Image.Image:
    """Create a realistic vintage scissor/hand-torn newspaper clipping tile with:
    - Organic irregular torn/scissor-cut edge (ZERO crisp black digital border!)
    - Aged newsprint fiber grain + subtle vintage halftone/rule lines
    - Soft physical ambient paper drop shadow
    - Unified vintage Chinese newspaper serif (STZHONGS.TTF)
    """
    rng = np.random.default_rng(seed)
    f = fv(font_sz)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw, th = tsize(tmp, txt, f)
    pad_x, pad_y = 22, 18
    bw, bh = tw + pad_x * 2, th + pad_y * 2
    margin = 26
    W, H = bw + margin * 2, bh + margin * 2

    # 1. Build organic torn/scissor-cut polygon mask
    pts = []
    rough = 3.2
    sx = max(8, bw // 14)
    sy = max(6, bh // 14)
    x0, y0, x1, y1 = margin, margin, margin + bw, margin + bh
    for i in range(sx + 1):
        pts.append((x0 + bw * (i / sx), y0 + rng.uniform(-rough, rough)))
    for i in range(1, sy + 1):
        pts.append((x1 + rng.uniform(-rough, rough), y0 + bh * (i / sy)))
    for i in range(1, sx + 1):
        pts.append((x1 - bw * (i / sx), y1 + rng.uniform(-rough, rough)))
    for i in range(1, sy):
        pts.append((x0 + rng.uniform(-rough, rough), y1 - bh * (i / sy)))

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    # Soften edge microscopically for natural fibrous paper feel
    mask_soft = mask.filter(ImageFilter.GaussianBlur(0.5))

    # 2. Generate realistic aged newsprint paper texture inside the clipping
    paper_arr = np.full((H, W, 3), bg_rgb, dtype=np.float32)
    # Fine newsprint pulp grain + subtle darker ink-aged vignette near edges
    paper_arr += rng.normal(0, 7.5, (H, W, 1))
    yy, xx = np.mgrid[0:H, 0:W]
    # Faint vintage newspaper horizontal micro-rule texture
    rule = ((yy % 14 == 0).astype(np.float32) * -6.0)[..., None]
    paper_arr = np.clip(paper_arr + rule, 0, 255).astype(np.uint8)
    paper_im = Image.fromarray(paper_arr, "RGB").convert("RGBA")

    # Draw subtle worn letterpress ink text directly onto the textured newsprint
    pd = ImageDraw.Draw(paper_im)
    bb = pd.textbbox((0, 0), txt, font=f)
    tx = x0 + pad_x - bb[0]
    ty = y0 + pad_y - bb[1]
    pd.text((tx, ty), txt, fill=(*fg_rgb, 240), font=f)
    # Apply slight vintage ink grain over text so ink feels printed on newsprint, not floating!
    p_arr = np.asarray(paper_im, dtype=np.float32)
    p_arr[..., :3] = np.clip(p_arr[..., :3] + rng.normal(0, 4.0, (H, W, 1)), 0, 255)
    paper_im = Image.fromarray(p_arr.astype(np.uint8), "RGBA")
    paper_im.putalpha(mask_soft)

    # 3. Soft realistic physical paper drop shadow underneath
    shadow = Image.new("RGBA", (W, H), (36, 28, 18, 0))
    sh_alpha = mask.filter(ImageFilter.GaussianBlur(5.0)).point(lambda a: int(a * 0.34))
    shadow.putalpha(sh_alpha)
    out = Image.new("RGBA", (W + 10, H + 10), (0, 0, 0, 0))
    out.alpha_composite(shadow, (5, 7))
    out.alpha_composite(paper_im, (0, 0))
    return out.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)


def draw_vintage_newspaper_line(base_rgb: Image.Image, specs, center_x: int, center_y: int, gap: int = 2) -> Image.Image:
    """Compose a row of authentic torn vintage newspaper clippings seamlessly onto the poster."""
    tiles = [make_newspaper_clipping_tile(t, bg, fg, sz, ang, 700 + i * 31) for i, (t, bg, fg, sz, ang) in enumerate(specs)]
    total_w = sum(t.width for t in tiles) + gap * (len(tiles) - 1)
    # Shrink slightly if wider than 980px so it never crowds the flower/stamp
    if total_w > 980:
        sc = 980 / total_w
        tiles = [t.resize((int(t.width * sc), int(t.height * sc)), Image.Resampling.LANCZOS) for t in tiles]
        total_w = sum(t.width for t in tiles) + gap * (len(tiles) - 1)
    cur_x = center_x - total_w // 2
    out = base_rgb.convert("RGBA")
    for t in tiles:
        out.alpha_composite(t, (cur_x, center_y - t.height // 2))
        cur_x += t.width + gap
    return out.convert("RGB")


# Vintage aged newspaper clipping palette (authentic muted ink & newsprint paper!)
NP_IVORY = (239, 231, 214)     # Aged off-white newspaper
NP_YELLOW = (227, 211, 178)    # Yellowed vintage tabloid
NP_CHARCOAL = (42, 46, 52)     # Heavy black newspaper headline ink block
NP_RED = (166, 62, 50)         # Faded vermilion newspaper special-edition ink block
NP_NAVY = (44, 62, 82)         # Muted vintage ink blue block
INK_DARK = (32, 34, 38)
INK_CREAM = (242, 235, 220)


# ============================================================
# 1. OPENING POSTER (1125 x 2000)
# ============================================================
op_raw = Image.open(os.path.join(DL_DIR, "Paper-cut_collage_poster_layout_3b58d873.jpg")).convert("RGB")
op = op_raw.resize((1125, 2000), Image.Resampling.LANCZOS)

# Authentic torn vintage newspaper-clipping headline (unified STZHONGS.TTF serif, centered cleanly!)
op = draw_vintage_newspaper_line(op, [
    ("翻过", NP_CHARCOAL, INK_CREAM, 62, -3.5),
    ("这一年", NP_IVORY, INK_DARK, 60, 2.0),
    ("的", NP_YELLOW, INK_DARK, 48, -4.5),
    ("日历", NP_RED, INK_CREAM, 66, 2.8),
], center_x=564, center_y=252, gap=-14)

op = draw_vintage_newspaper_line(op, [
    ("轮机", NP_NAVY, INK_CREAM, 62, 2.5),
    ("陪你", NP_IVORY, INK_DARK, 60, -2.5),
    ("奔赴", NP_YELLOW, INK_DARK, 60, 2.8),
    ("12.19", NP_IVORY, (162, 46, 38), 64, -2.2),
], center_x=564, center_y=396, gap=-14)

# Hand-drawn organic red calendar pen circle centered millimeter-perfect around "12.19"
circ_layer = Image.new("RGBA", op.size, (255, 255, 255, 0))
cd_c = ImageDraw.Draw(circ_layer)
cx_c, cy_c, rx_c, ry_c = 898, 395, 130, 66
# Slightly imperfect organic double-pass hand-drawn red marker loop (like circling a date on a calendar!)
pts1, pts2 = [], []
for i in range(72):
    t = -0.35 + (i / 71.0) * (2.0 * np.pi + 0.55)
    wob1 = 3.2 * np.sin(t * 3.0) + 2.0 * np.cos(t * 5.0)
    wob2 = 2.6 * np.cos(t * 4.0 + 0.7)
    x1 = cx_c + (rx_c + wob1) * np.cos(t)
    y1 = cy_c + (ry_c + wob2) * np.sin(t) - 6.0 * (i / 71.0) * (1.0 if i > 60 else 0.0)
    pts1.append((x1, y1))
    if i < 58:
        t2 = 0.1 + (i / 57.0) * (1.85 * np.pi)
        pts2.append((cx_c + (rx_c - 6 + wob2) * np.cos(t2), cy_c + (ry_c - 5 + wob1) * np.sin(t2)))
cd_c.line(pts1, fill=(196, 46, 38, 228), width=9, joint="curve")
cd_c.line(pts2, fill=(196, 46, 38, 165), width=5, joint="curve")
op = multiply_blend_layer(op, circ_layer)

# BIGGER, BOLDER unified vintage serif text on all 3 torn cotton paper note cards!
# Card 1 (Upper-Left)
op = draw_tilted_ink_block(op, [
    "十二月的厦门，",
    "风里带了点微凉，",
    "日历也被撕到",
    "最薄的那几页。",
], cx=322, cy=832, font_sz=44, angle=5.5, col=(32, 38, 46), line_mult=1.30)

# Card 2 (Middle-Right)
op = draw_tilted_ink_block(op, [
    "从三月红砖楼起程，",
    "到盛夏延奎的午后，",
    "你早已走过一段",
    "了不起的旅程。",
], cx=808, cy=1158, font_sz=43, angle=-5.5, col=(44, 34, 28), line_mult=1.30)

# Card 3 (Lower-Left)
op = draw_tilted_ink_block(op, [
    "现在，请登上",
    "轮机人的考研专列，",
    "把这一年的四季，",
    "重新看一遍。",
], cx=324, cy=1492, font_sz=43, angle=5.0, col=(32, 38, 46), line_mult=1.30)

# Bottom dark marine-navy torn banner (unified vintage serif!)
op_rgba = op.convert("RGBA")
bd = ImageDraw.Draw(op_rgba)
f1, f2 = fv(42), fv(29)
t1 = "请先逆时针旋转手机 90° 横屏观看"
t2 = "顶部朝左 · 在下方轨道从上往下滑动，开动考研专列"
w1, _ = tsize(bd, t1, f1)
w2, _ = tsize(bd, t2, f2)
bd.text((562 - w1 // 2, 1770), t1, fill=(246, 239, 224, 238), font=f1)
bd.text((562 - w2 // 2, 1844), t2, fill=(240, 216, 162, 232), font=f2)
op_rgba.convert("RGB").save(os.path.join(DADA_DIR, "dada_opening.png"), "PNG", optimize=True)
print("  Updated dada_opening.png with vintage torn newspaper clippings & larger unified serif!")


# ============================================================
# 2. CLOSING POSTER (1125 x 2000)
# ============================================================
cl_raw = Image.open(os.path.join(DL_DIR, "Collage_poster_with_torn_paper_fccd9051.jpg")).convert("RGB")
cl = cl_raw.resize((1125, 2000), Image.Resampling.LANCZOS)

# BIGGER, BOLDER unified vintage serif text on all 3 closing torn cotton paper cards!
cl = draw_tilted_ink_block(cl, [
    "这一年，你独自走过",
    "很多条安静的路：",
    "清晨七点的自习室、",
    "日复一日地泡在图书馆中。",
], cx=386, cy=345, font_sz=39, angle=4.5, col=(32, 38, 46), line_mult=1.32)

cl = draw_tilted_ink_block(cl, [
    "写满的草稿纸、",
    "攒成一把的空笔芯，",
    "还有那份温情伴手礼，",
    "早已攒成你的底气。",
], cx=752, cy=758, font_sz=43, angle=-4.0, col=(50, 32, 26), line_mult=1.30)

cl = draw_tilted_ink_block(cl, [
    "专列已抵 12.19 晨光。",
    "带着轮机大家的祝福，",
    "从容步入考场，",
    "稳稳写下你的答案！",
], cx=390, cy=1178, font_sz=43, angle=4.5, col=(32, 38, 46), line_mult=1.30)

# Bottom Celebratory Torn-Paper Frame (BIGGER, BOLDER unified vintage serif!)
cl = draw_tilted_ink_block(cl, [
    "星光不负赶路人",
    "一战成硕 顺利上岸",
], cx=576, cy=1682, font_sz=44, angle=2.5, col=(162, 54, 42), line_mult=1.32)

cl = draw_tilted_ink_block(cl, ["集美大学轮机工程学院"], cx=576, cy=1786, font_sz=32, angle=2.5, col=(36, 54, 74))

cl.save(os.path.join(DADA_DIR, "dada_closing.png"), "PNG", optimize=True)
print("  Updated dada_closing.png with larger unified vintage serif!")
