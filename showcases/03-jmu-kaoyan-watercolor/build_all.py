"""Build BOTH:
1. wechat-mp-preview.html — 100% WeChat MP whitelisted modular <section><svg> HTML
   (zero id=, zero <image>, zero <script>, zero <filter>, transform:scale(1),
   0-width physical collapse on Scene 1 multi-tap).
2. index.html — Local interactive 375px/414px phone preview workbench with Reset button.
"""
import os
import html as html_lib

BASE_DIR = r"./workspace\jmu-kaoyan-interactive"

FONT_DISPLAY = "'STZhongsong', 'Songti SC', 'Noto Serif SC', 'Kaiti SC', Georgia, serif"
FONT_SANS = "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
FONT_SERIF = "'Songti SC', 'STSong', 'Noto Serif SC', 'SimSun', serif"

BG_PAPER = "#FAF8F5"
INK_DARK = "#1F2D3D"
INK_MUTED = "#5A6775"
NAVY = "#243B55"
TERRACOTTA = "#B85042"
SAGE = "#3D7068"
OCHRE_BG = "#F6EBCE"
CORAL_BG = "#F5DFD7"
TEAL_ACCENT = "#00C9B1"
MAGENTA_ACCENT = "#E83E6B"


def esc(s: str) -> str:
    return html_lib.escape(s, quote=True)


def guide_bar_svg(text: str, accent_left="#00C9B1", accent_right="#E83E6B") -> str:
    """Clean single-line Glitch guide capsule (zero &nbsp; smear)."""
    w = min(690, max(380, len(text) * 23 + 96))
    x = (750 - w) // 2
    return (
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};">'
        f'<svg width="100%" viewBox="0 0 750 64" style="display:block;background-color:{BG_PAPER};">'
        f'<rect x="{x}" y="12" width="{w}" height="40" rx="20" fill="#F2ECE2" stroke="#DCD2C2" stroke-width="1.5"/>'
        f'<rect x="{x+14}" y="22" width="5" height="20" rx="2.5" fill="{accent_left}"/>'
        f'<rect x="{x+w-19}" y="22" width="5" height="20" rx="2.5" fill="{accent_right}"/>'
        f'<text x="375" y="38" text-anchor="middle" font-family="{FONT_SANS}" font-size="21" font-weight="600" fill="{NAVY}">{esc(text)}</text>'
        f'</svg></section>'
    )


def speech_bubble(x: int, y: int, w: int, lines: list[str], tail_dir: str = "down-left",
                  bg: str = "#FFFDF9", stroke: str = "#2A3E52", text_color: str = "#1F2D3D",
                  font_size: int = 21, line_h: int = 30) -> str:
    """Compact hand-drawn-feel speech bubble with guaranteed zero text overflow."""
    pad_y = 18
    h = pad_y * 2 + len(lines) * line_h - (line_h - font_size) + 6
    parts = []
    # Soft drop shadow
    parts.append(f'<rect x="{x+3}" y="{y+4}" width="{w}" height="{h}" rx="18" fill="#1F2D3D" fill-opacity="0.10"/>')
    # Main bubble
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>')
    # Tail pointer
    if tail_dir == "down-left":
        tx = x + 38
        parts.append(f'<polygon points="{tx},{y+h-1} {tx+18},{y+h-1} {tx-4},{y+h+16}" fill="{bg}"/>')
        parts.append(f'<polyline points="{tx},{y+h} {tx-4},{y+h+16} {tx+18},{y+h}" fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>')
    elif tail_dir == "down-right":
        tx = x + w - 56
        parts.append(f'<polygon points="{tx},{y+h-1} {tx+18},{y+h-1} {tx+22},{y+h+16}" fill="{bg}"/>')
        parts.append(f'<polyline points="{tx},{y+h} {tx+22},{y+h+16} {tx+18},{y+h}" fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>')
    elif tail_dir == "right":
        ty = y + h // 2 - 8
        parts.append(f'<polygon points="{x+w-1},{ty} {x+w-1},{ty+18} {x+w+16},{ty+9}" fill="{bg}"/>')
        parts.append(f'<polyline points="{x+w},{ty} {x+w+16},{ty+9} {x+w},{ty+18}" fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>')
    elif tail_dir == "up-right":
        tx = x + w - 62
        parts.append(f'<polygon points="{tx},{y+1} {tx+18},{y+1} {tx+22},{y-15}" fill="{bg}"/>')
        parts.append(f'<polyline points="{tx},{y} {tx+22},{y-15} {tx+18},{y}" fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>')
    # Single-line crisp text elements
    cy = y + pad_y + font_size - 2
    for ln in lines:
        parts.append(f'<text x="{x + w // 2}" y="{cy}" text-anchor="middle" font-family="{FONT_SANS}" font-size="{font_size}" font-weight="500" fill="{text_color}">{esc(ln)}</text>')
        cy += line_h
    return "".join(parts)


