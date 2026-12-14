"""Five-tab Tkinter UI skeleton for YouTube One Spider.

The production tabs contain collection controls and task wiring. This public
version keeps the overall layout and replaces task execution with safe output.

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from ytb_ui_widgets import (
    CountryPickerDialog,
    DatePickerEntry,
    MyThread,
    PlaceholderEntry,
    SettingsWindow,
)

APP_NAME = "爬油管聚合软件"
APP_VERSION = "v1.0-skeleton"
PRODUCT_URL = "https://mgnb.pro/product/youtube"
DEMO_URL = "https://www.bilibili.com/video/BV1oUC1zEEsu/"


class YtbSpiderTool:
    """Main window skeleton with five tabs and a shared log panel."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(f"{APP_NAME} {APP_VERSION} | 马哥python说")
        self.root.minsize(920, 700)
        self.logger = None
        self.download_var = tk.BooleanVar(value=False)
        self.create_menu()
        self.create_tabs()
        self.create_log_area()
        self.create_bottom_info()
        self._append_log("骨架启动成功：此版本不执行真实采集。")

    def create_menu(self) -> None:
        menu = tk.Menu(self.root)
        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="配置Key", command=self.open_settings)
        file_menu.add_separator()
        file_menu.add_command(label="查看演示", command=lambda: self._open(DEMO_URL))
        file_menu.add_command(label="关于软件", command=self.show_about)
        file_menu.add_command(label="使用协议", command=self.show_agreement)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.destroy)
        menu.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menu)

    def create_tabs(self) -> None:
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill="both", padx=10, pady=(10, 4))
        self.tab_search = ttk.Frame(self.notebook)
        self.tab_home = ttk.Frame(self.notebook)
        self.tab_single = ttk.Frame(self.notebook)
        self.tab_comment = ttk.Frame(self.notebook)
        self.tab_creator = ttk.Frame(self.notebook)
        for tab, title in (
            (self.tab_search, "搜索视频"),
            (self.tab_home, "主页视频"),
            (self.tab_single, "单视频"),
            (self.tab_comment, "采集评论"),
            (self.tab_creator, "采集红人"),
        ):
            self.notebook.add(tab, text=title)
        self.init_tab_search()
        self.init_tab_home_video()
        self.init_tab_single_video()
        self.init_tab_comment()
        self.init_tab_user()

    def _tab_body(self, tab: ttk.Frame, title: str, description: str) -> ttk.Frame:
        body = ttk.Frame(tab, padding=16)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text=title, font=("Helvetica", 16, "bold")).pack(anchor="w")
        ttk.Label(body, text=description, foreground="#666").pack(anchor="w", pady=(3, 14))
        # Keep the form in its own frame: headers use pack(), fields use grid().
        form = ttk.Frame(body)
        form.pack(fill="both", expand=True)
        return form

    def _field(self, parent, row: int, label: str, widget) -> None:
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=5, padx=(0, 12))
        widget.grid(row=row, column=1, sticky="ew", pady=5)
        parent.columnconfigure(1, weight=1)

    def _run_button(self, parent, command) -> None:
        ttk.Button(parent, text="开始执行", command=command).grid(
            row=20, column=1, sticky="e", pady=(18, 0)
        )

    def init_tab_search(self) -> None:
        body = self._tab_body(self.tab_search, "搜索视频", "关键词、日期和数量筛选（骨架）")
        self.search_keyword = ttk.Entry(body)
        self.search_start = DatePickerEntry(body)
        self.search_end = DatePickerEntry(body)
        self.search_limit = ttk.Entry(body)
        self._field(body, 0, "关键词：", self.search_keyword)
        self._field(body, 1, "开始日期：", self.search_start)
        self._field(body, 2, "结束日期：", self.search_end)
        self._field(body, 3, "前几条：", self.search_limit)
        ttk.Checkbutton(body, text="同时下载视频（骨架不执行）", variable=self.download_var).grid(
            row=4, column=1, sticky="w", pady=6
        )
        self._run_button(body, lambda: self.task_search(self.txt_msglist))

    def init_tab_home_video(self) -> None:
        body = self._tab_body(self.tab_home, "主页视频", "批量博主主页链接（骨架）")
        self.home_links = tk.Text(body, height=8, wrap="none")
        self._field(body, 0, "主页链接：", self.home_links)
        self.home_limit = ttk.Entry(body)
        self._field(body, 1, "前几条：", self.home_limit)
        self._run_button(body, lambda: self.task_channel_video(self.txt_msglist))

    def init_tab_single_video(self) -> None:
        body = self._tab_body(self.tab_single, "单视频", "批量视频链接（骨架）")
        self.single_links = tk.Text(body, height=8, wrap="none")
        self._field(body, 0, "视频链接：", self.single_links)
        ttk.Checkbutton(body, text="同时下载视频（骨架不执行）", variable=self.download_var).grid(
            row=1, column=1, sticky="w", pady=6
        )
        self._run_button(body, lambda: self.task_single_video(self.txt_msglist))

    def init_tab_comment(self) -> None:
        body = self._tab_body(self.tab_comment, "采集评论", "评论数量、排序和二级评论（骨架）")
        self.comment_links = tk.Text(body, height=8, wrap="none")
        self.comment_limit = ttk.Entry(body)
        self.comment_order = ttk.Combobox(body, values=("按时间", "按热门"), state="readonly")
        self.comment_order.current(0)
        self.include_replies = tk.BooleanVar(value=False)
        self._field(body, 0, "视频链接：", self.comment_links)
        self._field(body, 1, "每个视频数量：", self.comment_limit)
        self._field(body, 2, "排序方式：", self.comment_order)
        ttk.Checkbutton(body, text="包含二级评论", variable=self.include_replies).grid(
            row=3, column=1, sticky="w", pady=6
        )
        self._run_button(body, lambda: self.task_comment(self.txt_msglist))

    def init_tab_user(self) -> None:
        body = self._tab_body(self.tab_creator, "采集红人", "关键词、国家和粉丝数筛选（骨架）")
        self.creator_keyword = ttk.Entry(body)
        self.creator_country = PlaceholderEntry(body, placeholder="例如：US, GB, CA")
        self.creator_min = ttk.Entry(body)
        self.creator_max = ttk.Entry(body)
        self.creator_limit = ttk.Entry(body)
        self.creator_enrich = tk.BooleanVar(value=False)
        self._field(body, 0, "关键词：", self.creator_keyword)
        self._field(body, 1, "国家/地区：", self.creator_country)
        self._field(body, 2, "粉丝数最小值：", self.creator_min)
        self._field(body, 3, "粉丝数最大值：", self.creator_max)
        self._field(body, 4, "前几条：", self.creator_limit)
        ttk.Checkbutton(body, text="补抓公开联系方式（骨架不执行）", variable=self.creator_enrich).grid(
            row=5, column=1, sticky="w", pady=6
        )
        ttk.Button(body, text="选择国家", command=self._open_country_picker).grid(
            row=6, column=1, sticky="w", pady=4
        )
        self._run_button(body, lambda: self.task_user(self.txt_msglist))

    def _open_country_picker(self) -> None:
        options = ["US 美国", "GB 英国", "CA 加拿大", "AU 澳大利亚", "DE 德国", "FR 法国"]
        CountryPickerDialog(self.root, options, [], lambda selected: self.creator_country.delete(0, "end") or self.creator_country.insert(0, ", ".join(selected)))

    def create_log_area(self) -> None:
        frame = ttk.LabelFrame(self.root, text="运行日志（公开骨架）", padding=8)
        frame.pack(fill="both", expand=True, padx=10, pady=6)
        self.txt_msglist = tk.Text(frame, height=9, state="normal", wrap="word")
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.txt_msglist.yview)
        self.txt_msglist.configure(yscrollcommand=scrollbar.set)
        self.txt_msglist.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_bottom_info(self) -> None:
        footer = ttk.Frame(self.root, padding=(10, 2, 10, 8))
        footer.pack(fill="x")
        ttk.Label(
            footer,
            text="免责声明：仅用于合法合规的数据研究和授权业务；骨架版本不执行采集。",
            foreground="#b00020",
        ).pack(side="left")
        ttk.Label(
            footer,
            text="@马哥python说 All rights reserved.",
            foreground="#888",
        ).pack(side="right")

    def _append_log(self, message: str) -> None:
        self.txt_msglist.configure(state="normal")
        self.txt_msglist.insert("end", f"{message}\n")
        self.txt_msglist.see("end")
        self.txt_msglist.configure(state="disabled")

    def _removed(self, module: str, txt_msglist) -> None:
        message = f"[专有代码已移除] {module}需要专有实现，公开骨架不执行真实采集。"
        if txt_msglist is not None:
            self._append_log(message)

    def task_search(self, txt_msglist) -> None:
        self._removed("搜索视频采集", txt_msglist)

    def task_user(self, txt_msglist) -> None:
        self._removed("采集红人", txt_msglist)

    def task_comment(self, txt_msglist) -> None:
        self._removed("评论采集", txt_msglist)

    def task_single_video(self, txt_msglist) -> None:
        self._removed("单视频采集", txt_msglist)

    def task_channel_video(self, txt_msglist) -> None:
        self._removed("主页视频采集", txt_msglist)

    def open_settings(self) -> None:
        SettingsWindow(self.root, lambda count: self._append_log(f"演示配置已保存，共 {count} 行。"))

    def _open(self, url: str) -> None:
        import webbrowser
        webbrowser.open(url, new=0)

    def show_about(self) -> None:
        messagebox.showinfo("关于软件", f"{APP_NAME} {APP_VERSION}\n\n公开骨架，不含完整采集实现。", parent=self.root)

    def show_agreement(self) -> None:
        messagebox.showinfo(
            "使用协议",
            "请遵守平台条款、版权和隐私法规，仅用于合法合规场景。",
            parent=self.root,
        )
