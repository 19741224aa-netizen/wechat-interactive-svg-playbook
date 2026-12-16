# -*- coding: utf-8 -*-
"""WeChat-safe inline SVG + SMIL interactive modules powered by AI-generated
transparent PNG stickers & architectural photo <image> layers."""
import os, base64
from PIL import Image
import io

BASE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(BASE, "assets")
RAW = os.path.join(A, "raw")
STK = os.path.join(A, "stickers")


def b64_file(path, mime="image/png"):
    data = base64.b64encode(open(path, "rb").read()).decode("ascii")
    return f"data:{mime};base64,{data}"


def b64_crop_jpg(path, tw, th, box_pct=None, quality=88):
    im = Image.open(path).convert("RGB")
    if box_pct:
        w, h = im.size
        im = im.crop((int(w * box_pct[0]), int(h * box_pct[1]), int(w * box_pct[2]), int(h * box_pct[3])))
    w, h = im.size
    s = max(tw / w, th / h)
    im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    x0, y0 = (im.width - tw) // 2, (im.height - th) // 2
    im = im.crop((x0, y0, x0 + tw, y0 + th))
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=quality)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


URI_DUSK = b64_crop_jpg(os.path.join(RAW, "img_02.jpg"), 654, 420)
URI_DAY = b64_crop_jpg(os.path.join(RAW, "img_08.jpg"), 654, 420)
URI_ARCH = b64_file(os.path.join(STK, "sticker_arch.png"))
URI_JOINT = b64_file(os.path.join(STK, "sticker_joint.png"))
URI_TALL = b64_file(os.path.join(STK, "sticker_tall.png"))
URI_ART = b64_file(os.path.join(STK, "sticker_art.png"))

SVG_MODULE_1 = f"""
<section style="margin: 0 auto; padding: 0; max-width: 100%; overflow: hidden; box-sizing: border-box; text-align: left; text-indent: 0; letter-spacing: 0;">
  <svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 375 410" width="100%" style="display: block; background: #F2F7EF; overflow: hidden;">
    <rect width="375" height="410" fill="#F2F7EF"/>
    <g pointer-events="none">
      <text x="187.5" y="28" font-size="10" fill="#5A7063" text-anchor="middle" letter-spacing="2" style="font-family: Courier New, Courier, Menlo, monospace;">SECTION 01 · DAY &amp; DUSK LIGHT</text>
      <text x="187.5" y="54" font-size="18.5" fill="#1B2E25" text-anchor="middle" letter-spacing="1" style="font-family: Source Han Serif CN, Noto Serif SC, Songti SC, STSong, serif; font-weight: 700;">实景交互：切换 27 米穹顶的昼夜天光</text>
      <line x1="48" y1="66" x2="327" y2="66" stroke="#C5D4C0" stroke-width="1" stroke-dasharray="3 4"/>
    </g>
    <g transform="translate(24, 80)">
      <rect x="0" y="0" width="327" height="248" rx="8" fill="#1B2E25"/>
      <!-- 底层实景：暮色下的园区 -->
      <image href="{URI_DUSK}" xlink:href="{URI_DUSK}" x="8" y="8" width="311" height="200" preserveAspectRatio="xMidYMid slice"/>
      <!-- 点击后淡入：白昼天光下的 27m 胶合木中庭 -->
      <g opacity="0" pointer-events="none">
        <animate attributeName="opacity" from="0" to="1" dur="0.95s" begin="click" fill="freeze" restart="never"/>
        <image href="{URI_DAY}" xlink:href="{URI_DAY}" x="8" y="8" width="311" height="200" preserveAspectRatio="xMidYMid slice"/>
        <rect x="206" y="16" width="105" height="20" rx="10" fill="#2F6F4E" stroke="#E9C46A" stroke-width="1"/>
        <text x="258.5" y="29.5" font-size="9.5" fill="#FFFDF8" text-anchor="middle" style="font-family: Courier New, Courier, Menlo, monospace; font-weight: 700;">DAYLIGHT · 天光模式</text>
      </g>
      <!-- 左侧 27M 标尺叠加 -->
      <g pointer-events="none">
        <line x1="22" y1="22" x2="22" y2="196" stroke="#E9C46A" stroke-width="1.2" stroke-dasharray="3 3"/>
        <line x1="18" y1="22" x2="28" y2="22" stroke="#E9C46A" stroke-width="1.5"/>
        <line x1="18" y1="196" x2="28" y2="196" stroke="#E9C46A" stroke-width="1.5"/>
        <rect x="30" y="14" width="36" height="16" rx="3" fill="#1B2E25" opacity="0.82"/>
        <text x="48" y="25.5" font-size="10" fill="#E9C46A" text-anchor="middle" style="font-family: Courier New, Courier, Menlo, monospace; font-weight: 700;">27M</text>
        <text x="163.5" y="232" font-size="11" fill="#DDE8D8" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">暮色玻璃塔楼 × 27米暖色胶合木中庭</text>
      </g>
      <!-- 触发按钮与透明热区 -->
      <g style="cursor: pointer;">
        <animate attributeName="opacity" from="1" to="0" dur="0.25s" begin="click" fill="freeze" restart="never"/>
        <set attributeName="visibility" to="hidden" begin="click + 0.26s"/>
        <set attributeName="pointer-events" to="none" begin="click"/>
        <rect x="78" y="156" width="171" height="36" rx="18" fill="none" stroke="#E9C46A" stroke-width="1.4">
          <animate attributeName="opacity" values="0.9;0.25;0.9" dur="1.4s" repeatCount="indefinite"/>
        </rect>
        <rect x="82" y="160" width="163" height="28" rx="14" fill="#E9C46A"/>
        <text x="163.5" y="178.5" font-size="11.5" fill="#1B2E25" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif; font-weight: 700;">点击 · 切换昼夜天光实景</text>
        <rect x="0" y="0" width="327" height="248" fill="#ffffff" fill-opacity="0.001"/>
      </g>
    </g>
    <text x="187.5" y="362" font-size="11.5" fill="#5A7063" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">白昼过滤热带烈日为漫反射光带 · 夜晚化身街区温暖灯塔</text>
    <text x="187.5" y="384" font-size="9.5" fill="#8BA193" text-anchor="middle" letter-spacing="1.6" style="font-family: Courier New, Courier, Menlo, monospace;">TAP PHOTO TO SWITCH DUSK / DAYLIGHT</text>
  </svg>
</section>
"""