def stationery_card_svg(tag: str, paragraphs: list[list[str]], accent: str = SAGE) -> str:
    """Magazine stationery card with dynamic height formula (rect_h = cur_y + 56)."""
    card_x, card_w = 42, 666
    cur_y = 92
    text_nodes = []
    # Tag pill at top-left
    tag_w = len(tag) * 19 + 44
    text_nodes.append(
        f'<rect x="{card_x+32}" y="38" width="{tag_w}" height="34" rx="17" fill="{accent}" fill-opacity="0.12"/>'
        f'<text x="{card_x+32 + tag_w//2}" y="61" text-anchor="middle" font-family="{FONT_SANS}" font-size="19" font-weight="600" fill="{accent}">{esc(tag)}</text>'
    )
    # Subtle nautical wave ornament at top-right
    text_nodes.append(
        f'<path d="M{card_x+card_w-96},56 Q{card_x+card_w-82},46 {card_x+card_w-68},56 T{card_x+card_w-40},56" fill="none" stroke="{accent}" stroke-width="2" stroke-opacity="0.45" stroke-linecap="round"/>'
        f'<circle cx="{card_x+card_w-32}" cy="56" r="3" fill="{TERRACOTTA}" fill-opacity="0.55"/>'
    )
    cur_y = 116
    for p_idx, p_lines in enumerate(paragraphs):
        for ln in p_lines:
            text_nodes.append(
                f'<text x="{card_x+34}" y="{cur_y}" font-family="{FONT_SERIF}" font-size="25" fill="{INK_DARK}" letter-spacing="0.6">{esc(ln)}</text>'
            )
            cur_y += 42
        if p_idx < len(paragraphs) - 1:
            cur_y += 18

    rect_h = cur_y + 24
    total_h = rect_h + 44
    # Dotted notebook ledger lines lightly behind
    bg_lines = []
    for ly in range(126, rect_h - 14, 42):
        bg_lines.append(f'<line x1="{card_x+30}" y1="{ly}" x2="{card_x+card_w-30}" y2="{ly}" stroke="#E6DEC8" stroke-width="1" stroke-dasharray="3 5"/>')

    return (
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};">'
        f'<svg width="100%" viewBox="0 0 750 {total_h}" style="display:block;background-color:{BG_PAPER};">'
        f'<rect x="{card_x+4}" y="22" width="{card_w}" height="{rect_h}" rx="18" fill="#1F2D3D" fill-opacity="0.05"/>'
        f'<rect x="{card_x}" y="16" width="{card_w}" height="{rect_h}" rx="18" fill="#FFFDF9" stroke="#E2D9C8" stroke-width="1.6"/>'
        f'{"".join(bg_lines)}'
        f'{"".join(text_nodes)}'
        f'<circle cx="{card_x+card_w-46}" cy="{rect_h-8}" r="2.5" fill="#C9BFA9"/>'
        f'<circle cx="{card_x+card_w-34}" cy="{rect_h-8}" r="2.5" fill="#C9BFA9"/>'
        f'<circle cx="{card_x+card_w-22}" cy="{rect_h-8}" r="2.5" fill="#C9BFA9"/>'
        f'</svg></section>'
    )


def glitch_2layer_section(img_a: str, img_b: str, overlays_a: str, overlays_b: str,
                          h: int = 560, click_hint_y: int = 516) -> str:
    """2-layer WeChat-safe Glitch reveal using transform:scale(1) + 0-width collapse."""
    return (
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};overflow:hidden;">'
        # Bottom Layer (B - revealed)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
        f'<svg width="100%" viewBox="0 0 750 {h}" style="display:block;background-image:url({img_b});background-size:100% 100%;background-repeat:no-repeat;">'
        f'{overlays_b}'
        f'</svg></section>'
        # Top Layer (A - Glitch GIF cover, collapses to width="0" on click)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
        f'<svg width="100%" viewBox="0 0 750 {h}" style="display:block;cursor:pointer;background-image:url({img_a});background-size:100% 100%;background-repeat:no-repeat;">'
        f'<animate attributeName="opacity" values="1;0.24;0.92;0.14;0.74;0" keyTimes="0;0.18;0.34;0.52;0.70;1" dur="0.44s" begin="click" fill="freeze"/>'
        f'<set attributeName="width" to="0" begin="click+0.46s" fill="freeze"/>'
        f'<set attributeName="visibility" to="hidden" begin="click+0.46s" fill="freeze"/>'
        f'{overlays_a}'
        f'<rect x="0" y="0" width="750" height="{h}" fill="#000000" fill-opacity="0.001"/>'
        f'</svg></section>'
        # Aspect-ratio spacer (locks height with 0px jump forever)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;pointer-events:none;">'
        f'<svg width="100%" viewBox="0 0 750 {h}" style="display:block;pointer-events:none;"></svg>'
        f'</section></section>'
    )


