# -*- coding: utf-8 -*-
"""Build the extended 9-Scene Interactive Watercolor Comic Long Scroll for JMU Marine Engineering CET-4/6:
- Acts 1-4: 1A/1B (+ Official 蓝鲸灵 hidden egg), 2A/2B, 3A/3B, Redesigned Front-View 4A/4B
- Dainty compact comic bubbles (19.5px) + zero stiff vertical lines / zero cross-image dashed lines
- Act 5 Decluttered & Expanded into 5 spacious interactive stages:
    5.1 Clean Bag-Check over 5A.png (minimal unobtrusive left pills + 1 sleek top bubble)
    5.2 Scene 6 (6A<->6B Glitch Fold): Listening Rhythm Tip
    5.3 Scene 7 (7A<->7B Glitch Fold): Reading Elimination Tip
    5.4 Scene 8 (8A<->8B Glitch Fold): Translation & Writing Tip
    5.5 Clean Time Redline & Warm Exam-Day Tip Card
    5.6 Scene 9 (9A<->9B Image Stamp Fold): Authentic Watercolor-Textured Saturday Tailwind Stamp (ZERO code-drawn seal!)
"""
import html
import os
import re

DIR = os.path.dirname(os.path.abspath(__file__))

FONT_NARRATIVE = "Kaiti, STKaiti, 'LXGW WenKai', 'BiauKai', 'Songti SC', serif"
FONT_BUBBLE = "'Hannotate SC', 'HanziPen SC', 'Wawati SC', 'YouYuan', cursive"
FONT_GLITCH = "'Courier New', 'Menlo', monospace"
FONT_TITLE = "'STZhongsong', 'Songti SC', 'Kaiti', 'STKaiti', serif"


def esc(s):
    return html.escape(s, quote=True)


def build_glitch_capsule(y, text):
    """Sleek clean monospace Glitch prompt pill."""
    return f"""
  <!-- Glitch Guide Pill (y={y}, h=50) -->
  <g transform="translate(0,{y})">
    <rect x="24" y="3" width="702" height="46" rx="23" fill="#1E3A5F" opacity="0.06" transform="translate(0,3)"/>
    <rect x="24" y="0" width="702" height="48" rx="24" fill="#FFFFFF" stroke="#D8E1EB" stroke-width="1.8"/>
    <rect x="34" y="9" width="6" height="30" rx="3" fill="#00F5D4"/>
    <rect x="710" y="9" width="6" height="30" rx="3" fill="#FF0054"/>
    <text x="373" y="31" fill="#00F5D4" opacity="0.55" font-family="{FONT_GLITCH}" font-size="21.5" font-weight="bold" text-anchor="middle">{esc(text)}
      <animate attributeName="x" values="373;373;370;376;373" keyTimes="0;0.74;0.77;0.80;1" dur="2.2s" repeatCount="indefinite"/>
    </text>
    <text x="377" y="31" fill="#FF0054" opacity="0.45" font-family="{FONT_GLITCH}" font-size="21.5" font-weight="bold" text-anchor="middle">{esc(text)}
      <animate attributeName="x" values="377;377;380;374;377" keyTimes="0;0.74;0.77;0.80;1" dur="2.2s" repeatCount="indefinite"/>
    </text>
    <text x="375" y="31" fill="#1E3A5F" font-family="{FONT_GLITCH}" font-size="21.5" font-weight="bold" text-anchor="middle">{esc(text)}</text>
  </g>"""


def build_comic_bubble(bx, by, bw, bh, tail_pts, lines, trigger_id, delay_s):
    """Dainty compact manga-grade speech bubble (19.5px font, sleek 2px ink outline)."""
    cx = bx + bw / 2.0
    cy = by + bh / 2.0
    lx = -bw / 2.0
    ty = -bh / 2.0
    rel_tail = " ".join(f"{px - cx:.1f},{py - cy:.1f}" for px, py in tail_pts)
    line_h = 26
    start_y = -((len(lines) - 1) * line_h) / 2.0 + 7
    tspans = "".join(
        f'<tspan x="0" y="{start_y + i * line_h:.1f}">{esc(line)}</tspan>'
        for i, line in enumerate(lines)
    )
    return f"""
      <g transform="translate({cx:.1f},{cy:.1f})">
        <g opacity="0">
          <animate attributeName="opacity" from="0" to="1" dur="0.28s" begin="{trigger_id}.click+{delay_s:.2f}s" fill="freeze"/>
          <animateTransform attributeName="transform" type="scale" from="0.85" to="1" dur="0.32s" begin="{trigger_id}.click+{delay_s:.2f}s" fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1" keyTimes="0;1"/>
          <rect x="{lx + 3:.1f}" y="{ty + 3:.1f}" width="{bw}" height="{bh}" rx="18" fill="#1E3A5F" opacity="0.13"/>
          <polygon points="{rel_tail}" fill="#FFFFFF" fill-opacity="0.96" stroke="#1E3A5F" stroke-width="2" stroke-linejoin="round"/>
          <rect x="{lx:.1f}" y="{ty:.1f}" width="{bw}" height="{bh}" rx="18" fill="#FFFFFF" fill-opacity="0.96" stroke="#1E3A5F" stroke-width="2"/>
          <rect x="{lx + 5:.1f}" y="{ty + 5:.1f}" width="{bw - 10}" height="{bh - 10}" rx="13" fill="#FFFFFF"/>
          <text font-family="{FONT_BUBBLE}" font-size="19.5" font-weight="bold" fill="#1E3A5F" text-anchor="middle">{tspans}</text>
        </g>
      </g>"""