SVG_MODULE_2 = f"""
<section style="margin: 0 auto; padding: 0; max-width: 100%; overflow: hidden; box-sizing: border-box; text-align: left; text-indent: 0; letter-spacing: 0;">
  <svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 375 440" width="100%" style="display: block; background: #F2F7EF; overflow: hidden;">
    <rect width="375" height="440" fill="#F2F7EF"/>
    <g pointer-events="none">
      <text x="187.5" y="28" font-size="10" fill="#5A7063" text-anchor="middle" letter-spacing="2" style="font-family: Courier New, Courier, Menlo, monospace;">SECTION 02 · TIMBER STICKERS</text>
      <text x="187.5" y="54" font-size="18.5" fill="#1B2E25" text-anchor="middle" letter-spacing="1" style="font-family: Source Han Serif CN, Noto Serif SC, Songti SC, STSong, serif; font-weight: 700;">贴画拆解：胶合木与榫卯的呼吸密码</text>
      <line x1="48" y1="66" x2="327" y2="66" stroke="#C5D4C0" stroke-width="1" stroke-dasharray="3 4"/>
    </g>
    <g transform="translate(24, 80)">
      <rect x="0" y="0" width="327" height="310" rx="8" fill="#E6EFE1"/>
      <!-- 拆解后显现的文字注解 -->
      <g opacity="0" pointer-events="none">
        <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="click + 0.35s" fill="freeze" restart="never"/>
        <text x="86" y="196" font-size="11.5" fill="#1B2E25" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif; font-weight: 700;">① 层压木拱肋</text>
        <text x="86" y="214" font-size="10" fill="#5A7063" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">薄木顺纹胶合 · 抗弯超越钢材</text>
        <text x="242" y="196" font-size="11.5" fill="#1B2E25" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif; font-weight: 700;">② 榫卯与蕨叶</text>
        <text x="242" y="214" font-size="10" fill="#5A7063" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">固碳结构 × 热带微气候降温</text>
        <rect x="44" y="252" width="239" height="32" rx="16" fill="#DDE8D8"/>
        <text x="163.5" y="272" font-size="11.5" fill="#2F6F4E" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif; font-weight: 700;">已拆解 · 森林秩序写进现代建筑骨架</text>
      </g>
      <!-- AI 生成的透明底木构贴画组件 1（拱肋）：点击后向左上方滑开 -->
      <g pointer-events="none">
        <animateTransform attributeName="transform" type="translate" values="0 0; -68 -22" calcMode="spline" keySplines="0.22 1 0.36 1" dur="0.75s" begin="click" fill="freeze" restart="never"/>
        <image href="{URI_ARCH}" xlink:href="{URI_ARCH}" x="88" y="42" width="150" height="115" preserveAspectRatio="xMidYMid meet"/>
      </g>
      <!-- AI 生成的透明底木构贴画组件 2（木榫双叶）：点击后向右上方滑开 -->
      <g pointer-events="none">
        <animateTransform attributeName="transform" type="translate" values="0 0; 68 -10" calcMode="spline" keySplines="0.22 1 0.36 1" dur="0.75s" begin="click" fill="freeze" restart="never"/>
        <image href="{URI_JOINT}" xlink:href="{URI_JOINT}" x="104" y="108" width="128" height="58" preserveAspectRatio="xMidYMid meet"/>
      </g>
      <!-- 点击触发按钮 -->
      <g style="cursor: pointer;">
        <animate attributeName="opacity" from="1" to="0" dur="0.22s" begin="click" fill="freeze" restart="never"/>
        <set attributeName="visibility" to="hidden" begin="click + 0.24s"/>
        <set attributeName="pointer-events" to="none" begin="click"/>
        <rect x="70" y="232" width="187" height="40" rx="20" fill="none" stroke="#2F6F4E" stroke-width="1.5">
          <animate attributeName="opacity" values="0.9;0.25;0.9" dur="1.4s" repeatCount="indefinite"/>
        </rect>
        <rect x="74" y="236" width="179" height="32" rx="16" fill="#2F6F4E"/>
        <text x="163.5" y="256.5" font-size="12" fill="#F2F7EF" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif; font-weight: 700;">点击 · 拆解木构组件贴画</text>
        <rect x="0" y="0" width="327" height="310" fill="#ffffff" fill-opacity="0.001"/>
      </g>
    </g>
    <text x="187.5" y="416" font-size="11" fill="#5A7063" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">GLULAM &amp; JOINERY · 点击组件展开结构说明</text>
  </svg>
</section>
"""