def scene1_3layer_section() -> str:
    """Scene 1: 3-Layer 0-Width Physical Collapse (1A -> 1B -> 1B_egg)."""
    overlays_egg = (
        speech_bubble(158, 92, 326, ["“呜哇，被你发现啦！", "最后三天，蓝鲸灵陪你", "把心态守得稳稳的！”"],
                      tail_dir="right", bg="#FFFDF6", stroke=SAGE, text_color=NAVY, font_size=20, line_h=28)
        + f'<rect x="26" y="492" width="232" height="36" rx="18" fill="{SAGE}" fill-opacity="0.90"/>'
        + f'<text x="142" y="516" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FFFFFF">✦ 已捕获蓝鲸灵应援彩蛋</text>'
    )
    overlays_1b = (
        speech_bubble(26, 26, 338, ["“肖四背了又忘，专业课", "还有两套真题没复盘完……”"],
                      tail_dir="down-left", bg="#FFFDF9", stroke=NAVY, font_size=20, line_h=28)
        + speech_bubble(392, 32, 330, ["“别急，把最后三天拆成小事，", "你比想象中稳得多！”"],
                        tail_dir="down-right", bg="#FFF9EE", stroke=TERRACOTTA, text_color="#4A2C23", font_size=20, line_h=28)
        # Pulsing teal highlight ring around the official whale plush on the right desk corner
        + f'<rect x="476" y="216" width="218" height="278" rx="22" fill="none" stroke="{TEAL_ACCENT}" stroke-width="3" stroke-dasharray="10 7">'
        + f'<animate attributeName="stroke-opacity" values="0.95;0.35;0.95" dur="1.8s" repeatCount="indefinite"/></rect>'
        + f'<rect x="486" y="176" width="198" height="34" rx="17" fill="#1C3A47" fill-opacity="0.92"/>'
        + f'<text x="585" y="199" text-anchor="middle" font-family="{FONT_SANS}" font-size="17" font-weight="600" fill="#7BF5E6">⚡ 异常信号 · 点蓝鲸灵</text>'
    )
    overlays_1a = (
        f'<rect x="242" y="494" width="266" height="38" rx="19" fill="#1F2D3D" fill-opacity="0.80"/>'
        f'<text x="375" y="519" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FAF8F5">轻触画面 · 修复深夜信号波动</text>'
    )
    return (
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};overflow:hidden;">'
        # DOM 1 (Bottom): 1B_egg (revealed after Tap 2)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
        f'<svg width="100%" viewBox="0 0 750 560" style="display:block;background-image:url(images/1B_egg.png);background-size:100% 100%;background-repeat:no-repeat;">'
        f'{overlays_egg}'
        f'</svg></section>'
        # DOM 2 (Middle): 1B (revealed after Tap 1, collapses to width=0 on Tap 2!)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
        f'<svg width="100%" viewBox="0 0 750 560" style="display:block;cursor:pointer;background-image:url(images/1B.png);background-size:100% 100%;background-repeat:no-repeat;">'
        f'<animate attributeName="opacity" from="1" to="0" dur="0.34s" begin="click" fill="freeze"/>'
        f'<set attributeName="width" to="0" begin="click+0.36s" fill="freeze"/>'
        f'<set attributeName="visibility" to="hidden" begin="click+0.36s" fill="freeze"/>'
        f'{overlays_1b}'
        f'<rect x="0" y="0" width="750" height="560" fill="#000000" fill-opacity="0.001"/>'
        f'</svg></section>'
        # DOM 3 (Top): 1A_glitch.gif (collapses to width=0 on Tap 1!)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
        f'<svg width="100%" viewBox="0 0 750 560" style="display:block;cursor:pointer;background-image:url(images/_glitch_gif/1A_glitch.gif);background-size:100% 100%;background-repeat:no-repeat;">'
        f'<animate attributeName="opacity" values="1;0.22;0.92;0.14;0.76;0" keyTimes="0;0.18;0.34;0.52;0.70;1" dur="0.44s" begin="click" fill="freeze"/>'
        f'<set attributeName="width" to="0" begin="click+0.46s" fill="freeze"/>'
        f'<set attributeName="visibility" to="hidden" begin="click+0.46s" fill="freeze"/>'
        f'{overlays_1a}'
        f'<rect x="0" y="0" width="750" height="560" fill="#000000" fill-opacity="0.001"/>'
        f'</svg></section>'
        # DOM 4 (Spacer): Locks 750:560 container height forever (0px layout jump!)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;pointer-events:none;">'
        f'<svg width="100%" viewBox="0 0 750 560" style="display:block;pointer-events:none;"></svg>'
        f'</section></section>'
    )


