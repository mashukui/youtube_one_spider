"""YouTube One Spider v1.0 - redacted UI skeleton.

This file is a public, non-production skeleton for architecture reference.
The full login, licensing, API key rotation and collection implementations
are proprietary and are intentionally not included.

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.
"""

from __future__ import annotations

import logging
import webbrowser
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

APP_NAME = "爬油管聚合软件"
APP_VERSION = "v1.0-skeleton"
PRODUCT_URL = "https://mgnb.pro/product/youtube"
DEMO_URL = "https://www.bilibili.com/video/BV1oUC1zEEsu/"
BASE_DIR = Path(__file__).resolve().parent


def ensure_runtime_dirs() -> None:
    for name in ("logs", "jsons", "videos"):
        (BASE_DIR / name).mkdir(parents=True, exist_ok=True)


def get_logger() -> logging.Logger:
    ensure_runtime_dirs()
    logger = logging.getLogger("youtube_one_spider.skeleton")
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(
        "[%(asctime)s-%(filename)s][%(funcName)s-%(lineno)d]--%(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    stream = logging.StreamHandler()
    stream.setFormatter(formatter)
    file_handler = TimedRotatingFileHandler(
        BASE_DIR / "logs" / "skeleton.log",
        when="MIDNIGHT",
        backupCount=7,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(stream)
    logger.addHandler(file_handler)
    return logger


def check_user(username: str, password: str) -> bool:
    """[专有代码已移除] 原实现通过远程授权服务校验账号和机器码。

    公开骨架只接受任意非空账号密码，用于演示界面流程。
    """
    return bool(username.strip() and password.strip())


def open_url(url: str) -> None:
    webbrowser.open(url, new=0)


def show_about(parent: tk.Misc) -> None:
    messagebox.showinfo(
        "关于软件",
        f"{APP_NAME} {APP_VERSION}\n\n"
        "公开仓库提供脱敏界面骨架，用于展示模块结构。\n"
        "完整采集、授权和下载实现暂不公开。\n\n"
        "软件获取：公众号 老男孩的平凡之路",
        parent=parent,
    )


def show_agreement(parent: tk.Misc) -> None:
    messagebox.showinfo(
        "使用协议",
        "本骨架仅用于学习和界面结构参考，不包含生产采集逻辑。\n\n"
        "使用任何数据采集工具时，请遵守 YouTube 服务条款、API 条款、"
        "版权、隐私政策和当地法律法规。禁止将工具用于侵权、恶意请求或"
        "未经授权采集个人敏感信息。",
        parent=parent,
    )


def create_login_root() -> None:
    ensure_runtime_dirs()
    root = tk.Tk()
    root.title(f"{APP_NAME} {APP_VERSION} | 马哥python说")
    root.geometry("430x350")
    root.resizable(False, False)

    header = ttk.Frame(root, padding=(24, 24, 24, 10))
    header.pack(fill="x")
    ttk.Label(header, text="用户登录", font=("Helvetica", 20, "bold")).pack()
    ttk.Label(
        header,
        text="公开骨架 · 演示登录，不连接真实授权服务",
        foreground="#777",
    ).pack(pady=(5, 0))

    form = ttk.Frame(root, padding=(30, 10, 30, 0))
    form.pack(fill="x")
    ttk.Label(form, text="账号:").grid(row=0, column=0, sticky="w", pady=8)
    entry_username = ttk.Entry(form, width=28)
    entry_username.grid(row=0, column=1, sticky="ew", pady=8)
    ttk.Label(form, text="密码:").grid(row=1, column=0, sticky="w", pady=8)
    entry_password = ttk.Entry(form, width=28, show="*")
    entry_password.grid(row=1, column=1, sticky="ew", pady=8)
    form.columnconfigure(1, weight=1)

    def login() -> None:
        username = entry_username.get().strip()
        password = entry_password.get().strip()
        if not check_user(username, password):
            messagebox.showwarning("提示", "骨架演示请输入非空账号和密码。", parent=root)
            return
        messagebox.showinfo(
            "登录成功",
            "已进入骨架界面。\n该版本不执行真实采集。",
            parent=root,
        )
        root.destroy()
        create_spider_root()

    buttons = ttk.Frame(root, padding=(30, 16, 30, 0))
    buttons.pack(fill="x")
    ttk.Button(buttons, text="登录", command=login).pack(side="left", expand=True, fill="x", padx=(0, 5))
    ttk.Button(buttons, text="退出", command=root.destroy).pack(side="left", expand=True, fill="x", padx=(5, 0))

    links = ttk.Frame(root, padding=(30, 12, 30, 0))
    links.pack(fill="x")
    ttk.Button(
        links,
        text="注册 / 续费",
        command=lambda: open_url(PRODUCT_URL),
    ).pack(side="left")
    ttk.Button(
        links,
        text="查看演示",
        command=lambda: open_url(DEMO_URL),
    ).pack(side="right")

    footer = ttk.Frame(root, padding=(30, 18, 30, 10))
    footer.pack(fill="x", side="bottom")
    ttk.Button(footer, text="关于", command=lambda: show_about(root)).pack(side="left")
    ttk.Button(footer, text="使用协议", command=lambda: show_agreement(root)).pack(side="right")

    root.bind("<Return>", lambda _event: login())
    root.mainloop()


def create_spider_root() -> None:
    ensure_runtime_dirs()
    from ytb_ui_tabs import YtbSpiderTool

    root = tk.Tk()
    YtbSpiderTool(root)
    root.mainloop()


if __name__ == "__main__":
    create_login_root()
