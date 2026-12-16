"""Universal WeChat Official Account Interactive SVG Push & Forensic Verification Script.

Features:
1. Automatically discovers every local `background-image:url(...)` asset in your HTML.
2. Preserves lossless transparent RGBA PNGs (for fixed train noses, torn seam bridges, stickers)
   while auto-compressing opaque panels to progressive JPEGs (< 360 KB) for instant WeChat loading.
3. Uploads all images to WeChat CDN (`media/uploadimg`), uploads your 2.35:1 cover (`material/add_material`),
   and creates a draft (`draft/add`).
4. Runs MANDATORY forensic verification via `draft/get` to assert 0% SVG loss and 0% image loss.

Usage:
  cp wx_creds.example.json .wx_creds.json   # fill in your appid & secret (NEVER commit!)
  python templates/04-universal-wechat-push.py ^
    --html showcases/01-jmu-kaoyan-train/wechat-mp-preview.html ^
    --cover showcases/01-jmu-kaoyan-train/images/dada_final/cover_dada_v2_900x383.jpg ^
    --title "翻过这一年的日历，轮机陪你奔赴 12.19！" ^
    --author "集美轮机" ^
    --digest "逆时针旋转手机90°横屏观看！"
"""
import argparse
import io
import json
import os
import re
import urllib.request
from PIL import Image


def http_json(url: str, data: bytes | None = None, headers: dict | None = None) -> dict:
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def multipart_upload(url: str, field_name: str, filename: str, content_type: str, raw: bytes) -> dict:
    boundary = "----WeChatInteractiveSVGPlaybookBoundary"
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="{field_name}"; filename="{filename}"\r\n'
        f"Content-Type: {content_type}\r\n\r\n"
    ).encode("utf-8") + raw + f"\r\n--{boundary}--\r\n".encode("utf-8")
    return http_json(url, data=body, headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})