def act5_bag_check_section() -> str:
    """Act 5: Tall 750x1000 panoramic desk with 3 self-clicking pills updating top mascot bubble."""
    default_bubble = speech_bubble(
        48, 22, 540,
        ["“考研手账打开啦！轻触左侧三件装备装袋，", "再往下滑，解锁蓝鲸灵的三大考前锦囊！”"],
        tail_dir="down-right", bg="#FFFDF9", stroke=NAVY, text_color=INK_DARK, font_size=20, line_h=29
    )

    items = [
        ("证件双件套", 436, [
            "“身份证 + 多印两份的准考证分开放！",
            "考前夜放进透明袋最稳妥！”"
        ]),
        ("文具与手表", 676, [
            "“黑色签字笔多备几支，2B铅笔削好，",
            "小刀胶水按考点要求备齐！”"
        ]),
        ("红袋暖心补给", 878, [
            "“学院送的红袋暖心物资装好！",
            "保温杯、巧克力、暖贴都能救急！”"
        ]),
    ]

    pill_groups = []
    # Top guide label above items
    pill_groups.append(
        f'<rect x="52" y="218" width="224" height="36" rx="18" fill="{NAVY}"/>'
        f'<text x="164" y="242" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FAF8F5">👇 点击逐项装袋核对</text>'
    )
    for label, py, reply_lines in items:
        px, pw, ph = 52, 232, 50
        # Clickable pill + reveal group (badge + opaque top speech bubble)
        reply_bubble = speech_bubble(
            48, 22, 540, reply_lines,
            tail_dir="down-right", bg="#FFF9EE", stroke=TERRACOTTA, text_color="#3E241C", font_size=20, line_h=29
        )
        pill_groups.append(
            f'<g style="cursor:pointer;">'
            # Visible pill button
            f'<rect x="{px+2}" y="{py+3}" width="{pw}" height="{ph}" rx="25" fill="#1F2D3D" fill-opacity="0.12"/>'
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="25" fill="#FFFDF9" stroke="{NAVY}" stroke-width="2.2"/>'
            f'<text x="{px + pw//2}" y="{py+32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="21" font-weight="600" fill="{NAVY}">{esc(label)}</text>'
            # Hidden reveal: coral badge offset cleanly to top-right + opaque top replacement speech bubble
            f'<g opacity="0" style="pointer-events:none;">'
            f'<animate attributeName="opacity" from="0" to="1" dur="0.25s" begin="click" fill="freeze"/>'
            f'<rect x="{px+pw-58}" y="{py-18}" width="96" height="30" rx="15" fill="{TERRACOTTA}"/>'
            f'<text x="{px+pw-10}" y="{py+3}" text-anchor="middle" font-family="{FONT_SANS}" font-size="16" font-weight="600" fill="#FFFFFF">✓ 已就位</text>'
            f'{reply_bubble}'
            f'</g>'
            # Transparent hitbox over the pill (triggers parent <g>'s click? Wait: SMIL begin="click" on child <animate> inside <g> fires when that <g> is clicked!)
            f'</g>'
        )
    # Wait! CRITICAL SMIL CHECK: In SVG SMIL, `<animate begin="click">` inside `<g opacity="0" style="pointer-events:none;">`
    # only fires if the `<g opacity="0">` ITSELF is clicked — NOT its parent!
    # Instead, put `<g>` containing the pill AND the `<g opacity="0">`? NO — if we put `<animate>` on the outer `<g>`, it animates the outer `<g>`.
    # How did we do Act 5 in jmu-cet-interactive without `id`?
    # Let's do it 100% cleanly: put the pill `<rect>` INSIDE the same `<g>` that has `<animate>`? No, the pill must stay visible!
    # Look! Put a `<g style="cursor:pointer;">` where the pill is ALREADY visible at `opacity="1"`, and the badge + replacement bubble sit inside a sibling `<g>`? No, without `id`, an element's `begin="click"` only listens to clicks on ITSELF (or its descendants)!
    # SO: make the `<g>` cover the pill with a transparent clickable `<rect>` INSIDE the `<g opacity="0">` — WAIT: an element with `opacity="0"` STILL RECEIVES CLICKS as long as it does NOT have `pointer-events:none`!
    # YES!! In SVG & WeChat: `<g opacity="0">` with `fill-opacity="0.001"` hitbox `<rect x=px y=py width=pw height=ph>` RECEIVES CLICKS at `opacity="0"`, and when clicked, `<animate attributeName="opacity" from="0" to="1" dur="0.24s" begin="click" fill="freeze"/>` fades in the badge AND the top speech bubble (with `pointer-events:none` on the bubble so it doesn't eat clicks, and `pointer-events:auto` on the pill hitbox)!
    # Let's verify: when `opacity="0"`, the pill below is 100% visible. When clicked, the `<g>` (which contains the hitbox, the coral badge, and the opaque top speech bubble) animates from `opacity="0"` to `opacity="1"`!
    # Even better: if the user clicks Pill 1, then Pill 2, then Pill 3, Pill 2's bubble is later in DOM order so it cleanly paints over Pill 1's bubble!
    pill_groups = [
        f'<rect x="52" y="218" width="224" height="36" rx="18" fill="{NAVY}"/>',
        f'<text x="164" y="242" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FAF8F5">👇 点击逐项装袋核对</text>',
    ]
    for label, py, reply_lines in items:
        px, pw, ph = 52, 232, 50
        reply_bubble = speech_bubble(
            48, 22, 540, reply_lines,
            tail_dir="down-right", bg="#FFF9EE", stroke=TERRACOTTA, text_color="#3E241C", font_size=20, line_h=29
        )
        # Always-visible pill base
        pill_groups.append(
            f'<rect x="{px+2}" y="{py+3}" width="{pw}" height="{ph}" rx="25" fill="#1F2D3D" fill-opacity="0.12"/>'
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="25" fill="#FFFDF9" stroke="{NAVY}" stroke-width="2.2"/>'
            f'<text x="{px + pw//2}" y="{py+32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="21" font-weight="600" fill="{NAVY}">{esc(label)}</text>'
        )
        # Self-targeted click-to-reveal overlay group (opacity 0 -> 1 on click of its pill hitbox!)
        pill_groups.append(
            f'<g opacity="0" style="pointer-events:none;">'
            f'<animate attributeName="opacity" from="0" to="1" dur="0.22s" begin="click" fill="freeze"/>'
            f'<rect x="{px+pw-58}" y="{py-18}" width="96" height="30" rx="15" fill="{TERRACOTTA}"/>'
            f'<text x="{px+pw-10}" y="{py+3}" text-anchor="middle" font-family="{FONT_SANS}" font-size="16" font-weight="600" fill="#FFFFFF">✓ 已就位</text>'
            f'{reply_bubble}'
            f'<rect x="{px-4}" y="{py-4}" width="{pw+8}" height="{ph+8}" rx="28" fill="#000000" fill-opacity="0.001" style="pointer-events:auto;cursor:pointer;"/>'
            f'</g>'
        )

    return (
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};">'
        f'<svg width="100%" viewBox="0 0 750 1000" style="display:block;background-image:url(images/5A.png);background-size:100% 100%;background-repeat:no-repeat;">'
        f'{default_bubble}'
        f'{"".join(pill_groups)}'
        f'</svg></section>'
    )