def build_interactive_scene(n, y, bubbles_spec, include_whale_egg=False, single_bubble=False, is_stamp_scene=False):
    """6-layer Z-index interactive Glitch scene (750 x 560) using cinema-grade RGB-split Glitch GIFs for A & crisp PNGs for B."""
    hit_id = f"hitScene{n}"
    slit_id = f"glitch-slits-{((n - 1) % 4) + 1}"
    img_a = f"./images/{n}A.png" if is_stamp_scene else f"./images/_glitch_gif/{n}A_glitch.gif"
    img_b = f"./images/{n}B.png"

    bubbles_html = ""
    if is_stamp_scene:
        # Scene 9 (AI/Watercolor Stamp): zero extra bubbles covering the gorgeous stamped journal!
        bubbles_html = ""
    elif single_bubble and bubbles_spec:
        # Scenes 6-8 (Tips): ONLY 1 dainty corner bubble positioned in open negative space!
        if n == 7:
            # Top-right sunlit wall above 蓝鲸灵 (zero overlap with student's head on left)
            bubbles_html = build_comic_bubble(
                474, 24, 248, 68,
                [(570, 88), (594, 88), (566, 110)],
                bubbles_spec[0], hit_id, 0.32
            )
        else:
            # Top-left window/chalkboard negative space
            bubbles_html = build_comic_bubble(
                22, 24, 238, 68,
                [(96, 88), (120, 88), (88, 110)],
                bubbles_spec[0], hit_id, 0.32
            )
    elif bubbles_spec:
        b1 = build_comic_bubble(26, 26, 244, 70, [(90, 92), (114, 92), (82, 114)], bubbles_spec[0], hit_id, 0.35)
        b2 = build_comic_bubble(476, 134, 248, 70, [(522, 200), (546, 200), (506, 222)], bubbles_spec[1], hit_id, 0.45)
        b3 = build_comic_bubble(30, 434, 248, 70, [(188, 438), (212, 438), (222, 416)], bubbles_spec[2], hit_id, 0.55)
        bubbles_html = f"{b1}\n{b2}\n{b3}"

    whale_egg_layer = ""
    if include_whale_egg:
        whale_egg_layer = f"""
    <!-- ACT 1 EXCLUSIVE HIDDEN EASTER EGG: Official 蓝鲸灵 -->
    <g id="whale-egg-group">
      <g>
        <animate attributeName="opacity" from="1" to="0" dur="0.25s" begin="hitWhaleEgg.click" fill="freeze"/>
        <rect x="526" y="332" width="160" height="184" rx="18" fill="none" stroke="#00F5D4" stroke-width="2.6" stroke-dasharray="8 5">
          <animate attributeName="opacity" values="0.25;0.95;0.25;0.85;0.25" keyTimes="0;0.42;0.5;0.62;1" dur="1.8s" repeatCount="indefinite"/>
        </rect>
        <rect x="544" y="314" width="124" height="28" rx="14" fill="#1E3A5F" stroke="#00F5D4" stroke-width="1.6"/>
        <text x="606" y="333" fill="#00F5D4" font-family="{FONT_GLITCH}" font-size="15" font-weight="bold" text-anchor="middle">⚡ 异常信号</text>
      </g>
      <circle cx="606" cy="422" r="14" fill="#FFF3CD" opacity="0">
        <animate attributeName="opacity" values="0;0.95;0" keyTimes="0;0.3;1" dur="0.55s" begin="hitWhaleEgg.click" fill="freeze"/>
        <animate attributeName="r" from="14" to="110" dur="0.55s" begin="hitWhaleEgg.click" fill="freeze"/>
      </circle>
      <g opacity="0">
        <animate attributeName="opacity" from="0" to="1" dur="0.4s" begin="hitWhaleEgg.click+0.12s" fill="freeze"/>
        <g>
          <animateTransform attributeName="transform" type="translate" values="0 0; 0 -10; 0 0" dur="2.4s" repeatCount="indefinite"/>
          <ellipse cx="606" cy="272" rx="80" ry="84" fill="#00F5D4" opacity="0.18"/>
          <image href="./images/whale-fairy.png" xlink:href="./images/whale-fairy.png" x="526" y="186" width="160" height="174" preserveAspectRatio="xMidYMid meet"/>
          <path d="M 526 218 L 529 226 L 537 229 L 529 232 L 526 240 L 523 232 L 515 229 L 523 226 Z" fill="#F4A261"/>
          <path d="M 678 206 L 680 212 L 686 214 L 680 216 L 678 222 L 676 216 L 670 214 L 676 212 Z" fill="#00F5D4"/>
        </g>
        <g transform="translate(384, 152)">
          <rect x="-136" y="-44" width="272" height="88" rx="18" fill="#1E3A5F" opacity="0.14" transform="translate(3,3)"/>
          <polygon points="118,18 136,30 156,50" fill="#FFF9EE" stroke="#2A9D8F" stroke-width="2.2" stroke-linejoin="round"/>
          <rect x="-136" y="-44" width="272" height="88" rx="18" fill="#FFF9EE" stroke="#2A9D8F" stroke-width="2.2"/>
          <rect x="-131" y="-39" width="262" height="78" rx="14" fill="#FFF9EE"/>
          <text font-family="{FONT_BUBBLE}" font-size="18.5" font-weight="bold" fill="#1E3A5F" text-anchor="middle">
            <tspan x="0" y="-15">“呜哇，被你发现啦！</tspan>
            <tspan x="0" y="9">最后两天，蓝鲸灵陪你把</tspan>
            <tspan x="0" y="33">106 频道守得稳稳的～”</tspan>
          </text>
        </g>
      </g>
      <rect id="hitWhaleEgg" x="524" y="314" width="164" height="204" fill="#000000" fill-opacity="0.001" pointer-events="all" style="cursor:pointer;"/>
    </g>"""

    # For stamp scene 9, use warm golden radial burst centered on the 9A/9B circular seal (376, 301)
    if is_stamp_scene:
        flash_layer = f"""
      <circle cx="376" cy="301" r="24" fill="#FFF3CD" opacity="0">
        <animate attributeName="opacity" values="0;0.9;0" keyTimes="0;0.3;1" dur="0.55s" begin="{hit_id}.click" fill="freeze"/>
        <animate attributeName="r" from="24" to="220" dur="0.55s" begin="{hit_id}.click" fill="freeze"/>
      </circle>"""
        b_motion = f'<animateTransform attributeName="transform" type="scale" from="1.03" to="1" dur="0.35s" begin="{hit_id}.click+0.12s" fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1" keyTimes="0;1"/>'
    else:
        err_map = {1: "ERR_01 · RENDER_DESYNC", 2: "ERR_02 · SIGNAL_TEAR", 3: "ERR_03 · LAYER_CLASH", 4: "ERR_04 · DOOR_SYNC", 6: "ERR_06 · AUDIO_GLITCH", 7: "ERR_07 · FOCUS_DESYNC", 8: "ERR_08 · DRAFT_STALL"}
        err_label = err_map.get(n, "ERR · RENDER_DESYNC")
        flash_layer = f"""
      <g opacity="0">
        <animate attributeName="opacity" values="0;0;0.92;0.2;0.95;0;0.85;0" keyTimes="0;0.68;0.71;0.74;0.78;0.85;0.90;1" dur="2.16s" repeatCount="indefinite"/>
        <animate attributeName="display" to="none" dur="0.01s" begin="{hit_id}.click" fill="freeze"/>
        <rect x="518" y="20" width="206" height="28" rx="6" fill="#0D1B2A" fill-opacity="0.82" stroke="#00F5D4" stroke-width="1.4"/>
        <circle cx="534" cy="34" r="4" fill="#FF0054"/>
        <text x="546" y="39" fill="#00F5D4" font-family="{FONT_GLITCH}" font-size="13.5" font-weight="bold">{err_label}</text>
      </g>
      <g opacity="0">
        <animate attributeName="opacity" values="0;0.95;0.25;0.9;0.15;0" keyTimes="0;0.18;0.36;0.56;0.78;1" dur="0.38s" begin="{hit_id}.click" fill="freeze"/>
        <rect x="0" y="0" width="750" height="560" fill="#E0FFFF" opacity="0.52"/>
        <rect x="0" y="76" width="750" height="26" fill="#00F5D4" opacity="0.82"/>
        <rect x="0" y="198" width="750" height="38" fill="#FF0054" opacity="0.72"/>
        <rect x="0" y="328" width="750" height="22" fill="#00F5D4" opacity="0.85"/>
        <rect x="0" y="446" width="750" height="32" fill="#FF0054" opacity="0.70"/>
      </g>"""
        b_motion = f'<animateTransform attributeName="transform" type="translate" values="0 0; -16 0; 14 0; -8 0; 0 0" keyTimes="0;0.25;0.5;0.75;1" dur="0.34s" begin="{hit_id}.click+0.12s" fill="freeze"/>'

    return f"""
  <!-- ==================== SCENE {n} (#scene-{n}, y={y}, 750x560) ==================== -->
  <g id="scene-{n}" transform="translate(0,{y})">
    <g mask="url(#vignette-560)">
      <g>
        {b_motion}
        <image id="img-{n}B" href="{img_b}" xlink:href="{img_b}" x="0" y="0" width="750" height="560" preserveAspectRatio="xMidYMid slice"/>
      </g>
    </g>

    <g id="bubbles-{n}">
      {bubbles_html}
    </g>

    <g mask="url(#vignette-560)">
      <g id="layer-{n}A">
        <animateTransform attributeName="transform" type="translate" values="0 0; -20 0; 22 0; -8 0; 0 0" keyTimes="0;0.3;0.6;0.85;1" dur="0.18s" begin="{hit_id}.click" fill="freeze"/>
        <animate attributeName="opacity" from="1" to="0" dur="0.25s" begin="{hit_id}.click+0.15s" fill="freeze"/>
        <image id="img-{n}A" href="{img_a}" xlink:href="{img_a}" x="0" y="0" width="750" height="560" preserveAspectRatio="xMidYMid slice"/>
      </g>
    </g>

    <g mask="url(#vignette-560)">
      <g>
        <animate attributeName="opacity" from="1" to="0" dur="0.12s" begin="{hit_id}.click+0.16s" fill="freeze"/>
        <g clip-path="url(#{slit_id})" filter="url(#rgb-split)" opacity="0">
          <animate attributeName="opacity" values="0;0;0.95;0.15;0.9;0;0.85;0" keyTimes="0;0.72;0.74;0.76;0.78;0.88;0.90;1" dur="2.2s" repeatCount="indefinite"/>
          <animateTransform attributeName="transform" type="translate" values="0 0;0 0;-14 0;16 0;-8 0;0 0;12 0;0 0" keyTimes="0;0.72;0.74;0.76;0.78;0.88;0.90;1" dur="2.2s" repeatCount="indefinite"/>
          <image href="{img_b}" xlink:href="{img_b}" x="0" y="0" width="750" height="560" preserveAspectRatio="xMidYMid slice"/>
        </g>
        <g opacity="0">
          <animate attributeName="opacity" values="0;0;0.85;0;0.7;0;0.65;0" keyTimes="0;0.72;0.74;0.76;0.78;0.88;0.90;1" dur="2.2s" repeatCount="indefinite"/>
          <rect x="0" y="114" width="750" height="4" fill="#00F5D4"/>
          <rect x="0" y="294" width="750" height="5" fill="#FF0054"/>
          <rect x="0" y="422" width="750" height="3" fill="#00F5D4"/>
        </g>
      </g>
      {flash_layer}
    </g>

    <rect id="{hit_id}" x="0" y="0" width="750" height="560" fill="#000000" fill-opacity="0.001" pointer-events="all" style="cursor:pointer;">
      <set attributeName="display" to="none" begin="{hit_id}.click+0.2s" fill="freeze"/>
    </rect>
    {whale_egg_layer}
  </g>"""


