# WeChat Interactive SVG Playbook 🎨🚂
**微信公众号高定互动推文开源作品集 · 设计纲要 · 可复用代码母版与自动化推送工具箱**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![WeChat MP Verified](https://img.shields.io/badge/WeChat%20MP-draft%2Fget%20Verified-07C160.svg)](docs/01-WECHAT_SVG_SURVIVAL_GUIDE.md)
[![Zero JS Pure SMIL](https://img.shields.io/badge/Interactive-100%25%20Pure%20SVG%20%2B%20SMIL-orange.svg)](#三四大可复制交互代码母版)

> **让任何人复制一段代码、结合自己的创意与实拍素材，就能做出「过微信白名单、零 AI 塑料感、手机端丝滑交互」的杂志级/艺术展级公众号推文。**

![考研专列·达达层叠手撕封面 V2](docs/screenshots/01-kaoyan-train-cover.jpg)

---

## 📖 项目简介

本仓库开源了我们在微信公众号互动推文创作中沉淀下来的**全部代表作品、可视化工具、Python 去 AI 味合成脚本，以及 100% 实测通过微信编辑器消毒器（Sanitizer）的纯 SVG/SMIL 交互母版**。

读完本仓库，你将获得：
1. **一整套通用的推文设计思想与纲要**：见 [DESIGN_MANIFESTO.md](DESIGN_MANIFESTO.md)（去 AI 味七条钢印、虚实结合法、情绪交互节奏学）。
2. **微信编辑器避坑全书**：见 [docs/01-WECHAT_SVG_SURVIVAL_GUIDE.md](docs/01-WECHAT_SVG_SURVIVAL_GUIDE.md)（为什么 `<image>` 会被吞、为什么 `position:sticky` 失效、为什么点击切换后下方按钮点不了）。
3. **4 套开箱即用的复制即改代码母版**：见 `templates/`（横屏视差轨道、不可逆点击切换/盖章、零高度手撕接缝桥、万能草稿箱推送与验真脚本）。
4. **4 组完整可运行的真实推文作品源码** + **2 套原创创作工具**：全部脱敏，开箱即看！

---

## 🖼️ 作品画廊与结构拆解（附实机截图分析）

### 作品 01：集美轮机 2026 考研专列（达达主义拼贴 × 90° 横屏视差 × 检票盖章）
> 源码路径：`showcases/01-jmu-kaoyan-train/`

#### ① 开头海报 × 慰问展板 × 结尾海报（全篇统一手撕报刊视觉语言）
![考研专列三联长图拆解](docs/screenshots/02-kaoyan-train-triptych.jpg)

- **设计拆解**：
  - **开头（左）**：高密度达达纸艺底图 + 手撕报刊拼字主标题（`翻过这一年的日历 / 轮机陪你奔赴 12.19`）+ 手绘红笔双圈精准圈注 `12.19` + 错落左右排布的短句便签 + 底部深蓝旋转手机引导条。
  - **中段慰问展板（中）**：用「拍立得白边 + 纸胶带」把现场实拍照片（红礼袋合影、现场切蛋糕、集美大学「一研为定/一战成硕」双蛋糕）自然嵌入高密度达达拼贴背景；中间手撕棉纸卡片用大号华文中宋正片叠底压印精简温暖文案。
  - **结尾（右）**：与开头首尾呼应的错落便签 + 底部庆祝祝福卡片，所有接缝均通过透明 PNG 手撕牛皮纸+纸胶带无缝桥接。

#### ② 核心交互：90° 逆时针横屏视差轨道（固定透明车头 + 9 屏无缝四季长卷）
![考研专列横屏视差第一站](docs/screenshots/03-kaoyan-train-parallax-station1.jpg)

- **技术原理**（完整代码见 `templates/01-rotated-parallax-train.html`）：
  - 微信禁用 `position: fixed/sticky`，因此采用**「内层 `height: 720px; overflow-y: scroll;` 滚动长卷 + 外层 `margin-top: -720px; pointer-events: none;` 锁死透明 PNG 车头贴纸」**的黑科技组合。
  - 第一站背景将**真实校园地标实拍图**（嘉庚红砖楼 + 铜牌刻有「轮机」的大螺旋桨雕塑 + 蓝白中庭）作为参考图融合生成达达拼贴画风，并将石凳人物替换为**真实摄影质感 + 白色手剪纸边包边贴画**，彻底告别假脸 AI 感！

#### ③ 仪式感交互：轻触检票盖章（零 JS 纯 SMIL 不可逆状态切换）
![轻触检票盖章前后对比](docs/screenshots/04-kaoyan-ticket-stamp-compare.jpg)

- **技术原理**（完整代码见 `templates/02-tap-to-switch-and-stamp.html`）：
  - 基于 Google Flow 真实棉纸车票底图，压印 `华文中宋` 车次信息，右侧印章由 `tools/image-compositor-kit/make_watercolor_seal.py` 生成有机朱砂水彩印章。
  - 点击未盖章上层后 `0.28s` 淡出 + `0.30s` 触发 `<set attributeName="width" to="0"/>` 彻底释放指针穿透，露出下方已盖章车票。

---

### 作品 02：集美轮机四六级漫画互动（AI 手绘漫画 × 故障 Glitch 切换 × 点击浮现公仔）
> 源码路径：`showcases/02-jmu-cet-interactive/`（内置全链路生产说明书 `集美轮机四六级SVG互动推文全链路生产说明书.md`）

![四六级漫画互动案例](docs/screenshots/05-cet-comic-interactive.jpg)

- **核心亮点**：
  - 以「校园出现渲染错误 → 点击切换顺风模式」为故事主线，将考前焦虑转化为可点击修复的像素故障（Glitch GIF）动画。
  - 解决微信手机端「点击外层切图后，内层小鲸鱼玩偶点不动」的经典难题（关键：`width -> 0` 释放穿透）。

---

### 作品 03：欧式钢笔水彩绘本互动风（低饱和人类笔触探索版）
> 源码路径：`showcases/03-jmu-kaoyan-watercolor/`

![欧式钢笔水彩绘本样例](docs/screenshots/06-watercolor-storybook.jpg)

- **核心亮点**：
  - 展示同一主题下截然不同的视觉路线：极低饱和度、保留手绘钢笔勾线与水彩晕染痕迹的绘本质感，适合治愈系、校园故事、人物专访类推文。

---

### 作品 04：建筑与杂志级图文排版精选（Geneo / Bubbly / Myra / Ramirez）
> 源码路径：`showcases/04-editorial-architecture-demos/`

- 包含 4 套不同调性的现代建筑/设计杂志风微信排版成品 HTML 与模块化 SVG 动效组件库（`geneo-svg-modules.py`），适合深度长文、设计赏析、品牌故事。

---

## 🧩 三、四大可复制交互代码母版（拿来即改）

| 文件路径 | 功能说明 | 改图即可用 |
| :--- | :--- | :---: |
| [`templates/01-rotated-parallax-train.html`](templates/01-rotated-parallax-train.html) | 90° 横屏视差轨道（固定前景车头/船头 + 无限滑动长卷） | ✅ |
| [`templates/02-tap-to-switch-and-stamp.html`](templates/02-tap-to-switch-and-stamp.html) | 不可逆点击换图 / 故障修复 / 检票盖章（含 `width->0` 防遮挡） | ✅ |
| [`templates/03-torn-paper-seam-bridge.html`](templates/03-torn-paper-seam-bridge.html) | 零高度手撕牛皮纸+纸胶带无缝拼接桥（消除硬横线） | ✅ |
| [`templates/04-universal-wechat-push.py`](templates/04-universal-wechat-push.py) | 万能微信草稿箱推送器（自动保 RGBA 透明 + 压缩 JPG + `draft/get` 验真） | ✅ |

---

## 🛠️ 四、开源创作工具箱（`tools/`）

1. **`tools/wechat-svg-studio/`（本地可视化 WeChat SVG 编辑器）**
   - 运行 `python tools/wechat-svg-studio/server.py` 启动本地编辑与预览服务，内置微信白名单自动清洗器（`sanitize_for_wechat`）与草稿箱代理接口。
2. **`tools/image-compositor-kit/`（Python 去 AI 味视觉合成工具箱）**
   - `build_dada_cover_v2.py`：多层「一层一层撕开」式 2.35:1 封面生成器（带纸纤维白边、牛皮纸底边、物理投影与左侧贴画）。
   - `composite_ai_opening_closing.py`：复古手撕报刊拼字引擎 + 正片叠底压印文字 + 手绘红笔双圈强调。
   - `build_seamless_dada_finale.py`：真实照片拍立得装裱 + 零高度无缝手撕接缝桥生成器。
   - `make_watercolor_seal.py`：有机朱砂水彩印章生成器（带笔触噪点与墨迹渗透感）。

---

## 🚀 五、5 分钟快速上手（做出属于你的第一篇互动推文）

### Step 1：本地预览任意作品
```bash
# 以考研专列为例，直接起一个本地静态服务即可体验 90° 横屏模拟与点击盖章
python -m http.server 8768 --directory showcases/01-jmu-kaoyan-train
# 浏览器打开 http://127.0.0.1:8768/index.html
```

### Step 2：复制母版，换上你的素材与想法
1. 选定你要用的交互母版（例如 `templates/01-rotated-parallax-train.html` 或 `templates/02-tap-to-switch-and-stamp.html`）。
2. 参考 [DESIGN_MANIFESTO.md](DESIGN_MANIFESTO.md) 准备你的 AI 背景画板 + 实拍照片，并用 `tools/image-compositor-kit/` 压印统一字体与拍立得边框。
3. 把 HTML 中的 `images/...` 替换成你自己的图片路径，本地打开确认视觉与交互无误。

### Step 3：一键推送至微信公众号草稿箱（自动验真）
```bash
# 1. 复制凭据模板并填入你的公众号 appid 和 secret（.gitignore 已自动屏蔽，绝不会被提交）
cp wx_creds.example.json .wx_creds.json

# 2. 安装唯一依赖 Pillow
pip install pillow

# 3. 一键上传 CDN + 生成草稿 + draft/get 全量验真
python templates/04-universal-wechat-push.py \
  --html showcases/01-jmu-kaoyan-train/wechat-mp-preview.html \
  --cover showcases/01-jmu-kaoyan-train/images/dada_final/cover_dada_v2_900x383.jpg \
  --title "翻过这一年的日历，轮机陪你奔赴 12.19！请翻转手机发车" \
  --author "集美轮机" \
  --digest "逆时针旋转手机90°横屏观看，开动属于我们的2026考研专列！"
```
看到终端输出 `WECHAT DRAFT/GET VERIFICATION: PASS`，直接去微信公众平台草稿箱扫码手机预览即可！

---

## 🔒 安全声明

本仓库已做全量脱敏审计：不包含任何真实公众号 `appid`、`appsecret`、`access_token` 或个人隐私凭据。本地使用时请务必确保 `.wx_creds.json` 保留在 `.gitignore` 中，切勿上传至公开仓库。

## 📄 License

本项目采用 [MIT License](LICENSE) 开源，欢迎 Star、Fork 与自由二次创作！