def combined_tip_scene(img_a_gif: str, img_b: str, tip_num: str, tip_title: str,
                       locked_hint: str, tip_lines: list[str], accent: str = SAGE) -> str:
    """Scenes 6-8: ONE 750x844 <svg> pair combining 750x560 artwork + dynamic tip card below."""
    total_h = 844
    card_x, card_y, card_w, card_h = 42, 578, 666, 244

    # Locked card (shown on A before click)
    locked_card = (
        f'<rect x="{card_x}" y="{card_y}" width="{card_w}" height="{card_h}" rx="18" fill="#F4EFE6" stroke="#DDD4C3" stroke-width="1.6" stroke-dasharray="7 5"/>'
        f'<rect x="{card_x+28}" y="{card_y+26}" width="128" height="32" rx="16" fill="{NAVY}" fill-opacity="0.10"/>'
        f'<text x="{card_x+92}" y="{card_y+48}" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="{NAVY}">{esc(tip_num)} · 待解锁</text>'
        f'<text x="375" y="{card_y+126}" text-anchor="middle" font-family="{FONT_SANS}" font-size="23" font-weight="600" fill="{NAVY}">{esc(locked_hint)}</text>'
        f'<text x="375" y="{card_y+168}" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" fill="{INK_MUTED}">👆 轻触上方画面或卡片，同步切换稳压模式与考前锦囊</text>'
    )

    # Unlocked card (shown on B after click)
    lines_svg = []
    cy = card_y + 114
    for ln in tip_lines:
        lines_svg.append(
            f'<text x="{card_x+32}" y="{cy}" font-family="{FONT_SANS}" font-size="21" fill="{INK_DARK}">{esc(ln)}</text>'
        )
        cy += 36
    unlocked_card = (
        f'<rect x="{card_x+3}" y="{card_y+4}" width="{card_w}" height="{card_h}" rx="18" fill="#1F2D3D" fill-opacity="0.06"/>'
        f'<rect x="{card_x}" y="{card_y}" width="{card_w}" height="{card_h}" rx="18" fill="#FFFDF9" stroke="{accent}" stroke-width="2"/>'
        f'<rect x="{card_x+28}" y="{card_y+24}" width="152" height="32" rx="16" fill="{accent}"/>'
        f'<text x="{card_x+104}" y="{card_y+46}" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FFFFFF">{esc(tip_num)} · 已解锁</text>'
        f'<text x="{card_x+194}" y="{card_y+47}" font-family="{FONT_SANS}" font-size="22" font-weight="700" fill="{NAVY}">{esc(tip_title)}</text>'
        f'<line x1="{card_x+28}" y1="{card_y+72}" x2="{card_x+card_w-28}" y2="{card_y+72}" stroke="#E8E0D0" stroke-width="1.2"/>'
        f'{"".join(lines_svg)}'
    )

    return (
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};overflow:hidden;">'
        # Bottom Layer (B: unlocked image + unlocked tip card)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
        f'<svg width="100%" viewBox="0 0 750 {total_h}" style="display:block;background-color:{BG_PAPER};background-image:url({img_b});background-size:100% auto;background-position:0 0;background-repeat:no-repeat;">'
        f'{unlocked_card}'
        f'</svg></section>'
        # Top Layer (A: Glitch GIF + locked tip card -> collapses to width="0" on click)
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;height:0;overflow:visible;transform:scale(1);">'
        f'<svg width="100%" viewBox="0 0 750 {total_h}" style="display:block;cursor:pointer;background-color:{BG_PAPER};background-image:url({img_a_gif});background-size:100% auto;background-position:0 0;background-repeat:no-repeat;">'
        f'<animate attributeName="opacity" values="1;0.24;0.92;0.14;0.74;0" keyTimes="0;0.18;0.34;0.52;0.70;1" dur="0.44s" begin="click" fill="freeze"/>'
        f'<set attributeName="width" to="0" begin="click+0.46s" fill="freeze"/>'
        f'<set attributeName="visibility" to="hidden" begin="click+0.46s" fill="freeze"/>'
        f'{locked_card}'
        f'<rect x="0" y="0" width="750" height="{total_h}" fill="#000000" fill-opacity="0.001"/>'
        f'</svg></section>'
        # Spacer
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;pointer-events:none;">'
        f'<svg width="100%" viewBox="0 0 750 {total_h}" style="display:block;pointer-events:none;"></svg>'
        f'</section></section>'
    )