def build_tip_caption_card(y, badge, accent, bg_col, border_col, title, before_hint, after_lines, trigger_id):
    """Clean editorial tip card right beneath Scenes 6/7/8 with balanced padding and crisp divider."""
    line_step = 40
    start_y = 118
    after_tspans = "".join(
        f'<tspan x="80" y="{start_y + i * line_step}">{esc(line)}</tspan>'
        for i, line in enumerate(after_lines)
    )
    last_y = start_y + (len(after_lines) - 1) * line_step
    rect_h = last_y + 42
    card_h = rect_h + 10
    hint_y = 84 + (rect_h - 84) / 2.0 + 7
    svg = f"""
  <!-- Dynamic Interactive Tip Card linked to #{trigger_id} (y={y}, h={card_h}) -->
  <g transform="translate(0,{y})">
    <rect x="44" y="6" width="662" height="{rect_h}" rx="22" fill="#1E3A5F" opacity="0.05"/>
    <rect x="44" y="0" width="662" height="{rect_h}" rx="22" fill="{bg_col}" stroke="{border_col}" stroke-width="1.8"/>
    <rect x="76" y="24" width="218" height="34" rx="17" fill="#FFFFFF" stroke="{accent}" stroke-width="1.6"/>
    <text x="185" y="47" fill="{accent}" font-family="{FONT_BUBBLE}" font-size="18.5" font-weight="bold" text-anchor="middle">{esc(badge)}</text>
    <text x="312" y="49" fill="#1E3A5F" font-family="{FONT_BUBBLE}" font-size="22.5" font-weight="bold">{esc(title)}</text>
    <line x1="76" y1="74" x2="674" y2="74" stroke="{border_col}" stroke-width="1.2" opacity="0.85"/>
    <!-- State A (Before clicking the scene above) -->
    <g opacity="1">
      <animate attributeName="opacity" from="1" to="0" dur="0.25s" begin="{trigger_id}.click+0.12s" fill="freeze"/>
      <text x="375" y="{hint_y:.0f}" fill="#5C6F84" font-family="{FONT_NARRATIVE}" font-size="25" text-anchor="middle">{esc(before_hint)}</text>
    </g>
    <!-- State B (Revealed simultaneously when clicking the scene above!) -->
    <g opacity="0">
      <animate attributeName="opacity" from="0" to="1" dur="0.35s" begin="{trigger_id}.click+0.25s" fill="freeze"/>
      <text font-family="{FONT_NARRATIVE}" font-size="26.5" letter-spacing="1" fill="#1E3A5F">{after_tspans}</text>
    </g>
  </g>"""
    return svg, card_h


