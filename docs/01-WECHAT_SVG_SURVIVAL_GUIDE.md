# 微信公众号 SVG 消毒器（Sanitizer）生存法则与避坑全书

做微信互动推文，90% 的翻车不是因为「设计不好看」，而是因为**在浏览器里完美运行的代码，一进微信公众号后台就被消毒器（Sanitizer）吞掉或剥离**。

本文档总结了我们在多篇万级交互推文实战中踩过的所有深坑与 100% 存活的工程铁律。

---

## 1. 铁律一：绝对不要在 `<svg>` 里写 `<image>`，一律用 `style="background-image:url(...)"`

- **踩坑现象**：本地 Chrome 预览一切正常，推送到微信后台后图片全部变成空白！
- **根因**：微信移动端消毒器会直接删除 `<svg>` 内部的 `<image xlink:href="...">` 以及嵌套的 `<svg>`。
- **正确写法**：把图片直接挂在顶层 `<svg>` 的内联 `style` 上：
  ```html
  <svg width="100%" viewBox="0 0 750 1334"
       style="display:block;background-image:url(https://mmbiz.qpic.cn/...);background-size:100% 100%;background-repeat:no-repeat;">
  </svg>
  ```

---

## 2. 铁律二：透明贴纸、火车头、撕纸接缝桥必须保留无损 RGBA PNG

- **踩坑现象**：为了压缩体积把所有图都转成 JPG，结果透明车头贴纸变成一块白底砖块，把后面的风景全挡住了！
- **正确做法**：
  - 含有透明通道（`RGBA` / `LA`）的前景贴纸、接缝桥、印章图层 → **保持无损 PNG** 上传。
  - 全幅不透明背景画板、漫画分镜 → 自动转为 **渐进式 JPEG（< 350 KB）**，保证 4G/5G 手机秒开不白屏。
  - 参见 `templates/04-universal-wechat-push.py`，脚本会自动检测 `has_alpha` 分流处理。

---

## 3. 铁律三：点击切换后如果下方还有按钮，必须加 `width -> 0` 释放穿透

- **踩坑现象**：点击场景 A 淡出成场景 B 后，点场景 B 里的小公仔/按钮完全没反应！
- **根因**：仅用 `<animate attributeName="opacity" from="1" to="0" .../>` 会让上层 SVG 变透明，但它在 DOM 几何空间上依然盖在最顶层，拦截了用户的点击事件（微信端常忽略动态 `pointer-events`）。
- **正确写法**：淡出结束后 **0.02s 立即将宽度归零并隐藏**：
  ```xml
  <animate attributeName="opacity" from="1" to="0" dur="0.28s" begin="click" fill="freeze"/>
  <set attributeName="width" to="0" begin="click+0.30s" fill="freeze"/>
  <set attributeName="visibility" to="hidden" begin="click+0.30s" fill="freeze"/>
  <rect x="0" y="0" width="750" height="422" fill="#000000" fill-opacity="0.001"/>
  ```

---

## 4. 铁律四：横屏视差锁死前景（`position: sticky/fixed` 全部失效的解法）

- **踩坑现象**：微信编辑器直接删除 `position: fixed` 和 `position: sticky`，导致前景列车车头跟着背景一起滚走！
- **正确做法**：**外挂负边距叠层法**
  1. 底层放一个固定高度（如 `height: 720px; overflow-y: scroll;`）的滚动容器，里面放顺时针旋转 90° 的长卷分镜。
  2. 在滚动容器**外部紧贴其后**放一个同高度的前景层：`height: 720px; margin-top: -720px; pointer-events: none; transform: scale(1);`。
  3. 这样前景层纹丝不动，手指滑动又能 100% 穿透到底层轨道！

---

## 5. 铁律五：不要依赖「复制到剪贴板」，必须走 API 推送 + `draft/get` 取证验真

- **踩坑现象**：从浏览器 Ctrl+C / Ctrl+V 粘贴到微信后台富文本编辑器时，浏览器剪贴板会改写 CSS、丢失负边距和 SMIL 动画。
- **正确做法**：
  1. 通过微信公众号官方 API `media/uploadimg` 上传所有图片获取 `https://mmbiz.qpic.cn/...`。
  2. 通过 `draft/add` 直接提交干净的 HTML 源码。
  3. **推送完成后立刻调用 `draft/get` 把微信消毒后的最终 HTML 拉回来核对**：断言 `<svg>` 数量、`mmbiz.qpic.cn` 图片数量、`overflow-y:scroll`、`margin-top:-720px`、`attributeName="width" to="0"` 全部零丢失！