def build_article_body() -> str:
    blocks = []

    # 0. Opening Poetic Display Header (STZhongsong normal weight, soft parchment brush strokes)
    blocks.append(
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};">'
        f'<svg width="100%" viewBox="0 0 750 236" style="display:block;background-color:{BG_PAPER};">'
        f'<rect x="248" y="34" width="254" height="30" rx="15" fill="#EDE4D3"/>'
        f'<text x="375" y="55" text-anchor="middle" font-family="{FONT_SANS}" font-size="16" font-weight="600" fill="{NAVY}" letter-spacing="1.5">集美大学轮机工程学院 · 考研特辑</text>'
        f'<path d="M132,126 Q375,118 618,124" stroke="{OCHRE_BG}" stroke-width="24" stroke-linecap="round" fill="none"/>'
        f'<text x="375" y="132" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="38" font-weight="normal" fill="{NAVY}" letter-spacing="2">那些以为熬不过去的深夜，</text>'
        f'<path d="M96,188 Q375,180 654,186" stroke="{CORAL_BG}" stroke-width="24" stroke-linecap="round" fill="none"/>'
        f'<text x="375" y="194" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="38" font-weight="normal" fill="{NAVY}" letter-spacing="2">原来都有人在悄悄替你点亮灯火。</text>'
        f'</svg></section>'
    )

    # 1. Scene 1 (3-layer 0-width collapse: 1A -> 1B -> 1B_egg)
    blocks.append(guide_bar_svg("⚡ 自习室出现信号波动 · 点击切换深夜陪伴模式"))
    blocks.append(scene1_3layer_section())

    # Card 01
    blocks.append(stationery_card_svg(
        "01 · 黎明前的航道",
        [
            ["距离十二月十九日，只剩最后三天。"],
            ["你是不是也在某个凌晨，", "盯着眼前越背越像“新面孔”的笔记，", "忽然觉得心里空了一拍？"],
            ["清晨走过嘉庚楼下的冷风，", "写满公式与批注的草稿纸，", "还有自习室走廊里一直亮到熄灯的那盏光——", "那些无人问津的坚持，", "其实早已悄悄替你铺好了航道。"],
        ],
        accent=SAGE
    ))

    # 2. Scene 2 (2A -> 2B: "一站式"学生社区暖灯开门)
    blocks.append(guide_bar_svg("⚡ 社区门前微凉 · 点击推开「一站式」学生社区的门"))
    blocks.append(glitch_2layer_section(
        "images/_glitch_gif/2A_glitch.gif",
        "images/2B.png",
        overlays_a=(
            f'<rect x="235" y="494" width="280" height="38" rx="19" fill="#1F2D3D" fill-opacity="0.80"/>'
            f'<text x="375" y="519" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FAF8F5">轻触画面 · 推开温暖的社区大门</text>'
        ),
        overlays_b=(
            speech_bubble(342, 26, 368, ["“复习节奏稳住，千万别熬太晚，", "天冷记得多穿一件！”"],
                          tail_dir="down-right", bg="#FFF9EE", stroke=TERRACOTTA, text_color="#4A2C23", font_size=20, line_h=28)
            + speech_bubble(28, 434, 344, ["“原来这一路，从来都不是", "我一个人在孤军奋战。”"],
                            tail_dir="up-right", bg="#FFFDF9", stroke=NAVY, font_size=20, line_h=28)
        ),
    ))

    # Card 02 (Weaving the real care event warmly)
    blocks.append(stationery_card_svg(
        "02 · 红袋子里的温度",
        [
            ["就在考前最紧绷的这几天，", "轮机工程学院把一份实打实的暖意，", "搬进了「一站式」学生社区。"],
            ["学院领导与全体毕业班辅导员围坐到大家身边，", "轻声聊起复习进度、报考院校和眼前的难关，", "叮嘱大家稳扎稳打、劳逸结合，", "把心态调到最松弛的档位。"],
            ["桌上整整齐齐码好的红袋子与甜滋滋的蛋糕，", "装下的不只是慰问物资与考前补给，", "更是一整个「温暖集体」递到你手心里的笃定与撑腰。"],
        ],
        accent=TERRACOTTA
    ))

    # 3. Scene 3 (3A Watercolor -> 3B Real Event Photo Reveal!)
    blocks.append(guide_bar_svg("⚡ 记忆显影 · 点击将手绘水彩切换为真实慰问现场"))
    blocks.append(glitch_2layer_section(
        "images/_glitch_gif/3A_glitch.gif",
        "images/3B.png",
        overlays_a=(
            f'<rect x="210" y="494" width="330" height="38" rx="19" fill="#1F2D3D" fill-opacity="0.82"/>'
            f'<text x="375" y="519" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FAF8F5">轻触画面 · 显影真实考研慰问瞬间</text>'
        ),
        overlays_b=(
            f'<rect x="130" y="496" width="490" height="36" rx="18" fill="#1F2D3D" fill-opacity="0.82"/>'
            f'<text x="375" y="520" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FFF8EC">2026 轮机工程学院 · 「一站式」学生社区考研慰问现场</text>'
        ),
    ))

    # Card 03 (Marine Engineering "工海" spirit)
    blocks.append(stationery_card_svg(
        "03 · 破浪者的底气",
        [
            ["轮机人最懂一艘船远航的道理：", "真正托住船身穿越冬日涌浪的，", "从来不是起航前那一刻的慌张，", "而是机舱里日复一日蓄满的沉稳动力。"],
            ["学院的牵挂、师长的叮嘱、并肩作战的同窗，", "还有过去三百多个日夜里从没放弃的自己——", "这一切汇在一起，", "就是你奔赴「工海」新征程的最大底气。"],
        ],
        accent=NAVY
    ))

    # 4. Scene 4 (4A Closed Jiageng Exam Door -> 4B Open Sunlit Entrance)
    blocks.append(guide_bar_svg("⚡ 12月19日晨光已至 · 点击推开考场大门"))
    blocks.append(glitch_2layer_section(
        "images/_glitch_gif/4A_glitch.gif",
        "images/4B.png",
        overlays_a=(
            f'<rect x="235" y="494" width="280" height="38" rx="19" fill="#1F2D3D" fill-opacity="0.80"/>'
            f'<text x="375" y="519" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FAF8F5">轻触画面 · 步入12月19日考场</text>'
        ),
        overlays_b=(
            speech_bubble(184, 30, 382, ["“所有的准备都已就位，", "这一程，稳稳落笔！”"],
                          tail_dir="down-right", bg="#FFFDF9", stroke=NAVY, font_size=21, line_h=29)
        ),
    ))

    # Finale Blessing Banner
    blocks.append(
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};">'
        f'<svg width="100%" viewBox="0 0 750 236" style="display:block;background-color:{BG_PAPER};">'
        f'<text x="375" y="56" text-anchor="middle" font-family="{FONT_SERIF}" font-size="24" fill="{INK_MUTED}">把所有的焦虑都留在昨夜的风里吧。</text>'
        f'<path d="M210,112 Q375,104 540,110" stroke="{OCHRE_BG}" stroke-width="22" stroke-linecap="round" fill="none"/>'
        f'<text x="375" y="118" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="36" font-weight="normal" fill="{NAVY}" letter-spacing="2">笔锋就位，风已起势，</text>'
        f'<text x="375" y="164" text-anchor="middle" font-family="{FONT_SERIF}" font-size="23" fill="{INK_DARK}">接下来的两天四场，只管从容写下你的答案。</text>'
        f'<text x="375" y="206" text-anchor="middle" font-family="{FONT_SANS}" font-size="22" font-weight="700" fill="{TERRACOTTA}">12月19日，集美大学轮机工程学院祝你一战成硕、稳稳上岸！</text>'
        f'</svg></section>'
    )

    # 5. Act 5 (Tall Panoramic Bag-Check Desk + Dynamic 蓝鲸灵 Dialogue)
    blocks.append(guide_bar_svg("✦ 蓝鲸灵考前手账 · 点击左侧三件装备一键核对"))
    blocks.append(act5_bag_check_section())

    # 6-8. Combined Glitch Scene + Dynamic Tip Cards
    blocks.append(guide_bar_svg("⚡ 锦囊一 · 点击切换考前三天作息与心态稳压态"))
    blocks.append(combined_tip_scene(
        "images/_glitch_gif/6A_glitch.gif",
        "images/6B.png",
        tip_num="锦囊 01",
        tip_title="把生物钟调到「8:30 / 14:00」",
        locked_hint="考前三天越背越慌、凌晨一点睡不着？",
        tip_lines=[
            "① 不再硬啃偏题怪题，温和复盘高频背诵点与错题本。",
            "② 按 8:30 与 14:00 考试时段轻度热身，激活答题手感。",
            "③ 晚上十点半前安心躺下，睡饱比多背两页更能稳住发挥！",
        ],
        accent=SAGE
    ))

    blocks.append(guide_bar_svg("⚡ 锦囊二 · 点击切换考场时间分配与得分策略"))
    blocks.append(combined_tip_scene(
        "images/_glitch_gif/7A_glitch.gif",
        "images/7B.png",
        tip_num="锦囊 02",
        tip_title="遇难不恋战，稳拿基本盘",
        locked_hint="考场遇到生词或“拦路虎”大题瞬间卡壳？",
        tip_lines=[
            "① 政治大题分点条理清晰、字迹工整，卷面清爽更讨喜。",
            "② 英语先稳住阅读与作文，绝不为一两个生词卡死进度。",
            "③ 数学与专业课遇难题果断标记跳过，会做的分一分不漏！",
        ],
        accent=NAVY
    ))

    blocks.append(guide_bar_svg("⚡ 锦囊三 · 点击切换两日四场保暖续航策略"))
    blocks.append(combined_tip_scene(
        "images/_glitch_gif/8A_glitch.gif",
        "images/8B.png",
        tip_num="锦囊 03",
        tip_title="穿暖吃好，考完一科绝不对答案",
        locked_hint="两日四场高强度拉锯，考间吹风手凉又想对答案？",
        tip_lines=[
            "① 十二月清晨考场偏凉，穿方便穿脱、手腕利落的保暖外套。",
            "② 考完一科立刻翻篇，不刷热搜、不对答案，保护好心态。",
            "③ 中午吃七八分饱小憩片刻，留足精力稳稳打满四场！",
        ],
        accent=TERRACOTTA
    ))

    # Time Redline & Warm Tip Card
    blocks.append(
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};">'
        f'<svg width="100%" viewBox="0 0 750 264" style="display:block;background-color:{BG_PAPER};">'
        # Redline box
        f'<rect x="42" y="16" width="666" height="96" rx="16" fill="#FDF2EE" stroke="#E8B8AA" stroke-width="1.6"/>'
        f'<text x="375" y="54" text-anchor="middle" font-family="{FONT_SANS}" font-size="22" font-weight="700" fill="{TERRACOTTA}">⏰ 时间红线：12月19日—20日 每日 8:30 / 14:00 开考</text>'
        f'<text x="375" y="88" text-anchor="middle" font-family="{FONT_SANS}" font-size="19" fill="#6E3B30">开考 15 分钟后禁止入场，请务必提前抵达考场安检候考</text>'
        # Warm tip box
        f'<rect x="42" y="128" width="666" height="116" rx="16" fill="#EFF5F3" stroke="#BDD6CE" stroke-width="1.6"/>'
        f'<text x="375" y="164" text-anchor="middle" font-family="{FONT_SANS}" font-size="20" font-weight="600" fill="{SAGE}">🧥 贴心提醒：提前一天踩点确认考场楼栋与座位</text>'
        f'<text x="375" y="196" text-anchor="middle" font-family="{FONT_SANS}" font-size="19" fill="{INK_DARK}">准考证多备两份分开放并存电子版；饮食清淡温热，</text>'
        f'<text x="375" y="226" text-anchor="middle" font-family="{FONT_SANS}" font-size="19" fill="{INK_DARK}">保持平常心，就是你最稳的超常发挥！</text>'
        f'</svg></section>'
    )

    # 9. Scene 9 (9A -> 9B Hand-Stamped Cinnabar Watercolor Seal)
    blocks.append(guide_bar_svg("✦ 终章仪式 · 轻触手账卡，盖下考研顺风印章"))
    blocks.append(glitch_2layer_section(
        "images/9A.png",
        "images/9B.png",
        overlays_a=(
            speech_bubble(68, 24, 524, ["“最后一步啦！轻触下方手账卡，", "盖下你的专属考研顺风印章！”"],
                          tail_dir="down-right", bg="#FFFDF9", stroke=NAVY, font_size=21, line_h=29)
            + f'<rect x="242" y="494" width="266" height="38" rx="19" fill="{TERRACOTTA}" fill-opacity="0.90"/>'
            + f'<text x="375" y="519" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="#FFFFFF">👇 轻触盖章 · 一战成硕</text>'
        ),
        overlays_b=(
            speech_bubble(68, 24, 524, ["“印章落定！星光不负赶路人，", "蓝鲸灵在岸上等你凯旋归来！”"],
                          tail_dir="down-right", bg="#FFF9EE", stroke=TERRACOTTA, text_color="#4A2C23", font_size=21, line_h=29)
        ),
    ))

    # Footer
    blocks.append(
        f'<section style="margin:0;padding:0;line-height:0;font-size:0;background-color:{BG_PAPER};">'
        f'<svg width="100%" viewBox="0 0 750 132" style="display:block;background-color:{BG_PAPER};">'
        f'<line x1="210" y1="30" x2="540" y2="30" stroke="#DDD4C3" stroke-width="1.2"/>'
        f'<text x="375" y="66" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="{NAVY}">集美大学轮机工程学院</text>'
        f'<text x="375" y="98" text-anchor="middle" font-family="{FONT_SERIF}" font-size="17" fill="{INK_MUTED}">愿每一位奔赴考场的轮机学子，笔下有光，心中有海，一战成硕</text>'
        f'</svg></section>'
    )

    return (
        f'<section style="max-width:677px;margin:0 auto;padding:0;background-color:{BG_PAPER};overflow:hidden;">'
        + "".join(blocks)
        + "</section>"
    )