def _build_editorial_card(y, badge_text, badge_bg, badge_fg, card_bg, card_border, accent_color, lines, motif_svg):
    """Unified magazine-editorial stationery card with guaranteed symmetrical margins and zero border clipping."""
    start_y = 136
    cur_y = start_y
    tspan_parts = []
    for text, dy in lines:
        cur_y += dy
        tspan_parts.append(f'<tspan x="88" y="{cur_y}">{esc(text)}</tspan>')
    tspans = "".join(tspan_parts)
    rect_h = cur_y + 56
    card_h = rect_h + 12
    svg = f"""
  <g transform="translate(0,{y})">
    <rect x="44" y="6" width="662" height="{rect_h}" rx="24" fill="#1E3A5F" opacity="0.045"/>
    <rect x="44" y="0" width="662" height="{rect_h}" rx="24" fill="{card_bg}" stroke="{card_border}" stroke-width="1.8"/>
    <rect x="86" y="32" width="214" height="34" rx="17" fill="{badge_bg}"/>
    <text x="193" y="55" fill="{badge_fg}" font-family="{FONT_BUBBLE}" font-size="17.5" font-weight="bold" letter-spacing="1.2" text-anchor="middle">{esc(badge_text)}</text>
    <line x1="88" y1="84" x2="486" y2="84" stroke="{card_border}" stroke-width="1.4" stroke-dasharray="5 5"/>
    {motif_svg}
    <text font-family="{FONT_NARRATIVE}" font-size="30.5" letter-spacing="1.3" fill="#2B2D42" text-anchor="start">{tspans}</text>
    <g transform="translate(616,{rect_h - 26})" opacity="0.5">
      <circle cx="0" cy="0" r="3.2" fill="{accent_color}"/>
      <circle cx="15" cy="0" r="3.2" fill="{accent_color}" opacity="0.65"/>
      <circle cx="30" cy="0" r="3.2" fill="{accent_color}" opacity="0.35"/>
    </g>
  </g>"""
    return svg, card_h


def build_transition_1_2(y):
    lines = [
        ("是某个寻常傍晚，", 0),
        ("靠窗那排总空着的座位，", 52),
        ("不知何时坐满了人；", 52),
        ("还是清晨推开阳台门，", 74),
        ("听见楼下林荫道边，", 52),
        ("飘来一阵压低声音的早读？", 52),
    ]
    motif = f"""
    <g transform="translate(550,36)" opacity="0.9">
      <path d="M 0 22 Q 22 -4 52 12 Q 28 36 0 22 Z" fill="#2A9D8F" stroke="#1E3A5F" stroke-width="1.8"/>
      <path d="M 4 21 Q 26 15 46 13" fill="none" stroke="#FAF8F5" stroke-width="1.4"/>
      <path d="M 52 62 Q 78 44 98 68 Q 70 84 52 62 Z" fill="#52B788" stroke="#1E3A5F" stroke-width="1.8"/>
      <path d="M 56 63 Q 74 62 92 67" fill="none" stroke="#FAF8F5" stroke-width="1.3"/>
      <text x="72" y="26" fill="#E07A5F" font-family="{FONT_BUBBLE}" font-size="30" font-weight="bold">♪</text>
      <text x="16" y="96" fill="#1E3A5F" opacity="0.46" font-family="{FONT_BUBBLE}" font-size="22">♫</text>
    </g>"""
    return _build_editorial_card(
        y, "01 · 傍晚与早读", "#EAF6F3", "#2A9D8F", "#FFFFFF", "#E6DED0", "#2A9D8F", lines, motif
    )


def build_transition_2_3(y):
    lines = [
        ("又或者，不需要看别人。", 0),
        ("只是晚风吹过教学楼，", 52),
        ("你低头看了一眼手机日历——", 52),
        ("指尖在画了圈的周六停顿两秒，", 52),
        ("心里轻轻“咯噔”一下。", 52),
        ("长难句卡壳时的叹气、", 74),
        ("漏听转折时的懊恼，还有打印店里，", 52),
        ("那张还带着碳粉温热的准考证，", 52),
        ("都在提醒你：", 52),
        ("这一天，真的走到眼前了。", 52),
    ]
    motif = f"""
    <g transform="translate(578,34)">
      <rect x="3" y="4" width="76" height="82" rx="12" fill="#1E3A5F" opacity="0.1"/>
      <rect x="0" y="0" width="76" height="82" rx="12" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="2.2"/>
      <rect x="0" y="0" width="76" height="25" rx="9" fill="#E07A5F" stroke="#1E3A5F" stroke-width="1.8"/>
      <text x="38" y="18" fill="#FFFFFF" font-family="{FONT_GLITCH}" font-size="14" font-weight="bold" text-anchor="middle">DEC</text>
      <circle cx="38" cy="54" r="20" fill="none" stroke="#E07A5F" stroke-width="2.4" stroke-dasharray="4 2"/>
      <text x="38" y="61" fill="#1E3A5F" font-family="{FONT_BUBBLE}" font-size="18.5" font-weight="bold" text-anchor="middle">周六</text>
      <text x="-8" y="124" fill="#2A9D8F" opacity="0.72" font-family="{FONT_BUBBLE}" font-size="19" transform="rotate(-9 -8 124)">however</text>
      <text x="0" y="162" fill="#E07A5F" opacity="0.68" font-family="{FONT_BUBBLE}" font-size="19" transform="rotate(7 0 162)">although</text>
    </g>"""
    return _build_editorial_card(
        y, "02 · 划圈的周六", "#FCECE6", "#E07A5F", "#FFFBF7", "#ECDAD0", "#E07A5F", lines, motif
    )


def build_transition_3_4(y):
    lines = [
        ("考前最后一晚，", 0),
        ("校园反而静了下来。", 52),
        ("走廊尽头调频 106 终于清晰，", 52),
        ("透明袋里三证与新电池排得整整齐齐。", 52),
        ("没有谁是真正“万无一失”上场的，", 74),
        ("但那些没有声张的早起与晚归、", 52),
        ("划掉又重写的草稿，", 52),
        ("早就悄悄把散落的碎片，", 52),
        ("拼成了此刻托住你的底气。", 52),
    ]
    motif = f"""
    <g transform="translate(538,32)">
      <path d="M 0 32 Q 15 10 30 32 T 60 32 T 90 32 T 120 32" fill="none" stroke="#2A9D8F" stroke-width="2.8" stroke-linecap="round"/>
      <path d="M 10 48 Q 23 34 36 48 T 62 48 T 88 48 T 114 48" fill="none" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5 4" opacity="0.45"/>
      <rect x="8" y="64" width="110" height="34" rx="17" fill="#FFF3CD" stroke="#1E3A5F" stroke-width="2"/>
      <text x="63" y="87" fill="#1E3A5F" font-family="{FONT_GLITCH}" font-size="17.5" font-weight="bold" text-anchor="middle">FM 106.0</text>
    </g>"""
    return _build_editorial_card(
        y, "03 · 最后一晚", "#E4EEF5", "#1E3A5F", "#F8FCFB", "#D6E6E3", "#1E3A5F", lines, motif
    )