def main():
    parser = argparse.ArgumentParser(description="Push WeChat Interactive SVG HTML to Draft Box with draft/get verification.")
    parser.add_argument("--html", required=True, help="Path to local wechat-mp-preview.html")
    parser.add_argument("--cover", required=True, help="Path to 2.35:1 cover image (e.g. 900x383 JPG/PNG)")
    parser.add_argument("--title", required=True, help="Article title")
    parser.add_argument("--author", default="原创团队", help="Author name (<= 8 Chinese chars recommended)")
    parser.add_argument("--digest", default="", help="Article summary/digest")
    parser.add_argument("--creds", default=".wx_creds.json", help="Path to JSON containing appid & secret")
    parser.add_argument("--max-jpg-kb", type=int, default=360, help="Target max KB for opaque JPEG panels")
    args = parser.parse_args()

    html_abs = os.path.abspath(args.html)
    base_dir = os.path.dirname(html_abs)

    with open(args.creds, "r", encoding="utf-8") as f:
        creds = json.load(f)
    appid = (creds.get("appid") or creds.get("appId") or "").strip()
    secret = (creds.get("secret") or creds.get("appsecret") or creds.get("appSecret") or "").strip()
    if not appid or not secret or "YOUR_WECHAT" in appid:
        raise RuntimeError("Please configure valid appid & secret in .wx_creds.json first.")

    tok = http_json(f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={appid}&secret={secret}")
    if "access_token" not in tok:
        raise RuntimeError(f"WeChat token request failed: {tok.get('errcode')} {tok.get('errmsg')}")
    access_token = tok["access_token"]
    print("WeChat access_token acquired.")

    with open(html_abs, "r", encoding="utf-8") as f:
        full_html = f.read()
    m_body = re.search(r"<body[^>]*>(.*)</body>", full_html, re.S | re.I)
    content = m_body.group(1).strip() if m_body else full_html

    # Discover all local background-image:url(...) paths (skip already-uploaded https:// URLs)
    urls = sorted(set(
        u for u in re.findall(r"background-image:\s*url\(([^)'\"]+)\)", content)
        if not u.startswith(("http://", "https://", "data:"))
    ))
    print(f"Found {len(urls)} local assets to upload.")

    cdn_map = {}
    upload_url = f"https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token={access_token}"
    for rel in urls:
        abs_p = os.path.join(base_dir, rel.replace("/", os.sep))
        im = Image.open(abs_p)
        has_alpha = im.mode in ("RGBA", "LA") or ("transparency" in im.info)
        if abs_p.lower().endswith(".gif"):
            with open(abs_p, "rb") as bf:
                raw = bf.read()
            fname, ctype = os.path.basename(abs_p), "image/gif"
        elif has_alpha:
            with open(abs_p, "rb") as bf:
                raw = bf.read()
            fname, ctype = os.path.basename(abs_p), "image/png"
        else:
            rgb = im.convert("RGB")
            q = 88
            while q >= 68:
                buf = io.BytesIO()
                rgb.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
                raw = buf.getvalue()
                if len(raw) <= args.max_jpg_kb * 1024:
                    break
                q -= 5
            fname = os.path.splitext(os.path.basename(abs_p))[0] + ".jpg"
            ctype = "image/jpeg"

        res = multipart_upload(upload_url, "media", fname, ctype, raw)
        if "url" not in res:
            raise RuntimeError(f"uploadimg failed for {rel}: {res}")
        cdn_map[rel] = res["url"].replace("http://", "https://", 1)
        print(f"  Uploaded {fname} ({len(raw)//1024} KB, {ctype}) -> OK")

    for rel, https_url in cdn_map.items():
        content = content.replace(f"url({rel})", f"url({https_url})")

    # Upload 2.35:1 cover image
    cov = Image.open(args.cover).convert("RGB").resize((900, 383), Image.Resampling.LANCZOS)
    cbuf = io.BytesIO()
    cov.save(cbuf, "JPEG", quality=92, optimize=True, progressive=True)
    cov_raw = cbuf.getvalue()
    cov_res = multipart_upload(
        f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={access_token}&type=image",
        "media", "cover_900x383.jpg", "image/jpeg", cov_raw
    )
    if "media_id" not in cov_res:
        raise RuntimeError(f"cover upload failed: {cov_res}")
    thumb_id = cov_res["media_id"]
    print(f"  Uploaded cover ({len(cov_raw)//1024} KB) -> thumb_media_id={thumb_id}")

    # Create draft
    payload = {
        "articles": [{
            "title": args.title,
            "author": args.author,
            "digest": args.digest,
            "content": content,
            "thumb_media_id": thumb_id,
            "need_open_comment": 1,
            "only_fans_can_comment": 0,
        }]
    }
    add_res = http_json(
        f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    if "media_id" not in add_res:
        raise RuntimeError(f"draft/add failed: {add_res}")
    draft_id = add_res["media_id"]
    print(f"Draft created: media_id={draft_id}")

    # Mandatory forensic draft/get verification
    get_res = http_json(
        f"https://api.weixin.qq.com/cgi-bin/draft/get?access_token={access_token}",
        data=json.dumps({"media_id": draft_id}).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    saved_html = get_res["news_item"][0]["content"]
    svgs_sent = len(re.findall(r"<svg\b", content, re.I))
    svgs_kept = len(re.findall(r"<svg\b", saved_html, re.I))
    mmbiz_kept = len(re.findall(r"mmbiz\.qpic\.cn", saved_html, re.I))
    print(f"FORENSIC VERIFICATION: svgs={svgs_kept}/{svgs_sent}, mmbiz_urls={mmbiz_kept}/{len(urls)}")
    assert svgs_kept == svgs_sent, f"SVG loss detected! {svgs_kept}/{svgs_sent}"
    assert mmbiz_kept >= len(urls), f"Image URL loss detected! {mmbiz_kept}/{len(urls)}"
    print("WECHAT DRAFT/GET VERIFICATION: PASS")


if __name__ == "__main__":
    main()
