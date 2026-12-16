"""Complete 100% AI-Unified Tactile Dadaism Finale:
1. Composites real event photo + real naval-uniform teachers cutout + unified STZHONGS.TTF
   text onto Google Flow's curving-railway 9:16 mid-showcase poster.
2. Multiply-blends unified STZHONGS.TTF ticket typography + organic cinnabar watercolor seal
   onto Google Flow's real physical vintage cotton-paper train ticket (9a & 9b).
3. Crafts torn-kraft-paper + railway-track deckled bridge overlays (seam_top_bridge.png &
   seam_bottom_bridge.png) to physically eliminate hard straight cutlines above & below the
   600px rotated train scroll stage!
4. Recompiles wechat-mp-preview.html (100% WeChat whitelisted).
"""
import os
import subprocess
import sys
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

BASE_DIR = r"./workspace\jmu-kaoyan-train"
DADA_DIR = os.path.join(BASE_DIR, "images", "dada_final")
DL_DIR = r"./assets_sandbox\browser_sandbox\downloads"
UPLOAD_DIR = r"./assets_sandbox\.user_uploaded"
EVENT_PHOTO = r"./workspace\jmu-kaoyan-interactive\source_assets\image1.jpeg"
SKILL_SCRIPTS = r"./skills\wechat-comic-svg-pipeline\scripts"
PY = sys.executable

F_VINTAGE = r"C:\Windows\Fonts\STZHONGS.TTF"


def fv(sz): return ImageFont.truetype(F_VINTAGE, sz)