def build_finale_blessing(y):
    height = 290
    svg = f"""
  <g transform="translate(0,{y})">
    <text x="375" y="46" font-family="{FONT_NARRATIVE}" font-size="32" letter-spacing="1.5" fill="#2B2D42" text-anchor="middle">把所有喧嚣都留在走廊的风里吧。</text>
    <text x="375" y="112" font-family="{FONT_NARRATIVE}" font-size="38" font-weight="bold" letter-spacing="2.2" fill="#1E3A5F" text-anchor="middle">纸笔就位，风已起势，</text>
    <path d="M 176 128 Q 200 118 224 128 T 272 128 T 320 128 T 368 128 T 416 128 T 464 128 T 512 128 T 566 128" fill="none" stroke="#E07A5F" stroke-width="3.6" stroke-linecap="round"/>
    <text x="375" y="178" font-family="{FONT_NARRATIVE}" font-size="31" letter-spacing="1.2" fill="#2B2D42" text-anchor="middle">接下来的两个多小时，只管稳稳落下每一笔。</text>
    <text x="375" y="252" font-family="{FONT_NARRATIVE}" font-size="30" font-weight="bold" letter-spacing="1" fill="#E07A5F" text-anchor="middle">周六顺利，集美大学轮机工程学院祝你一次通关！</text>
  </g>"""
    return svg, height


def build_act5_clean_bagcheck(y):
    """Decluttered Act 5.1 (#scene-5, 750x1020): Let the full watercolor 5A.png breathe (85%+ unobstructed!).
    ONLY 1 dainty top bubble + 3 sleek translucent left pills aligned to the real pouch/card/headphones."""
    bag_items = [
        ("hitBag2", 386, "考试文具包",
         ["“2B铅笔削好啦，两支黑色", "签字笔和橡皮都在袋里！”"]),
        ("hitBag1", 572, "证件三件套",
         ["“准考证多印一份分开放，", "身份证和学生证也齐啦！”"]),
        ("hitBag3", 756, "耳机 + 106试音",
         ["“调频 106 频道清晰无杂音，", "备用五号电池也塞好咯！”"]),
    ]

    bag_pills_svg = []
    whale_bubbles_svg = []
    all_bag_clicks = "; ".join(f"{b[0]}.click" for b in bag_items)

    whale_bubbles_svg.append(f"""
      <g opacity="1">
        <set attributeName="opacity" to="0" begin="{all_bag_clicks}" fill="freeze"/>
        <rect x="132" y="26" width="446" height="74" rx="18" fill="#1E3A5F" opacity="0.09" transform="translate(3,3)"/>
        <polygon points="484,96 512,96 530,136" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="2" stroke-linejoin="round"/>
        <rect x="132" y="26" width="446" height="74" rx="18" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="2"/>
        <rect x="137" y="31" width="436" height="64" rx="13" fill="#FFFFFF"/>
        <text x="355" y="59" font-family="{FONT_BUBBLE}" font-size="19.5" font-weight="bold" fill="#1E3A5F" text-anchor="middle">“考前手账打开啦！轻触左侧三件装备装袋，</text>
        <text x="355" y="85" font-family="{FONT_BUBBLE}" font-size="19.5" font-weight="bold" fill="#2A9D8F" text-anchor="middle">再往下滑，点开蓝鲸灵的三大考场锦囊～”</text>
      </g>""")

    for bid, py, label, msg_lines in bag_items:
        other_clicks = "; ".join(f"{b[0]}.click" for b in bag_items if b[0] != bid)
        bag_pills_svg.append(f"""
      <g>
        <rect x="26" y="{py - 24}" width="212" height="52" rx="26" fill="#FFFFFF" fill-opacity="0.88" stroke="#1E3A5F" stroke-width="2"/>
        <text x="132" y="{py + 9}" font-family="{FONT_BUBBLE}" font-size="21" font-weight="bold" fill="#1E3A5F" text-anchor="middle">{esc(label)}</text>
        <g transform="translate(232,{py - 18})">
          <g opacity="0">
            <animate attributeName="opacity" from="0" to="1" dur="0.22s" begin="{bid}.click" fill="freeze"/>
            <animateTransform attributeName="transform" type="scale" from="1.35" to="1" dur="0.28s" begin="{bid}.click" fill="freeze"/>
            <g transform="rotate(-10)">
              <rect x="-46" y="-15" width="92" height="30" rx="15" fill="#E07A5F"/>
              <text x="0" y="7" fill="#FFFFFF" font-family="{FONT_BUBBLE}" font-size="17" font-weight="bold" text-anchor="middle">✓ 已就位</text>
            </g>
          </g>
        </g>
        <rect id="{bid}" x="20" y="{py - 30}" width="244" height="66" fill="#000000" fill-opacity="0.001" pointer-events="all" style="cursor:pointer;"/>
      </g>""")

        whale_bubbles_svg.append(f"""
      <g opacity="0">
        <set attributeName="opacity" to="1" begin="{bid}.click" fill="freeze"/>
        <set attributeName="opacity" to="0" begin="{other_clicks}" fill="freeze"/>
        <rect x="132" y="26" width="446" height="74" rx="18" fill="#1E3A5F" opacity="0.1" transform="translate(3,3)"/>
        <polygon points="484,96 512,96 530,136" fill="#FFF9EE" stroke="#E07A5F" stroke-width="2" stroke-linejoin="round"/>
        <rect x="132" y="26" width="446" height="74" rx="18" fill="#FFF9EE" stroke="#E07A5F" stroke-width="2"/>
        <rect x="137" y="31" width="436" height="64" rx="13" fill="#FFF9EE"/>
        <text x="355" y="59" font-family="{FONT_BUBBLE}" font-size="20" font-weight="bold" fill="#1E3A5F" text-anchor="middle">{esc(msg_lines[0])}</text>
        <text x="355" y="85" font-family="{FONT_BUBBLE}" font-size="20" font-weight="bold" fill="#E07A5F" text-anchor="middle">{esc(msg_lines[1])}</text>
      </g>""")

    h = 1020
    svg = f"""
  <!-- ==================== ACT 5.1: CLEAN UNOBSTRUCTED BAG-CHECK (#scene-5, y={y}, 750x{h}) ==================== -->
  <g id="scene-5" transform="translate(0,{y})">
    <g mask="url(#vignette-1000)">
      <image id="img-5A" href="./images/5A.png" xlink:href="./images/5A.png" x="0" y="24" width="750" height="980" preserveAspectRatio="xMidYMid slice"/>
    </g>
    <g id="act5-whale-bubbles">
      {"".join(whale_bubbles_svg)}
    </g>
    <g id="act5-bag-check">
      <rect x="26" y="230" width="212" height="36" rx="18" fill="#1E3A5F" fill-opacity="0.88"/>
      <text x="132" y="255" font-family="{FONT_BUBBLE}" font-size="18.5" font-weight="bold" fill="#FFF3CD" text-anchor="middle">👇 点击逐项装袋核对</text>
      {"".join(bag_pills_svg)}
    </g>
  </g>"""
    return svg, h