def main():
    body = build_article_body()

    # 1. WeChat MP Whitelisted Modular HTML (for preview & direct upload)
    mp_html = (
        '<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1.0">'
        '<title>距考研仅剩 3 天……前方自习室出现「信号波动」，点击查收轮机的满格底气</title>'
        f'<style>html,body{{margin:0;padding:0;background:{BG_PAPER};}}</style>'
        '</head><body>\n'
        + body
        + '\n</body></html>'
    )
    mp_path = os.path.join(BASE_DIR, "wechat-mp-preview.html")
    with open(mp_path, "w", encoding="utf-8") as f:
        f.write(mp_html)

    # 2. Local Interactive Phone Preview Workbench (index.html)
    workbench = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>集美轮机 2026 考研互动推文 · 本地预览工作台</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 24px 16px 48px;
    background: #1C232B; color: #EAE4DA;
    font-family: 'PingFang SC', 'Microsoft YaHei', sans-serif;
    display: flex; flex-direction: column; align-items: center;
  }}
  .toolbar {{
    display: flex; gap: 10px; align-items: center; flex-wrap: wrap;
    margin-bottom: 18px; background: #26313D; padding: 10px 16px;
    border-radius: 12px; border: 1px solid #394857;
  }}
  .toolbar h1 {{ font-size: 15px; margin: 0 12px 0 0; font-weight: 600; color: #F5EFE6; }}
  .toolbar button {{
    background: #364556; color: #F5EFE6; border: 1px solid #4D6175;
    padding: 6px 14px; border-radius: 8px; cursor: pointer; font-size: 13px;
  }}
  .toolbar button.active {{ background: #B85042; border-color: #D26A5B; }}
  .phone {{
    width: 390px; height: 820px; border-radius: 34px;
    border: 10px solid #0E1318; background: {BG_PAPER};
    box-shadow: 0 24px 60px rgba(0,0,0,0.55); overflow: hidden;
    transition: width 0.2s ease;
  }}
  .phone iframe {{ width: 100%; height: 100%; border: 0; background: {BG_PAPER}; }}
</style>
</head>
<body>
  <div class="toolbar">
    <h1>集美轮机 · 2026考研欧式水彩SVG推文</h1>
    <button id="btn375" onclick="setW(375)">375px</button>
    <button id="btn390" class="active" onclick="setW(390)">390px</button>
    <button id="btn414" onclick="setW(414)">414px</button>
    <button onclick="resetFrame()">↺ 一键重置互动</button>
  </div>
  <div class="phone" id="phone">
    <iframe id="frame" src="wechat-mp-preview.html"></iframe>
  </div>
  <script>
    function setW(w) {{
      document.getElementById('phone').style.width = w + 'px';
      ['btn375','btn390','btn414'].forEach(id => document.getElementById(id).classList.remove('active'));
      document.getElementById('btn' + w).classList.add('active');
    }}
    function resetFrame() {{
      const f = document.getElementById('frame');
      f.src = 'wechat-mp-preview.html?t=' + Date.now();
    }}
  </script>
</body>
</html>'''
    idx_path = os.path.join(BASE_DIR, "index.html")
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(workbench)

    # Sanity audit of wechat-mp-preview.html body
    assert 'id="' not in body, "FORBIDDEN: id= found in WeChat body!"
    assert "<image" not in body, "FORBIDDEN: <image found in WeChat body!"
    assert "<script" not in body, "FORBIDDEN: <script found in WeChat body!"
    assert "<filter" not in body, "FORBIDDEN: <filter found in WeChat body!"
    assert "position:relative" not in body, "FORBIDDEN: position:relative found!"
    assert "～" not in body, "FORBIDDEN: Android-hostile ～ found!"
    print(f"BUILT: {mp_path} ({len(body)} chars, 0 forbidden tags/attrs)")
    print(f"BUILT: {idx_path}")


if __name__ == "__main__":
    main()
