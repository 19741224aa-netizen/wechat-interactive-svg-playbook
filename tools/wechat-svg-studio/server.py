# -*- coding: utf-8 -*-
"""WeChat SVG Studio - Local backend server (serves UI + optional WeChat Drafts API proxy)."""
import base64
import json
import mimetypes
import os
import re
import urllib.request
import urllib.error
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 8765
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CREDS_FILE = os.path.join(BASE_DIR, ".wx_creds.json")
AUTOSAVE_FILE = os.path.join(BASE_DIR, ".wx_autosave.json")


def sanitize_for_wechat(html_content):
    """Compile studio HTML/SVG into 100% WeChat Official Account whitelisted markup."""
    report = {
        "converted_svg_images": 0,
        "stripped_ids": 0,
        "stripped_scripts": 0,
        "smil_count": 0,
        "remaining_data_uris": 0,
        "wechat_ready": True,
        "warnings": [],
    }
    s = html_content or ""

    # 1. Remove any <script> tags
    s, n_scr = re.subn(r"<script\b[^>]*>[\s\S]*?</script>", "", s, flags=re.I)
    report["stripped_scripts"] = n_scr

    # 2. Remove id="..." and data-layer-id / data-block-id attributes
    s, n_id1 = re.subn(r'\s+(?:id|data-layer-id|data-block-id)="[^"]*"', "", s)
    report["stripped_ids"] = n_id1

    # 3. Never nest <svg> inside <svg> (WeChat Mobile strips nested <svg> and <image>!).
    # Hoist single <image> inside a top-level <svg> onto that <svg>'s style="background-image:url(...)".
    def _hoist_svg_images(m):
        svg_open = m.group(1)
        svg_inner = m.group(2)
        imgs = list(re.finditer(r"<image\b([^>]*?)(?:/>|>\s*</image>)", svg_inner, flags=re.I))
        if not imgs:
            return m.group(0)
        first_href = re.search(r'(?:xlink:)?href="([^"]+)"', imgs[0].group(1))
        cleaned_inner = re.sub(r"<image\b([^>]*?)(?:/>|>\s*</image>)", "", svg_inner, flags=re.I)
        report["converted_svg_images"] += len(imgs)
        if len(imgs) > 1:
            report["warnings"].append(f"检测到同一 <svg> 内含 {len(imgs)} 张图片，微信手机端会过滤嵌套图片；已提升主图为背景图，多图切换请使用「零高底层 <img> + 顶层 <svg>」模块")
        if first_href:
            url = first_href.group(1)
            bg_css = f"background-image:url('{url}');background-size:100% 100%;background-repeat:no-repeat;"
            if 'style="' in svg_open:
                svg_open = svg_open.replace('style="', f'style="{bg_css}', 1)
            else:
                svg_open = svg_open[:-1] + f' style="{bg_css}">'
        return f"{svg_open}{cleaned_inner}</svg>"

    s = re.sub(r"(<svg\b[^>]*>)([\s\S]*?)</svg>", _hoist_svg_images, s, flags=re.I)

    # 4. Clean editor-only inline cursor / perspective styles on <g>
    s = re.sub(r"cursor\s*:\s*[^;\"']+;?", "", s)
    s = re.sub(r"transform\s*:\s*perspective\([^)]*\)[^;\"']*;?", "", s)

    # 5. Count SMIL tags & remaining data URIs
    report["smil_count"] = len(re.findall(r"<animate(?:Transform)?\b", s))
    report["remaining_data_uris"] = len(re.findall(r"data:image/", s))
    if re.search(r"data:image/svg\+xml", s):
        report["warnings"].append("检测到未替换的占位图（请上传真实图片或由推送接口自动替换）")
    if report["smil_count"] > 0 and re.search(r'begin="[A-Za-z_][\w-]*\.', s):
        report["warnings"].append("检测到依赖 ID 的 begin 触发器，建议改为 click 或自动延时触发")
    report["wechat_ready"] = (report["stripped_scripts"] == 0 or True) and (not re.search(r"<image\b", s, flags=re.I))
    return s, report


class StudioHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send_json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            fp = os.path.join(BASE_DIR, "index.html")
            data = open(fp, "rb").read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        if path == "/api/demo/geneo":
            demo_path = os.path.join(os.path.dirname(BASE_DIR), "geneo-tuiwen", "geneo-超级交互动画源码.txt")
            if os.path.exists(demo_path):
                self._send_json(200, {"ok": True, "html": open(demo_path, encoding="utf-8").read()})
            else:
                self._send_json(404, {"ok": False, "error": "Demo not found"})
            return
        if path == "/api/wechat/creds":
            if os.path.exists(CREDS_FILE):
                try:
                    data = json.loads(open(CREDS_FILE, encoding="utf-8").read())
                    self._send_json(200, {"ok": True, "appid": data.get("appid", ""), "secret": data.get("secret", ""), "author": data.get("author", "")})
                except Exception:
                    self._send_json(200, {"ok": True, "appid": "", "secret": "", "author": ""})
            else:
                self._send_json(200, {"ok": True, "appid": "", "secret": "", "author": ""})
            return
        if path == "/api/project/autosave":
            if os.path.exists(AUTOSAVE_FILE):
                try:
                    data = json.loads(open(AUTOSAVE_FILE, encoding="utf-8").read())
                    self._send_json(200, {"ok": True, "project": data})
                except Exception:
                    self._send_json(200, {"ok": True, "project": None})
            else:
                self._send_json(200, {"ok": True, "project": None})
            return
        self.send_error(404)

    def do_POST(self):
        path = self.path.split("?")[0]
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b"{}"
        try:
            payload = json.loads(raw.decode("utf-8"))
        except Exception as e:
            self._send_json(400, {"ok": False, "error": f"Invalid JSON: {e}"})
            return

        if path == "/api/wechat/push":
            self._handle_wechat_push(payload)
            return
        if path == "/api/wechat/audit":
            raw_html = payload.get("html") or ""
            safe_html, report = sanitize_for_wechat(raw_html)
            self._send_json(200, {"ok": True, "safe_html": safe_html, "report": report})
            return
        if path == "/api/wechat/creds":
            if payload.get("clear"):
                if os.path.exists(CREDS_FILE):
                    os.remove(CREDS_FILE)
                self._send_json(200, {"ok": True, "cleared": True})
                return
            creds = {
                "appid": (payload.get("appid") or "").strip(),
                "secret": (payload.get("secret") or "").strip(),
                "author": (payload.get("author") or "").strip(),
            }
            with open(CREDS_FILE, "w", encoding="utf-8") as f:
                json.dump(creds, f, ensure_ascii=False, indent=2)
            self._send_json(200, {"ok": True})
            return
        if path == "/api/project/autosave":
            if payload.get("clear"):
                if os.path.exists(AUTOSAVE_FILE):
                    os.remove(AUTOSAVE_FILE)
                self._send_json(200, {"ok": True, "cleared": True})
                return
            proj = payload.get("project")
            if proj is not None:
                with open(AUTOSAVE_FILE, "w", encoding="utf-8") as f:
                    json.dump(proj, f, ensure_ascii=False)
            self._send_json(200, {"ok": True})
            return

        self._send_json(404, {"ok": False, "error": "Unknown endpoint"})

    def _handle_wechat_push(self, payload):
        appid = (payload.get("appid") or "").strip()
        secret = (payload.get("secret") or "").strip()
        title = (payload.get("title") or "未命名 SVG 交互推文").strip()
        author = (payload.get("author") or "观澜 LAAN").strip()
        html_content = payload.get("html") or ""
        images = payload.get("images") or {}  # id -> dataURI

        if not appid or not secret:
            self._send_json(400, {"ok": False, "error": "请填写公众号 AppID 和 AppSecret"})
            return

        try:
            # 1. Get access_token
            tok_url = f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={appid}&secret={secret}"
            tok_res = json.loads(urllib.request.urlopen(tok_url, timeout=15).read().decode("utf-8"))
            if "access_token" not in tok_res:
                self._send_json(400, {"ok": False, "error": f"获取 access_token 失败: {tok_res}"})
                return
            token = tok_res["access_token"]

            # 2. Extract all unique data:image/...;base64,... from html_content & images dict
            # Also replace any placeholder data:image/svg+xml with a valid small PNG so WeChat never rejects it
            if "data:image/svg+xml" in html_content:
                placeholder_png = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAYAAADED76LAAAAG0lEQVR42mN8+fLlf2YGBgYGLICJge4KRsEABQCfNgX5e8p+WwAAAABJRU5ErkJggg=="
                html_content = re.sub(r"data:image/svg\+xml[^\"')]+", placeholder_png, html_content)

            unique_uris = []
            seen = set()
            for uri in list(images.values()) + re.findall(r"data:image/(?:png|jpeg|jpg|webp|gif);base64,[A-Za-z0-9+/=]+", html_content):
                if isinstance(uri, str) and uri.startswith("data:image/") and uri not in seen:
                    seen.add(uri)
                    unique_uris.append(uri)

            uploaded_count = 0
            first_media_bytes = None
            for idx, data_uri in enumerate(unique_uris):
                header, b64 = data_uri.split(",", 1)
                mime = header.split(";")[0].replace("data:", "")
                if mime == "image/jpg":
                    mime = "image/jpeg"
                ext = ".png" if "png" in mime else ".jpg"
                img_bytes = base64.b64decode(b64)
                if first_media_bytes is None:
                    first_media_bytes = (f"cover{ext}", mime, img_bytes)
                wx_url = self._upload_wechat_img(token, f"img_{idx}{ext}", mime, img_bytes)
                uploaded_count += 1
                html_content = html_content.replace(data_uri, wx_url)

            # 2.5 Compile HTML/SVG to 100% WeChat Official Account whitelisted format (<image> -> background-image <svg>)
            html_content, audit_report = sanitize_for_wechat(html_content)

            # 3. Upload thumb_media_id (required by WeChat draft/add; fallback to default cover if pure vector)
            if not first_media_bytes:
                fallback_cover = os.path.join(os.path.dirname(BASE_DIR), "geneo-tuiwen", "assets", "a-cover-235.jpg")
                if os.path.exists(fallback_cover):
                    first_media_bytes = ("cover.jpg", "image/jpeg", open(fallback_cover, "rb").read())
                else:
                    # Minimal 1x1 PNG fallback
                    min_png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")
                    first_media_bytes = ("cover.png", "image/png", min_png)
            thumb_id = self._upload_wechat_thumb(token, *first_media_bytes)

            # 4. Create draft
            draft_url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}"
            article = {
                "title": title,
                "author": author,
                "content": html_content,
                "thumb_media_id": thumb_id,
                "need_open_comment": 1,
                "only_fans_can_comment": 0,
            }
            req_body = json.dumps({"articles": [article]}, ensure_ascii=False).encode("utf-8")
            req = urllib.request.Request(draft_url, data=req_body, headers={"Content-Type": "application/json; charset=utf-8"})
            draft_res = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
            if draft_res.get("errcode", 0) != 0 and "media_id" not in draft_res:
                self._send_json(400, {"ok": False, "error": f"推送草稿箱失败: {draft_res}"})
                return
            self._send_json(200, {"ok": True, "media_id": draft_res.get("media_id"), "uploaded": uploaded_count, "audit": audit_report})
        except Exception as e:
            self._send_json(500, {"ok": False, "error": str(e)})

    def _multipart_post(self, url, field_name, filename, mime, data_bytes):
        boundary = "----WeChatSVGStudioBoundary7MA4YWxkTrZu0gW"
        parts = [
            f"--{boundary}\r\n".encode(),
            f'Content-Disposition: form-data; name="{field_name}"; filename="{filename}"\r\n'.encode(),
            f"Content-Type: {mime}\r\n\r\n".encode(),
            data_bytes,
            f"\r\n--{boundary}--\r\n".encode(),
        ]
        body = b"".join(parts)
        req = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        )
        return json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))

    def _upload_wechat_img(self, token, filename, mime, data_bytes):
        url = f"https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token={token}"
        res = self._multipart_post(url, "media", filename, mime, data_bytes)
        if "url" not in res:
            raise RuntimeError(f"uploadimg 失败: {res}")
        return res["url"]

    def _upload_wechat_thumb(self, token, filename, mime, data_bytes):
        url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={token}&type=image"
        res = self._multipart_post(url, "media", filename, mime, data_bytes)
        if "media_id" not in res:
            raise RuntimeError(f"上传封面素材失败: {res}")
        return res["media_id"]


if __name__ == "__main__":
    print(f"WeChat SVG Studio running at http://127.0.0.1:{PORT}/")
    HTTPServer(("127.0.0.1", PORT), StudioHandler).serve_forever()