SVG_MODULE_3 = f"""
<section style="margin: 0 auto; padding: 0; max-width: 100%; overflow: hidden; box-sizing: border-box; text-align: left; text-indent: 0; letter-spacing: 0;">
  <svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 375 470" width="100%" style="display: block; background: #F2F7EF; overflow: hidden;">
    <rect width="375" height="470" fill="#F2F7EF"/>
    <g pointer-events="none">
      <line x1="36" y1="16" x2="339" y2="16" stroke="#C5D4C0" stroke-width="1" stroke-dasharray="3 4"/>
      <text x="187.5" y="38" font-size="10" fill="#5A7063" text-anchor="middle" letter-spacing="2.4" style="font-family: Courier New, Courier, Menlo, monospace;">ARCHIVE · 建筑漫游手记</text>
    </g>
    <g transform="translate(28, 54)">
      <rect x="5" y="6" width="319" height="362" rx="6" fill="#DCE6D6"/>
      <rect x="0" y="0" width="319" height="362" rx="6" fill="#FFFDF8" stroke="#2F6F4E" stroke-width="1.3"/>
      <!-- 贴画装饰：右上角透明 AI 胶合木竖拱 + 蕨叶贴画 -->
      <image href="{URI_TALL}" xlink:href="{URI_TALL}" x="246" y="8" width="64" height="84" opacity="0.92" pointer-events="none"/>
      <!-- 左上角苔绿和纸胶带 -->
      <g transform="translate(-8, 14) rotate(-22)" pointer-events="none">
        <rect x="0" y="0" width="58" height="16" fill="#2F6F4E" opacity="0.82"/>
        <line x1="5" y1="4" x2="53" y2="4" stroke="#F2F7EF" stroke-width="0.8" stroke-dasharray="3 3" opacity="0.6"/>
      </g>
      <text x="136" y="48" font-size="18.5" fill="#1B2E25" text-anchor="middle" letter-spacing="1.4" style="font-family: Source Han Serif CN, Noto Serif SC, Songti SC, STSong, serif; font-weight: 700;">当科学园区长出呼吸感</text>
      <line x1="22" y1="64" x2="226" y2="64" stroke="#2F6F4E" stroke-width="1"/>
      <line x1="22" y1="106" x2="297" y2="106" stroke="#E8EFE4" stroke-width="1"/>
      <line x1="22" y1="142" x2="297" y2="142" stroke="#E8EFE4" stroke-width="1"/>
      <line x1="22" y1="178" x2="297" y2="178" stroke="#E8EFE4" stroke-width="1"/>
      <line x1="22" y1="214" x2="297" y2="214" stroke="#E8EFE4" stroke-width="1"/>
      <rect x="28" y="164" width="263" height="9" rx="2" fill="#E9C46A" pointer-events="none">
        <animate attributeName="opacity" values="0.32;0.68;0.32" dur="2.4s" repeatCount="indefinite"/>
      </rect>
      <rect x="34" y="200" width="251" height="9" rx="2" fill="#A8C686" pointer-events="none">
        <animate attributeName="opacity" values="0.65;0.28;0.65" dur="2.4s" repeatCount="indefinite"/>
      </rect>
      <text x="159.5" y="98" font-size="14" fill="#1B2E25" text-anchor="middle" style="font-family: Kaiti SC, STKaiti, KaiTi, serif;">好的公共建筑，从不炫耀冰冷的技术肌肉，</text>
      <text x="159.5" y="134" font-size="14" fill="#1B2E25" text-anchor="middle" style="font-family: Kaiti SC, STKaiti, KaiTi, serif;">而是替每日奔波其中的人，留出一口松弛的呼吸。</text>
      <text x="159.5" y="170" font-size="14.5" fill="#2F6F4E" text-anchor="middle" style="font-family: Kaiti SC, STKaiti, KaiTi, serif; font-weight: 700;">在 27 米高的胶合木穹顶之下，</text>
      <text x="159.5" y="206" font-size="14.5" fill="#1B2E25" text-anchor="middle" style="font-family: Kaiti SC, STKaiti, KaiTi, serif; font-weight: 700;">严谨科研与热带绿意终于温和地坐在了一起。</text>
      <!-- 左下档案摘要 -->
      <g pointer-events="none">
        <text x="86" y="250" font-size="10.5" fill="#2F6F4E" text-anchor="middle" style="font-family: Courier New, Courier, Menlo, monospace; font-weight: 700;">ARCHIVE · 档案卡</text>
        <text x="86" y="276" font-size="11" fill="#4A5D52" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">项目：Geneo 新加坡</text>
        <text x="86" y="298" font-size="11" fill="#4A5D52" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">设计：Serie Architects</text>
        <text x="86" y="320" font-size="11" fill="#4A5D52" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif;">材质：27M 胶合木穹顶</text>
      </g>
      <!-- 右下：物理落章区（盖出 AI 生成的「木构呼吸」透明书法贴画） -->
      <g>
        <animateTransform attributeName="transform" type="translate" values="0 0; 0 4; 0 0" keyTimes="0; 0.35; 1" calcMode="spline" keySplines="0.4 0 0.2 1; 0.22 1 0.36 1" dur="0.28s" begin="click" fill="freeze" restart="never"/>
        <rect x="166" y="230" width="136" height="114" fill="#F2F7EF" stroke="#8BA193" stroke-width="1" stroke-dasharray="4 3"/>
        <text x="234" y="246" font-size="9" fill="#5A7063" text-anchor="middle" letter-spacing="1.2" style="font-family: Courier New, Courier, Menlo, monospace;">STAMP · 书法落章</text>
        <g transform="rotate(-6 234 294)">
          <rect x="176" y="264" width="116" height="58" rx="4" fill="none" stroke="#2F6F4E" stroke-width="1.6" stroke-dasharray="4 2"/>
          <image href="{URI_ART}" xlink:href="{URI_ART}" x="180" y="270" width="108" height="24" preserveAspectRatio="xMidYMid meet"/>
          <text x="234" y="312" font-size="9.5" fill="#8C5A2B" text-anchor="middle" style="font-family: Courier New, Courier, Menlo, monospace; font-weight: 700;">GENEO · 27M GLULAM</text>
        </g>
        <g style="cursor: pointer;">
          <rect x="168" y="250" width="132" height="92" fill="#F2F7EF"/>
          <rect x="178" y="272" width="112" height="40" rx="20" fill="none" stroke="#2F6F4E" stroke-width="1.4">
            <animate attributeName="opacity" values="0.85;0.15;0.85" dur="1.4s" repeatCount="indefinite"/>
          </rect>
          <rect x="182" y="276" width="104" height="32" rx="16" fill="#2F6F4E"/>
          <text x="234" y="296.5" font-size="12" fill="#FFFDF8" text-anchor="middle" style="font-family: -apple-system, PingFang SC, Microsoft YaHei, sans-serif; font-weight: 700;">点击落章收藏</text>
          <animate attributeName="opacity" from="1" to="0" begin="click" dur="0.18s" fill="freeze" restart="never"/>
          <set attributeName="visibility" to="hidden" begin="click + 0.18s"/>
          <set attributeName="pointer-events" to="none" begin="click"/>
        </g>
      </g>
    </g>
    <text x="187.5" y="444" font-size="10" fill="#8BA193" text-anchor="middle" letter-spacing="2" style="font-family: Courier New, Courier, Menlo, monospace;">— 观澜 LAAN · ARCHITECTURAL ARCHIVE —</text>
  </svg>
</section>
"""