def tsize(draw, txt, f):
    bb = draw.textbbox((0, 0), txt, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def multiply_blend(base_rgb: Image.Image, ink_rgba: Image.Image) -> Image.Image:
    b = np.asarray(base_rgb, dtype=np.float32) / 255.0
    o = np.asarray(ink_rgba, dtype=np.float32) / 255.0
    a = o[..., 3:4]
    out = b * (1.0 - a) + (b * o[..., :3]) * a
    return Image.fromarray(np.clip(out * 255.0, 0, 255).astype(np.uint8), "RGB")


def extract_dada_cutout(src_path, border_px=7, grey_thresh=214):
    im = Image.open(src_path).convert("RGB")
    arr = np.asarray(im, dtype=np.float32)
    h, w = arr.shape[:2]
    vis = np.zeros((h, w), dtype=bool)
    bg = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1): vis[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if not vis[y, x]: vis[y, x] = True; q.append((y, x))
    while q:
        cy, cx = q.popleft()
        r, g, b = arr[cy, cx]
        if r > grey_thresh and g > grey_thresh and b > grey_thresh and max(abs(r - g), abs(g - b), abs(r - b)) < 18:
            bg[cy, cx] = True
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                ny, nx = cy + dy, cx + dx
                if 0 <= ny < h and 0 <= nx < w and not vis[ny, nx]:
                    vis[ny, nx] = True; q.append((ny, nx))
    fg = (~bg).astype(np.uint8) * 255
    fg_c = Image.fromarray(fg, "L").filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    dil = fg_c.filter(ImageFilter.MaxFilter(border_px * 2 + 1))
    paper = Image.new("RGBA", (w, h), (250, 246, 238, 255))
    paper.putalpha(dil.filter(ImageFilter.GaussianBlur(0.7)))
    subj = im.convert("RGBA")
    subj.putalpha(fg_c.filter(ImageFilter.GaussianBlur(0.5)))
    out = Image.alpha_composite(paper, subj)
    return out.crop(out.getbbox())


print("=== 1. Building AI-Unified Ultra-Dense Dadaism Mid Showcase (1125x2000) ===")
mid = Image.open(os.path.join(DL_DIR, "Miniature_railway_track_collage___34660115.jpg")).convert("RGB").resize((1125, 2000), Image.Resampling.LANCZOS)
mid_rgba = mid.convert("RGBA")


def make_polaroid_card(img_path: str, photo_w: int, photo_h: int, angle: float) -> Image.Image:
    """Frame a candid documentary photo as a tactile Polaroid print with warm cotton paper
    border, subtle deckled rim, physical drop shadow, and translucent beige masking tape."""
    im = Image.open(img_path).convert("RGB")
    # Center-crop to target aspect ratio
    target_ar = photo_w / photo_h
    src_ar = im.width / im.height
    if src_ar > target_ar:
        nw = int(round(im.height * target_ar))
        x0 = (im.width - nw) // 2
        im = im.crop((x0, 0, x0 + nw, im.height))
    else:
        nh = int(round(im.width / target_ar))
        y0 = (im.height - nh) // 2
        im = im.crop((0, y0, im.width, y0 + nh))
    im = im.resize((photo_w, photo_h), Image.Resampling.LANCZOS)

    pad_side, pad_top, pad_bot = 16, 16, 40
    cw, ch = photo_w + pad_side * 2, photo_h + pad_top + pad_bot
    card = Image.new("RGBA", (cw, ch), (249, 245, 236, 255))
    # Subtle warm paper border line
    cd = ImageDraw.Draw(card)
    cd.rectangle((0, 0, cw - 1, ch - 1), outline=(218, 208, 190, 255), width=2)
    card.paste(im, (pad_side, pad_top))
    cd.rectangle((pad_side, pad_top, pad_side + photo_w - 1, pad_top + photo_h - 1), outline=(196, 184, 166, 180), width=1)

    # Rotate with padding for drop shadow + top masking tape
    pad = 44
    canvas = Image.new("RGBA", (cw + pad * 2, ch + pad * 2), (0, 0, 0, 0))
    canvas.paste(card, (pad, pad), card)
    rot_card = canvas.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)

    # Soft physical drop shadow
    alpha = rot_card.split()[3]
    sh = Image.new("RGBA", rot_card.size, (32, 24, 16, 0))
    sh.putalpha(alpha.filter(ImageFilter.GaussianBlur(7.0)).point(lambda a: int(a * 0.38)))
    out = Image.new("RGBA", (rot_card.width + 14, rot_card.height + 16), (0, 0, 0, 0))
    out.alpha_composite(sh, (7, 10))
    out.alpha_composite(rot_card, (0, 0))

    # Translucent beige masking tape pinning the top edge
    tp = Image.new("RGBA", (128, 36), (0, 0, 0, 0))
    ImageDraw.Draw(tp).rectangle((6, 6, 122, 30), fill=(232, 212, 162, 195))
    tpr = tp.rotate(-angle * 1.4, expand=True, resample=Image.Resampling.BICUBIC)
    out.alpha_composite(tpr, (out.width // 2 - tpr.width // 2, 14))
    return out


# Replace top dark navy banner (y~155..405) with 2 REAL ORIGINAL PHOTOS framed as Polaroids!
pol_left = make_polaroid_card(
    EVENT_PHOTO,
    photo_w=468, photo_h=292, angle=3.2
)
pol_right = make_polaroid_card(
    os.path.join(UPLOAD_DIR, "media_1797424245679_790d66a4.jpg"),
    photo_w=468, photo_h=292, angle=-3.4
)
mid_rgba.alpha_composite(pol_left, (305 - pol_left.width // 2, 272 - pol_left.height // 2))
mid_rgba.alpha_composite(pol_right, (820 - pol_right.width // 2, 280 - pol_right.height // 2))

# Upper-Middle torn cotton paper mat: gently enlarge the card (x=82..1042, y=528..1132) & make text MUCH LARGER!
rng_m = np.random.default_rng(777)
mw, mh = 960, 604
mx0, my0 = 562 - mw // 2, 830 - mh // 2
# Build organic deckled cotton paper sheet slightly larger than the original mat
pad_m = 24
cmw, cmh = mw + pad_m * 2, mh + pad_m * 2
m_pts = []
for t in np.linspace(0, 1, 60):
    m_pts.append((pad_m + t * mw, pad_m + rng_m.uniform(-5.5, 5.5)))
for t in np.linspace(0, 1, 40)[1:]:
    m_pts.append((pad_m + mw + rng_m.uniform(-5.5, 5.5), pad_m + t * mh))
for t in np.linspace(1, 0, 60)[1:]:
    m_pts.append((pad_m + t * mw, pad_m + mh + rng_m.uniform(-5.5, 5.5)))
for t in np.linspace(1, 0, 40)[1:-1]:
    m_pts.append((pad_m + rng_m.uniform(-5.5, 5.5), pad_m + t * mh))
m_mask = Image.new("L", (cmw, cmh), 0)
ImageDraw.Draw(m_mask).polygon(m_pts, fill=255)
# Sample natural cotton-paper grain directly from the AI mat center and scale smoothly
grain_patch = mid.crop((240, 630, 880, 1030)).resize((cmw, cmh), Image.Resampling.BICUBIC).convert("RGBA")
grain_patch.putalpha(m_mask.filter(ImageFilter.GaussianBlur(0.5)))
m_sh = Image.new("RGBA", (cmw, cmh), (34, 24, 16, 0))
m_sh.putalpha(m_mask.filter(ImageFilter.GaussianBlur(8.0)).point(lambda a: int(a * 0.36)))
mid_rgba.alpha_composite(m_sh, (mx0 - pad_m + 6, my0 - pad_m + 9))
mid_rgba.alpha_composite(grain_patch, (mx0 - pad_m, my0 - pad_m))
# Corner translucent beige masking tape strips pinning the larger torn card
for tcx, tcy, tang in [(mx0 + 28, my0 + 28, 38), (mx0 + mw - 28, my0 + 28, -38), (mx0 + 28, my0 + mh - 28, -38), (mx0 + mw - 28, my0 + mh - 28, 38)]:
    tp = Image.new("RGBA", (165, 48), (0, 0, 0, 0))
    ImageDraw.Draw(tp).rectangle((6, 6, 159, 42), fill=(230, 210, 160, 192))
    tpr = tp.rotate(tang, expand=True, resample=Image.Resampling.BICUBIC)
    mid_rgba.alpha_composite(tpr, (tcx - tpr.width // 2, tcy - tpr.height // 2))

# MUCH LARGER, ultra-readable editorial typography multiply-blended onto the enlarged cotton card!
news_layer = Image.new("RGBA", mid_rgba.size, (255, 255, 255, 0))
nd = ImageDraw.Draw(news_layer)
f_nh = fv(48)
f_nb = fv(37)
nh_txt = "「一站式」社区里的冬日相聚"
nhw, _ = tsize(nd, nh_txt, f_nh)
nd.text((562 - nhw // 2, 608), nh_txt, fill=(158, 52, 42, 245), font=f_nh)
nd.line([(168, 682), (956, 682)], fill=(158, 52, 42, 175), width=3)
news_paras = [
    ["考前最紧绷的日子里，学院领导和辅导员们", "带着考前温情伴手礼，守在「一站式」社区等你。"],
    ["聊几句复习近况，叮嘱一声天冷加衣。", "奔赴 12.19 的路上，轮机永远为你撑腰。"],
]
ny = 732
for p_idx, plines in enumerate(news_paras):
    for ln in plines:
        lw, _ = tsize(nd, ln, f_nb)
        nd.text((562 - lw // 2, ny), ln, fill=(32, 38, 46, 244), font=f_nb)
        ny += 64
    if p_idx < len(news_paras) - 1:
        ny += 36
mid_rgb_tmp = multiply_blend(mid_rgba.convert("RGB"), news_layer)
mid_rgba = mid_rgb_tmp.convert("RGBA")

# Lower-Middle warm kraft/cream display stage (x=156..968, y=1306..1776): mount REAL Jimei University '一研为定 / 一战成硕' Cakes photo!
cake_card = make_polaroid_card(
    os.path.join(UPLOAD_DIR, "media_1797424225742_8e54d24c.jpg"),
    photo_w=730, photo_h=345, angle=-1.2
)
mid_rgba.alpha_composite(cake_card, (562 - cake_card.width // 2, 1515 - cake_card.height // 2))

# Small vintage caption multiply-blended cleanly at bottom of teachers stage
mid_rgb = mid_rgba.convert("RGB")
cap_layer = Image.new("RGBA", mid_rgb.size, (255, 255, 255, 0))
cd = ImageDraw.Draw(cap_layer)
f_cap = fv(31)
ctxt = "集美大学轮机工程大家庭为你加油"
cw, _ = tsize(cd, ctxt, f_cap)
cd.text((562 - cw // 2, 1728), ctxt, fill=(42, 56, 72, 238), font=f_cap)
mid_rgb = multiply_blend(mid_rgb, cap_layer)
mid_rgb.save(os.path.join(DADA_DIR, "dada_mid_showcase.png"), "PNG", optimize=True)
print("  Saved dada_mid_showcase.png (1125x2000 -> svg_h=1333)")


print("\n=== 2. Building AI-Unified Real Physical Vintage Ticket (9A & Stamped 9B) ===")
tk_raw = Image.open(os.path.join(DL_DIR, "Blank_train_ticket_on_collage_2063ebad.jpg")).convert("RGB").resize((1125, 633), Image.Resampling.LANCZOS)

def render_ticket_text(base_im: Image.Image, with_hint: bool = True) -> Image.Image:
    # Subtle tilt matching physical ticket (~1.5 deg CCW)
    # Top marine band sits at y=132..178, x=196..920
    # Left main body sits at x=210..695, y=185..495
    # Right circular stamp target sits at cx=808, cy=312, r~60
    ink_dark = Image.new("RGBA", base_im.size, (255, 255, 255, 0))
    idraw = ImageDraw.Draw(ink_dark)
    # Main route & details (multiply-blended into real cotton ticket paper!)
    idraw.text((228, 212), "集美轮机", fill=(36, 54, 76, 235), font=fv(44))
    idraw.line([(416, 238), (484, 238)], fill=(162, 56, 44, 230), width=4)
    idraw.polygon([(482, 229), (502, 238), (482, 247)], fill=(162, 56, 44, 230))
    idraw.text((512, 212), "理想彼岸", fill=(162, 56, 44, 235), font=fv(44))

    idraw.text((228, 286), "发车日期：2026年12月19日  08:30", fill=(42, 48, 56, 230), font=fv(26))
    idraw.text((228, 332), "途经：延奎图书馆 · 龙舟池 · 一站式社区", fill=(78, 84, 92, 225), font=fv(22))
    idraw.text((228, 372), "专属坐席：2026 届一战成硕 01 车 01 号", fill=(78, 84, 92, 225), font=fv(22))
    idraw.text((228, 428), "凭此纪念车票入场 · 轻触右侧盖章", fill=(162, 56, 44, 232), font=fv(24))
    if with_hint:
        hw, _ = tsize(idraw, "轻触检票", fv(24))
        idraw.text((808 - hw // 2, 298), "轻触检票", fill=(154, 138, 114, 215), font=fv(24))

    # Slight 1.3 deg CCW rotation to match the physical ticket's subtle angle!
    ink_rot = ink_dark.rotate(1.3, center=(562, 316), resample=Image.Resampling.BICUBIC)
    out = multiply_blend(base_im, ink_rot)

    # Cream header text on the top marine-blue band
    hdr_layer = Image.new("RGBA", out.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(hdr_layer)
    hd.text((228, 145), "2026 集美大学轮机工程学院  ·  考研纪念专列", fill=(246, 238, 222, 232), font=fv(24))
    hdr_rot = hdr_layer.rotate(1.3, center=(562, 316), resample=Image.Resampling.BICUBIC)
    return Image.alpha_composite(out.convert("RGBA"), hdr_rot).convert("RGB")

tk9a = os.path.join(DADA_DIR, "ticket_flow_9a.png")
tk9b_base = os.path.join(DADA_DIR, "_ticket_flow_9b_base.png")
tk9b = os.path.join(DADA_DIR, "ticket_flow_9b.png")
render_ticket_text(tk_raw, with_hint=True).save(tk9a, "PNG", optimize=True)
render_ticket_text(tk_raw, with_hint=False).save(tk9b_base, "PNG", optimize=True)
subprocess.run([
    PY, os.path.join(SKILL_SCRIPTS, "make_watercolor_seal.py"),
    "--base", tk9b_base, "--out", tk9b,
    "--title", "一战成硕", "--sub", "· 已检票上岸 ·", "--org", "集美轮机 · 2026",
    "--cx", "808", "--cy", "312", "--w", "178", "--h", "178"
], check=True)
os.remove(tk9b_base)

# Cross-blend vertical seams: dada_mid_showcase <-> ticket_flow_9a/9b <-> dada_closing (ZERO hard lines!)
def vblend_pair(top_path: str, bot_paths: list[str], bh: int = 56):
    t_arr = np.asarray(Image.open(top_path).convert("RGB"), dtype=np.float32)
    b0_arr = np.asarray(Image.open(bot_paths[0]).convert("RGB"), dtype=np.float32)
    w_t = np.linspace(0.0, 1.0, bh, dtype=np.float32)[:, None, None]
    seam0 = t_arr[-bh:, :, :] * (1.0 - w_t) + b0_arr[:bh, :, :] * w_t
    t_arr[-bh // 2:, :, :] = seam0[:bh // 2, :, :]
    Image.fromarray(np.clip(t_arr, 0, 255).astype(np.uint8)).save(top_path, "PNG", optimize=True)
    for bp in bot_paths:
        ba = np.asarray(Image.open(bp).convert("RGB"), dtype=np.float32)
        seam = t_arr[-bh:, :, :] * (1.0 - w_t) + ba[:bh, :, :] * w_t
        ba[:bh // 2, :, :] = seam[bh // 2:, :, :]
        Image.fromarray(np.clip(ba, 0, 255).astype(np.uint8)).save(bp, "PNG", optimize=True)

vblend_pair(os.path.join(DADA_DIR, "dada_mid_showcase.png"), [tk9a, tk9b], bh=64)
vblend_pair(tk9a, [os.path.join(DADA_DIR, "dada_closing.png")], bh=56)
# Match tk9b's bottom 28px seamlessly to tk9a's blended bottom
a_arr = np.asarray(Image.open(tk9a).convert("RGB"), dtype=np.float32)
b_arr = np.asarray(Image.open(tk9b).convert("RGB"), dtype=np.float32)
b_arr[-28:, :, :] = a_arr[-28:, :, :]
Image.fromarray(b_arr.astype(np.uint8)).save(tk9b, "PNG", optimize=True)
print("  Cross-blended mid_showcase <-> ticket_flow <-> closing seamlessly!")
print("  Saved ticket_flow_9a.png & ticket_flow_9b.png (1125x633 -> svg_h=422)")


print("\n=== 3. Crafting Torn-Paper Deckled Seam Bridges (Top & Bottom of Train Track!) ===")
def make_torn_seam_bridge(out_path: str, top_solid: bool, seed: int):
    """Create a 750x48 transparent PNG whose solid half matches the exact torn kraft paper
    tone of the adjacent poster and whose opposite edge tears organically over the 600px train track,
    completely eliminating hard rectangular cutlines!"""
    rng = np.random.default_rng(seed)
    W, H = 750, 48
    # Match paper tone: opening bottom is warm kraft/newsprint (~226,214,194), mid-showcase top is cream (~236,232,220)
    col = (218, 202, 176) if top_solid else (238, 234, 222)
    arr = np.full((H, W, 3), col, dtype=np.float32) + rng.normal(0, 5.5, (H, W, 1))
    paper = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    # Organic deckled tear curve across y ~ 24 +/- 8px
    xs = np.linspace(0, W, 95)
    ys = 24.0 + 4.5 * np.sin(xs * 0.025) + rng.uniform(-5.5, 5.5, size=len(xs))
    if top_solid:
        poly = [(0, 0), (W, 0)] + [(float(x), float(y)) for x, y in zip(xs[::-1], ys[::-1])]
    else:
        poly = [(float(x), float(y)) for x, y in zip(xs, ys)] + [(W, H), (0, H)]

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    # White fibrous torn-paper rim + soft physical shadow on the open side!
    rim = Image.new("RGBA", (W, H), (250, 246, 238, 0))
    rim_m = mask.filter(ImageFilter.MaxFilter(5))
    rim.putalpha(rim_m)
    sh = Image.new("RGBA", (W, H), (36, 28, 18, 0))
    sh.putalpha(mask.filter(ImageFilter.GaussianBlur(4.0)).point(lambda a: int(a * 0.35)))

    paper.putalpha(mask.filter(ImageFilter.GaussianBlur(0.5)))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(sh, (0, 4 if top_solid else -4))
    out.alpha_composite(rim, (0, 0))
    out.alpha_composite(paper, (0, 0))

    # Draw subtle miniature railway track stub right in the center (x=362..388) connecting seamlessly!
    od = ImageDraw.Draw(out)
    y_start, y_end = (0, 26) if top_solid else (22, H)
    od.line([(364, y_start), (364, y_end)], fill=(54, 52, 48, 220), width=3)
    od.line([(386, y_start), (386, y_end)], fill=(54, 52, 48, 220), width=3)
    for ry in range(y_start + 3, y_end, 7):
        od.line([(358, ry), (392, ry)], fill=(54, 52, 48, 210), width=2)

    out.save(out_path, "PNG", optimize=True)
    print(f"  Saved {os.path.basename(out_path)} ({os.path.getsize(out_path)//1024} KB)")

def make_collage_tape_joint(out_path: str, seed: int, with_track: bool = True):
    """Physical Dadaism torn kraft-paper strip + translucent beige masking tape pieces
    covering any horizontal seam between two full-bleed collage posters so the joint
    itself looks like real hand-taped scrapbook paper (ZERO hard straight cutline!)."""
    rng = np.random.default_rng(seed)
    W, H = 750, 64
    # Torn kraft paper ribbon running across middle y=18..46 with jagged organic top & bottom edges
    xs = np.linspace(0, W, 96)
    y_top = 20.0 + 3.5 * np.sin(xs * 0.022 + seed) + rng.uniform(-4.5, 4.5, len(xs))
    y_bot = 44.0 + 3.5 * np.cos(xs * 0.019 + seed) + rng.uniform(-4.5, 4.5, len(xs))
    poly = [(float(x), float(y)) for x, y in zip(xs, y_top)] + [(float(x), float(y)) for x, y in zip(xs[::-1], y_bot[::-1])]

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)

    # Textured warm kraft-newsprint paper
    arr = np.full((H, W, 3), (216, 198, 170), dtype=np.float32) + rng.normal(0, 7.0, (H, W, 1))
    paper = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    paper.putalpha(mask.filter(ImageFilter.GaussianBlur(0.5)))

    rim = Image.new("RGBA", (W, H), (249, 245, 236, 0))
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(5)))
    sh = Image.new("RGBA", (W, H), (36, 28, 18, 0))
    sh.putalpha(mask.filter(ImageFilter.GaussianBlur(4.0)).point(lambda a: int(a * 0.36)))

    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(sh, (0, 4))
    out.alpha_composite(rim, (0, 0))
    out.alpha_composite(paper, (0, 0))

    # Optional center miniature railway track crossing right over the kraft strip!
    if with_track:
        od = ImageDraw.Draw(out)
        od.line([(364, 4), (364, H - 4)], fill=(58, 52, 46, 230), width=3)
        od.line([(386, 4), (386, H - 4)], fill=(58, 52, 46, 230), width=3)
        for ry in range(7, H - 5, 7):
            od.line([(357, ry), (393, ry)], fill=(58, 52, 46, 220), width=2)

    # Add 3 translucent beige masking tape strips pinning the seam naturally
    for cx, cy, ang in [(112, 32, -16), (485, 30, 11), (668, 33, -12)]:
        tp = Image.new("RGBA", (110, 36), (0, 0, 0, 0))
        ImageDraw.Draw(tp).rectangle((8, 8, 102, 28), fill=(230, 208, 156, 188))
        tpr = tp.rotate(ang, expand=True, resample=Image.Resampling.BICUBIC)
        out.alpha_composite(tpr, (cx - tpr.width // 2, cy - tpr.height // 2))

    out.save(out_path, "PNG", optimize=True)
    print(f"  Saved {os.path.basename(out_path)} ({os.path.getsize(out_path)//1024} KB)")

make_torn_seam_bridge(os.path.join(DADA_DIR, "seam_top_bridge.png"), top_solid=True, seed=501)
make_torn_seam_bridge(os.path.join(DADA_DIR, "seam_bottom_bridge.png"), top_solid=False, seed=502)
make_collage_tape_joint(os.path.join(DADA_DIR, "seam_mid_ticket.png"), seed=601, with_track=True)
make_collage_tape_joint(os.path.join(DADA_DIR, "seam_ticket_closing.png"), seed=602, with_track=True)


print("\n=== 4. Recompiling 100% Seamless AI-Unified WeChat HTML ===")
def svg_blk(rel_img, h):
    return (
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:#EDE6D8;">'
        f'<svg width="100%" viewBox="0 0 750 {h}" style="display:block;background-image:url({rel_img});background-size:100% 100%;background-repeat:no-repeat;"></svg>'
        f'</section>'
    )

track_panels = "".join(
    f'<svg width="100%" viewBox="0 0 750 1334" style="display:block;margin:0;padding:0;background-image:url(images/dada_final/rot_p{i}.png);background-size:100% 100%;background-repeat:no-repeat;"></svg>'
    for i in range(1, 10)
)

body = (
    '<section style="max-width:677px;margin:0 auto;padding:0;background-color:#EDE6D8;overflow:hidden;">'
    # 1. AI Opening Poster (vintage torn newspaper title + big unified 华文中宋 + curving railway track)
    + svg_blk("images/dada_final/dada_opening.png", 1333)
    # 2. SEAMLESS TOP TORN-PAPER BRIDGE overlapping top 26px of train track!
    + '<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:#EDE6D8;overflow:hidden;">'
    + '<section style="width:100%;height:720px;overflow-y:scroll;overflow-x:hidden;-webkit-overflow-scrolling:touch;scrollbar-width:none;margin:0;padding:0;line-height:0;font-size:0;transform:scale(1);background-color:#EDE6D8;">'
    + track_panels
    + '</section>'
    # Fixed full-height locomotive nose (stationary while 9 panels scroll!)
    + '<section style="width:100%;height:720px;margin-top:-720px;overflow:hidden;pointer-events:none;transform:scale(1);">'
    + '<svg width="100%" height="720" viewBox="0 0 750 1240" preserveAspectRatio="none" style="display:block;pointer-events:none;background-image:url(images/hw/train_nose_fullh_rot90.png);background-size:100% 100%;background-repeat:no-repeat;"></svg>'
    + '</section>'
    # Top torn-paper deckled bridge hugging the very top edge of the 720px train track (hides hard seam!)
    + '<section style="width:100%;height:0;margin-top:-720px;overflow:visible;pointer-events:none;transform:scale(1);">'
    + '<svg width="100%" viewBox="0 0 750 48" style="display:block;pointer-events:none;background-image:url(images/dada_final/seam_top_bridge.png);background-size:100% 100%;background-repeat:no-repeat;"></svg>'
    + '</section>'
    # Restore flow height to 720px + Bottom torn-paper deckled bridge hugging the very bottom edge!
    + '<section style="width:100%;height:720px;pointer-events:none;margin:0;padding:0;"></section>'
    + '<section style="width:100%;height:0;margin-top:-26px;overflow:visible;pointer-events:none;transform:scale(1);">'
    + '<svg width="100%" viewBox="0 0 750 48" style="display:block;pointer-events:none;background-image:url(images/dada_final/seam_bottom_bridge.png);background-size:100% 100%;background-repeat:no-repeat;"></svg>'
    + '</section>'
    + '</section>'
    # 3. AI Curving-Railway Mid Showcase (Dark Torn Return Banner + Real Event Photo + Real Naval Teachers!)
    + svg_blk("images/dada_final/dada_mid_showcase.png", 1333)
    # Torn-kraft & masking-tape physical joint sitting FLUSH over the exact seam (ZERO gap!)
    + '<section style="width:100%;height:0;margin-top:-18px;overflow:visible;pointer-events:none;transform:scale(1);">'
    + '<svg width="100%" viewBox="0 0 750 64" style="display:block;pointer-events:none;background-image:url(images/dada_final/seam_mid_ticket.png);background-size:100% 100%;background-repeat:no-repeat;"></svg>'
    + '</section>'
    # 4. AI Real Physical Vintage Train Ticket (Tap to Stamp! Curving Railway Track top & bottom!)
    + '<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:#EDE6D8;overflow:hidden;">'
    + '<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
    + '<svg width="100%" viewBox="0 0 750 422" style="display:block;background-image:url(images/dada_final/ticket_flow_9b.png);background-size:100% 100%;background-repeat:no-repeat;"></svg></section>'
    + '<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
    + '<svg width="100%" viewBox="0 0 750 422" style="display:block;cursor:pointer;background-image:url(images/dada_final/ticket_flow_9a.png);background-size:100% 100%;background-repeat:no-repeat;">'
    + '<animate attributeName="opacity" from="1" to="0" dur="0.28s" begin="click" fill="freeze"/>'
    + '<set attributeName="width" to="0" begin="click+0.30s" fill="freeze"/>'
    + '<set attributeName="visibility" to="hidden" begin="click+0.30s" fill="freeze"/>'
    + '<rect x="0" y="0" width="750" height="422" fill="#000000" fill-opacity="0.001"/></svg></section>'
    + '<section style="margin:0;padding:0;line-height:0;font-size:0;pointer-events:none;"><svg width="100%" viewBox="0 0 750 422" style="display:block;pointer-events:none;"></svg></section>'
    + '</section>'
    # Torn-kraft & masking-tape physical joint sitting FLUSH over the exact Ticket -> Closing seam (ZERO gap!)
    + '<section style="width:100%;height:0;margin-top:-18px;overflow:visible;pointer-events:none;transform:scale(1);">'
    + '<svg width="100%" viewBox="0 0 750 64" style="display:block;pointer-events:none;background-image:url(images/dada_final/seam_ticket_closing.png);background-size:100% 100%;background-repeat:no-repeat;"></svg>'
    + '</section>'
    # 5. AI Closing Poster (Staggered big unified 华文中宋 + Finale Blessing!)
    + svg_blk("images/dada_final/dada_closing.png", 1333)
    + '</section>'
)

with open(os.path.join(BASE_DIR, "wechat-mp-preview.html"), "w", encoding="utf-8") as f:
    f.write(
        '<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1.0">'
        '<title>翻过这一年的日历，轮机陪你奔赴 12.19</title>'
        '<style>html,body{margin:0;padding:0;background:#EDE6D8;} ::-webkit-scrollbar{display:none;}</style>'
        '</head><body>\n' + body + '\n</body></html>'
    )
print("100% SEAMLESS AI-UNIFIED DADAISM HTML BUILT!")