def build_redline_section(y):
    """Spacious standalone Exam-Day Redline & Warm Tips Card with balanced top & bottom breathing room."""
    h = 282
    svg = f"""
  <g transform="translate(0,{y})">
    <rect x="44" y="6" width="662" height="96" rx="18" fill="#1E3A5F" opacity="0.04"/>
    <rect x="44" y="0" width="662" height="96" rx="18" fill="#FFF4F2" stroke="#F0B5AA" stroke-width="2"/>
    <text x="375" y="40" font-family="{FONT_BUBBLE}" font-size="23" font-weight="bold" fill="#C93B2B" text-anchor="middle">⏰ 时间红线：四级 9:00 开考（8:45 停入）</text>
    <text x="375" y="76" font-family="{FONT_BUBBLE}" font-size="23" font-weight="bold" fill="#C93B2B" text-anchor="middle">六级 15:00 开考（14:45 停入）</text>

    <rect x="44" y="118" width="662" height="156" rx="18" fill="#F2F9F7" stroke="#BCE0D8" stroke-width="2"/>
    <text font-family="{FONT_NARRATIVE}" font-size="24.5" fill="#1E3A5F">
      <tspan x="74" y="162">🧥 贴心提醒：建议提前半小时到教学楼外定定神；</tspan>
      <tspan x="74" y="202">教室坐久手凉，穿保暖且手腕利落的外套；</tspan>
      <tspan x="74" y="242">下午考六级午饭七八分饱、少喝利尿饮料更清醒～</tspan>
    </text>
  </g>"""
    return svg, h


def build_wechat_svg():
    y_title = 26
    y_cap1 = 182
    y_s1 = y_cap1 + 50 + 16

    y_t12 = y_s1 + 560 + 28
    t12_svg, h_t12 = build_transition_1_2(y_t12)

    y_cap2 = y_t12 + h_t12 + 36
    y_s2 = y_cap2 + 50 + 16

    y_t23 = y_s2 + 560 + 28
    t23_svg, h_t23 = build_transition_2_3(y_t23)

    y_cap3 = y_t23 + h_t23 + 36
    y_s3 = y_cap3 + 50 + 16

    y_t34 = y_s3 + 560 + 28
    t34_svg, h_t34 = build_transition_3_4(y_t34)

    y_cap4 = y_t34 + h_t34 + 36
    y_s4 = y_cap4 + 50 + 16

    y_finale = y_s4 + 560 + 32
    finale_svg, h_finale = build_finale_blessing(y_finale)

    # Act 5.1: Clean unobstructed Bag Check on 5A.png
    y_s5 = y_finale + h_finale + 34
    s5_svg, h_s5 = build_act5_clean_bagcheck(y_s5)

    # Act 5.2 (Scene 6): Listening Glitch Scene + Dynamic Tip Card
    y_cap6 = y_s5 + h_s5 + 24
    y_s6 = y_cap6 + 50 + 16
    y_tip6 = y_s6 + 560 + 18
    tip6_svg, h_tip6 = build_tip_caption_card(
        y_tip6, "🎧 锦囊 01 · 听力", "#2A9D8F", "#FFFFFF", "#DCECE8",
        "放太快漏听一句怎么办？",
        "👆 点击上方波动画面，解锁蓝鲸灵听力节拍锦囊",
        [
            "趁试音先圈选项里的名词和动词；漏听一句",
            "立刻凭第一直觉选，眼神马上去看下一题，",
            "听完一题顺手涂卡，千万别回头！"
        ],
        "hitScene6"
    )

    # Act 5.3 (Scene 7): Reading Glitch Scene + Dynamic Tip Card
    y_cap7 = y_tip6 + h_tip6 + 38
    y_s7 = y_cap7 + 50 + 16
    y_tip7 = y_s7 + 560 + 18
    tip7_svg, h_tip7 = build_tip_caption_card(
        y_tip7, "📖 锦囊 02 · 阅读", "#E07A5F", "#FFFDFB", "#F0DFD6",
        "二选一纠结超一分钟？",
        "👆 点击上方波动画面，解锁蓝鲸灵阅读排雷视角",
        [
            "优先拿下分值高的仔细阅读；二选一纠结时，",
            "优先留意带 may / likely / partly / some",
            "的克制选项，避开 all / never / only 绝对词。"
        ],
        "hitScene7"
    )

    # Act 5.4 (Scene 8): Translation & Writing Glitch Scene + Dynamic Tip Card
    y_cap8 = y_tip7 + h_tip7 + 38
    y_s8 = y_cap8 + 50 + 16
    y_tip8 = y_s8 + 560 + 18
    tip8_svg, h_tip8 = build_tip_caption_card(
        y_tip8, "✍️ 锦囊 03 · 写译", "#D48A3B", "#FFFDF7", "#F2E4C8",
        "生僻词 / 作文卡壳？",
        "👆 点击上方波动画面，解锁蓝鲸灵破局思路",
        [
            "翻译遇到不会的中国特色词，拆开用基础英文",
            "把意思解释清楚；作文先用平实短句立稳结构，",
            "减少语法硬伤比硬憋长难句更划算。"
        ],
        "hitScene8"
    )

    # Act 5.5: Spacious Redline & Exam-Day Warm Tip Card
    y_redline = y_tip8 + h_tip8 + 38
    redline_svg, h_redline = build_redline_section(y_redline)

    # Act 5.6 (Scene 9): Authentic Watercolor-Textured Saturday Tailwind Stamp (9A -> 9B!)
    y_cap9 = y_redline + h_redline + 40
    y_s9 = y_cap9 + 50 + 16
    total_h = y_s9 + 560 + 28

    s1_svg = build_interactive_scene(1, y_s1, [
        ["“刚从万人食堂吃完过来，", "占到靠窗位了！”"],
        ["“这句听力连读", "又没听清…🤔”"],
        ["“还剩最后两天，", "再过一遍高频词！”"],
    ], include_whale_egg=True)
    s2_svg = build_interactive_scene(2, y_s2, [
        ["“这组固定搭配", "昨天刚做错过！”"],
        ["“早起二十分钟，", "脑子果然清醒好多”"],
        ["“声音放轻点，别吵醒", "一楼还在睡的室友哈哈”"],
    ])
    s3_svg = build_interactive_scene(3, y_s3, [
        ["“每个词都认识，", "连在一起怎么读不懂？”"],
        ["“电池刚换新的，", "调频 106 信号满格！”"],
        ["“准考证多打印了一张，", "分开放包里最稳妥”"],
    ])
    s4_svg = build_interactive_scene(4, y_s4, [
        ["“尚大楼这边早上的风", "好舒服，稳住了！”"],
        ["“106 频道试音好清楚，", "一点杂音都没有”"],
        ["“纸笔就位，", "按平时的节奏来！”"],
    ])
    s6_svg = build_interactive_scene(6, y_s6, [["“漏听别回头，", "眼神直奔下一题！”"]], single_bubble=True)
    s7_svg = build_interactive_scene(7, y_s7, [["“留意克制词，", "避开绝对词！”"]], single_bubble=True)
    s8_svg = build_interactive_scene(8, y_s8, [["“拆词用短句，", "结构稳就高分！”"]], single_bubble=True)
    s9_svg = build_interactive_scene(9, y_s9, [], is_stamp_scene=True)

    svg = f"""<svg id="wechat-svg" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 750 {total_h}" width="100%" style="display:block; max-width:750px; margin:0 auto; background-color:#FAF8F5;">
  <defs>
    <linearGradient id="vignette-grad-560" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="14%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="86%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <mask id="vignette-560" maskUnits="userSpaceOnUse" x="0" y="0" width="750" height="560">
      <rect x="0" y="0" width="750" height="560" fill="url(#vignette-grad-560)"/>
    </mask>

    <linearGradient id="vignette-grad-1000" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="9%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="91%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <mask id="vignette-1000" maskUnits="userSpaceOnUse" x="0" y="24" width="750" height="980">
      <rect x="0" y="24" width="750" height="980" fill="url(#vignette-grad-1000)"/>
    </mask>

    <filter id="rgb-split" x="-10%" y="-10%" width="120%" height="120%">
      <feColorMatrix in="SourceGraphic" type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0.35 0 0  0 0 0 1 0" result="magRaw"/>
      <feOffset in="magRaw" dx="-10" dy="0" result="magShift"/>
      <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0.96 0 0 0  0 0 0.84 0 0  0 0 0 1 0" result="cyanRaw"/>
      <feOffset in="cyanRaw" dx="10" dy="0" result="cyanShift"/>
      <feBlend in="magShift" in2="cyanShift" mode="screen" result="rgbPair"/>
      <feMerge>
        <feMergeNode in="rgbPair"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <clipPath id="glitch-slits-1">
      <rect x="0" y="102" width="750" height="24"/>
      <rect x="0" y="276" width="750" height="30"/>
      <rect x="0" y="418" width="750" height="20"/>
    </clipPath>
    <clipPath id="glitch-slits-2">
      <rect x="0" y="124" width="750" height="22"/>
      <rect x="0" y="260" width="750" height="28"/>
      <rect x="0" y="406" width="750" height="24"/>
    </clipPath>
    <clipPath id="glitch-slits-3">
      <rect x="0" y="96" width="750" height="26"/>
      <rect x="0" y="290" width="750" height="32"/>
      <rect x="0" y="432" width="750" height="18"/>
    </clipPath>
    <clipPath id="glitch-slits-4">
      <rect x="0" y="110" width="750" height="24"/>
      <rect x="0" y="272" width="750" height="30"/>
      <rect x="0" y="412" width="750" height="22"/>
    </clipPath>
  </defs>

  <rect x="0" y="0" width="750" height="{total_h}" fill="#FAF8F5"/>

  <g transform="translate(0,{y_title})">
    <path d="M 152 54 Q 290 44 596 56 Q 608 62 590 68 Q 300 60 146 66 Z" fill="#FFF3CD" opacity="0.88"/>
    <path d="M 56 118 Q 320 106 694 120 Q 704 126 684 132 Q 330 124 48 130 Z" fill="#E07A5F" opacity="0.18"/>
    <text x="375" y="58" font-family="{FONT_TITLE}" font-size="44" font-weight="normal" letter-spacing="3" fill="#1E3A5F" text-anchor="middle">你是从什么时候起，</text>
    <text x="375" y="120" font-family="{FONT_TITLE}" font-size="39" font-weight="normal" letter-spacing="2.2" fill="#1E3A5F" text-anchor="middle">发觉十二月的校园忽然变匆匆的？</text>
  </g>

  {build_glitch_capsule(y_cap1, "⚡ 检测到画面「渲染错误」，点一下查看十二月的自习室")}
  {s1_svg}
  {t12_svg}

  {build_glitch_capsule(y_cap2, "⚡ 晨间画面信号出现波动，点一下看看楼下林荫道")}
  {s2_svg}
  {t23_svg}

  {build_glitch_capsule(y_cap3, "⚡ 书桌图层发生重叠异常，点击揭开考前最后一晚的桌面")}
  {s3_svg}
  {t34_svg}

  {build_glitch_capsule(y_cap4, "⚡ 终章画面待渲染，点击推开周六清晨的考场门")}
  {s4_svg}
  {finale_svg}

  {s5_svg}

  {build_glitch_capsule(y_cap6, "⚡ 锦囊一信号波动：点击切换听力稳节奏场景")}
  {s6_svg}
  {tip6_svg}

  {build_glitch_capsule(y_cap7, "⚡ 锦囊二信号波动：点击切换阅读排雷场景")}
  {s7_svg}
  {tip7_svg}

  {build_glitch_capsule(y_cap8, "⚡ 锦囊三信号波动：点击切换写译破局场景")}
  {s8_svg}
  {tip8_svg}

  {redline_svg}

  {build_glitch_capsule(y_cap9, "✨ 终章仪式待盖印：点击画面和蓝鲸灵盖下周六顺风章")}
  {s9_svg}
</svg>
"""
    return svg, {"total_h": total_h}


