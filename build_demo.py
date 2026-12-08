#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 panel.py 的界面和 examples/demo.json 打包成 GitHub Pages 静态演示。

用法:
    python3 build_demo.py

产物:
    docs/index.html   静态演示页（只读，操作会提示演示模式）
    docs/icon.png     页面图标
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

import panel  # noqa: E402
import subs as S  # noqa: E402

DEMO_FILE = os.path.join(ROOT, "examples", "demo.json")
DOCS = os.path.join(ROOT, "docs")

DEMO_CSS = """
.demo-note{display:flex;justify-content:center;align-items:center;gap:8px;flex-wrap:wrap;
  background:rgba(91,140,255,.12);border:1px solid #2b3d63;color:#b9c8e8;font-size:12px;
  padding:7px 12px;border-radius:10px;margin-bottom:12px}
.demo-note a{color:#8fb0ff;text-decoration:none}
.demo-note a:hover{text-decoration:underline}
"""

DEMO_BANNER = (
    '<div class="demo-note"><span>🌐 演示站点 · 示例数据，所有修改不会保存</span>'
    '<a href="https://github.com/gty198/subs-butler" target="_blank" '
    'rel="noopener">GitHub</a></div>'
)


def main():
    S.STORE = DEMO_FILE
    panel.load_settings = lambda: dict(panel.DEFAULT_SETTINGS)

    payload = panel.build_payload()
    payload["file"] = "examples/demo.json"

    page = panel.PAGE
    page = page.replace("%%CURRENCY_OPTIONS%%", panel.currency_options())
    page = page.replace("%%DEFAULT_CURRENCY%%", panel.DEFAULT_SETTINGS["currency"])
    page = page.replace('href="/icon.png"', 'href="icon.png"')
    page = page.replace("</style>", DEMO_CSS + "</style>", 1)
    page = page.replace("<body><div class=\"wrap\">",
                        "<body><div class=\"wrap\">\n" + DEMO_BANNER, 1)
    page = page.replace("数据存于本机 subscriptions.json，", "演示数据仅用于展示，")
    page = page.replace("面板和命令行 subs.py 共用同一份数据",
                        "开源版：github.com/gty198/subs-butler")

    data_js = ("<script>window.__DEMO_DATA__ = " +
               json.dumps(payload, ensure_ascii=False) + ";</script>\n")
    page = page.replace("<script>\nlet DATA=null",
                        data_js + "<script>\nlet DATA=null", 1)

    os.makedirs(DOCS, exist_ok=True)
    index = os.path.join(DOCS, "index.html")
    with open(index, "w", encoding="utf-8") as f:
        f.write(page)
    with open(os.path.join(DOCS, "icon.png"), "wb") as f:
        f.write(panel.icon_png(180))

    print("built %s (%d bytes, %d subscriptions)" %
          (index, len(page.encode("utf-8")), len(payload["rows"])))


if __name__ == "__main__":
    main()