def build_index_html(svg_code, meta):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>四六级进度 99%……前方校园出现「渲染错误」，点击切换顺风模式</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 148px 16px 64px;
      background: #E9ECEF;
      background-image: radial-gradient(#CFD6DF 1px, transparent 1px);
      background-size: 20px 20px;
      font-family: -apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif;
      color: #1E3A5F;
      display: flex;
      flex-direction: column;
      align-items: center;
    }}
    .toolbar {{
      position: fixed;
      top: 14px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 9999;
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      justify-content: center;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(12px);
      border: 1px solid #D5DCE4;
      box-shadow: 0 10px 28px rgba(30, 58, 95, 0.14);
      border-radius: 999px;
      padding: 8px 14px;
      max-width: calc(100vw - 24px);
    }}
    .brand {{ font-weight: 700; font-size: 13.5px; color: #1E3A5F; padding: 0 8px 0 4px; border-right: 1px solid #DCE3EB; white-space: nowrap; }}
    .seg {{ display: inline-flex; background: #EEF2F6; border-radius: 999px; padding: 3px; gap: 2px; }}
    .seg button {{ border: 0; background: transparent; color: #4A607A; font-size: 12.5px; font-weight: 600; padding: 6px 12px; border-radius: 999px; cursor: pointer; transition: all 0.18s ease; }}
    .seg button.active {{ background: #1E3A5F; color: #FFFFFF; box-shadow: 0 2px 6px rgba(30, 58, 95, 0.25); }}
    .btn {{ border: 0; border-radius: 999px; padding: 8px 15px; font-size: 12.5px; font-weight: 700; cursor: pointer; transition: transform 0.14s ease; white-space: nowrap; }}
    .btn:active {{ transform: scale(0.97); }}
    .btn-copy {{ background: linear-gradient(135deg, #2A9D8F, #1F7A6F); color: #FFFFFF; box-shadow: 0 4px 12px rgba(42, 157, 143, 0.32); }}
    .btn-reset {{ background: #FFF3CD; color: #1E3A5F; border: 1px solid #E8C77B; }}
    .btn-dl {{ background: #F4F6F9; color: #1E3A5F; border: 1px solid #CFD8E3; }}
    .status-pill {{ font-size: 11.5px; color: #2A9D8F; background: #E9F7F5; padding: 4px 10px; border-radius: 999px; font-weight: 600; }}
    .phone-frame {{ width: 375px; transition: width 0.25s cubic-bezier(0.22, 1, 0.36, 1); background: #162230; border-radius: 40px; padding: 12px; box-shadow: 0 26px 65px rgba(18, 36, 56, 0.28), inset 0 0 0 2px rgba(255,255,255,0.08); }}
    .phone-frame.w414 {{ width: 414px; }}
    .phone-screen {{ background: #FAF8F5; border-radius: 30px; overflow: hidden; border: 1px solid rgba(30, 58, 95, 0.12); }}
    .wx-header {{ background: #EDEDED; color: #191919; padding: 12px 16px 10px; display: flex; align-items: center; justify-content: space-between; font-size: 13px; font-weight: 600; border-bottom: 1px solid #DFDFDF; }}
    .wx-title-bar {{ background: #FAF8F5; padding: 16px 16px 14px; border-bottom: 1px solid rgba(30, 58, 95, 0.08); }}
    .wx-title-bar h1 {{ margin: 0; font-size: 18px; line-height: 1.45; color: #1E3A5F; }}
    #svg-stage {{ width: 100%; background: #FAF8F5; }}
    .toast {{ position: fixed; bottom: 28px; left: 50%; transform: translateX(-50%) translateY(20px); background: #1E3A5F; color: #FFFFFF; padding: 12px 22px; border-radius: 999px; font-size: 13.5px; font-weight: 600; box-shadow: 0 12px 30px rgba(30, 58, 95, 0.35); opacity: 0; pointer-events: none; transition: all 0.25s ease; z-index: 10000; }}
    .toast.show {{ opacity: 1; transform: translateX(-50%) translateY(0); }}
    .hint-bar {{ margin-top: 14px; font-size: 12px; color: #5C6F84; text-align: center; max-width: 560px; line-height: 1.7; }}
  </style>
</head>
<body>
  <div class="toolbar">
    <div class="brand">🐳 集美轮机九幕手绘互动长卷</div>
    <div class="seg" role="group" aria-label="手机视口切换">
      <button id="btn375" class="active" type="button">375px 标准屏</button>
      <button id="btn414" type="button">414px 大屏</button>
    </div>
    <button id="btnReset" class="btn btn-reset" type="button">↻ 重置全部互动</button>
    <button id="btnCopy" class="btn btn-copy" type="button">📋 一键复制微信纯 SVG 源码</button>
    <button id="btnDownload" class="btn btn-dl" type="button">💾 导出 .svg</button>
    <span class="status-pill">九幕全真图互动 · 750×{meta['total_h']}</span>
  </div>

  <div id="phoneFrame" class="phone-frame">
    <div class="phone-screen">
      <div class="wx-header">
        <span>‹ 返回</span>
        <span>集美大学轮机工程学院</span>
        <span>···</span>
      </div>
      <div class="wx-title-bar">
        <h1>四六级进度 99%……前方校园出现「渲染错误」，点击切换顺风模式</h1>
      </div>
      <div id="svg-stage">
{svg_code}
      </div>
    </div>
  </div>

  <div class="hint-bar">
    提示：共含 9 大互动场景（1-4 幕时空折叠 + 蓝鲸灵彩蛋 + 5A 清爽装袋 + 6-8 幕听力/阅读/写译三组波动锦囊 + 9A/9B 水彩手绘周六顺风章）。
  </div>

  <div id="toast" class="toast"></div>

  <script>
    (function () {{
      var stage = document.getElementById('svg-stage');
      var originalSvgMarkup = stage.innerHTML;
      var frame = document.getElementById('phoneFrame');
      var btn375 = document.getElementById('btn375');
      var btn414 = document.getElementById('btn414');
      var toast = document.getElementById('toast');
      var toastTimer = null;

      function showToast(msg) {{
        toast.textContent = msg;
        toast.classList.add('show');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(function () {{ toast.classList.remove('show'); }}, 2800);
      }}

      btn375.addEventListener('click', function () {{ frame.classList.remove('w414'); btn375.classList.add('active'); btn414.classList.remove('active'); }});
      btn414.addEventListener('click', function () {{ frame.classList.add('w414'); btn414.classList.add('active'); btn375.classList.remove('active'); }});
      document.getElementById('btnReset').addEventListener('click', function () {{ stage.innerHTML = originalSvgMarkup; showToast('已重置九幕全部交互状态，可重新点击体验'); }});
      document.getElementById('btnCopy').addEventListener('click', function () {{
        var svgEl = document.getElementById('wechat-svg');
        if (!svgEl) return;
        var raw = svgEl.outerHTML;
        if (navigator.clipboard && navigator.clipboard.writeText) {{
          navigator.clipboard.writeText(raw).then(function () {{ showToast('复制成功，可直接粘贴至微信公众号/秀米编辑器'); }}).catch(function () {{ fallbackCopy(raw); }});
        }} else {{ fallbackCopy(raw); }}
      }});
      function fallbackCopy(text) {{
        var ta = document.createElement('textarea');
        ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select(); document.execCommand('copy'); document.body.removeChild(ta);
        showToast('复制成功，可直接粘贴至微信公众号/秀米编辑器');
      }}
      document.getElementById('btnDownload').addEventListener('click', function () {{
        var svgEl = document.getElementById('wechat-svg');
        if (!svgEl) return;
        var blob = new Blob([svgEl.outerHTML], {{ type: 'image/svg+xml;charset=utf-8' }});
        var url = URL.createObjectURL(blob);
        var a = document.createElement('a');
        a.href = url; a.download = 'wechat-article.svg';
        document.body.appendChild(a); a.click(); document.body.removeChild(a);
        URL.revokeObjectURL(url);
        showToast('已导出纯净原生 wechat-article.svg');
      }});
    }})();
  </script>
</body>
</html>
"""


def main():
    svg_code, meta = build_wechat_svg()
    svg_path = os.path.join(DIR, "wechat-article.svg")
    html_path = os.path.join(DIR, "index.html")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_code)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(build_index_html(svg_code, meta))

    has_script = bool(re.search(r"<script\b", svg_code, re.I))
    has_onclick = bool(re.search(r"\bonclick\s*=", svg_code, re.I))
    smil_count = len(re.findall(r"<(?:animate|animateTransform|set)\b", svg_code))
    img_refs = sorted(set(re.findall(r'href="(\./images/[^"]+)"', svg_code)))
    missing = [r for r in img_refs if not os.path.exists(os.path.join(DIR, r.lstrip("./")))]
    hit_ids = re.findall(r'id="(hit[A-Za-z0-9]+)"', svg_code)

    print(f"Rebuilt: {svg_path} ({os.path.getsize(svg_path)/1024:.1f} KB) | viewBox=0 0 750 {meta['total_h']} | SMIL={smil_count}")
    print(f"Images ({len(img_refs)}): {img_refs} | missing={missing}")
    print(f"Hit rects ({len(hit_ids)}): {hit_ids}")
    assert not has_script and not has_onclick and not missing


if __name__ == "__main__":
    main()
