"""Reusable Tkinter widgets and dialogs for the public UI skeleton.

Complex production behavior (calendar navigation, country data, API key
validation) is intentionally reduced here.

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.
"""

from __future__ import annotations

import json
import threading
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

BASE_DIR = Path(__file__).resolve().parent


class MyThread(threading.Thread):
    """Run a callable in a daemon thread, matching the production wrapper shape."""

    def __init__(self, func, *args):
        super().__init__(daemon=True)
        self.func = func
        self.args = args
        self.start()

    def run(self):
        self.func(*self.args)


def validate_date_format(date_str: str, label_name: str, allow_empty: bool = False) -> bool:
    """Validate YYYY-MM-DD. The production version raises detailed UI errors."""
    value = (date_str or "").strip()
    if not value:
        return allow_empty
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def compare_start_end_dates(start_str: str, end_str: str, label_start: str, label_end: str) -> bool:
    """Return True when both dates are empty or start <= end."""
    start = (start_str or "").strip()
    end = (end_str or "").strip()
    if not start or not end:
        return True
    try:
        return datetime.strptime(start, "%Y-%m-%d") <= datetime.strptime(end, "%Y-%m-%d")
    except ValueError:
        return False


class DatePickerEntry(ttk.Entry):
    """Skeleton date field; production version opens a tkcalendar popup."""

    def __init__(self, master=None, **kw):
        super().__init__(master, **kw)
        self.bind("<Button-1>", lambda _event: self.drop_down())

    def drop_down(self) -> None:
        messagebox.showinfo(
            "日期选择",
            "公开骨架使用 YYYY-MM-DD 文本输入。\n日历弹窗属于生产 UI 实现。",
            parent=self,
        )


class CountryPickerDialog(tk.Toplevel):
    """Small multi-select country dialog used only to demonstrate the flow."""

    def __init__(self, parent, options, selected_codes, on_confirm):
        super().__init__(parent)
        self.title("选择国家/地区")
        self.geometry("360x430")
        self.transient(parent)
        self.on_confirm = on_confirm
        self.options = list(options or [])
        self.selected = set(selected_codes or [])

        ttk.Label(self, text="搜索并多选国家/地区", padding=10).pack(anchor="w")
        self.query_var = tk.StringVar()
        search = ttk.Entry(self, textvariable=self.query_var)
        search.pack(fill="x", padx=10)
        self.listbox = tk.Listbox(self, selectmode="extended", exportselection=False)
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)
        self.query_var.trace_add("write", lambda *_args: self._render())
        self._render()

        actions = ttk.Frame(self, padding=(10, 0, 10, 10))
        actions.pack(fill="x")
        ttk.Button(actions, text="取消", command=self.destroy).pack(side="right")
        ttk.Button(actions, text="确定", command=self._confirm).pack(side="right", padx=6)

    def _render(self) -> None:
        query = self.query_var.get().strip().lower()
        self.listbox.delete(0, "end")
        for item in self.options:
            if not query or query in item.lower():
                self.listbox.insert("end", item)

    def _confirm(self) -> None:
        selected = [self.listbox.get(i) for i in self.listbox.curselection()]
        if self.on_confirm:
            self.on_confirm(selected)
        self.destroy()


class SettingsWindow(tk.Toplevel):
    """Local demo settings window; no network validation is performed."""

    def __init__(self, parent, on_saved=None):
        super().__init__(parent)
        self.title("配置 Key - 骨架")
        self.geometry("560x360")
        self.transient(parent)
        self.on_saved = on_saved
        self.config_path = BASE_DIR / "config.demo.json"

        ttk.Label(
            self,
            text="YouTube Data API v3 Key（一行一个，仅保存到本地演示配置）",
            padding=(14, 14, 14, 6),
        ).pack(anchor="w")
        self.text = tk.Text(self, height=11, wrap="none")
        self.text.pack(fill="both", expand=True, padx=14)
        self._load()

        actions = ttk.Frame(self, padding=14)
        actions.pack(fill="x")
        ttk.Button(actions, text="取消", command=self.destroy).pack(side="right")
        ttk.Button(actions, text="保存演示配置", command=self.save).pack(side="right", padx=8)

    def _load(self) -> None:
        try:
            payload = json.loads(self.config_path.read_text(encoding="utf-8"))
            keys = payload.get("api_keys", [])
            self.text.insert("1.0", "\n".join(keys))
        except (OSError, ValueError):
            pass

    def save(self) -> None:
        keys = [line.strip() for line in self.text.get("1.0", "end").splitlines() if line.strip()]
        self.config_path.write_text(
            json.dumps({"api_keys": keys}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        messagebox.showinfo("提示", "已保存本地演示配置。\n公开骨架不包含真实 Key 校验。", parent=self)
        if self.on_saved:
            self.on_saved(len(keys))
        self.destroy()


class PlaceholderEntry(tk.Entry):
    def __init__(self, master=None, placeholder="", **kw):
        super().__init__(master, **kw)
        self.placeholder = placeholder
        self.placeholder_color = "grey"
        self.normal_color = self.cget("fg")
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)
        self._show_placeholder()

    def _show_placeholder(self):
        if not super().get():
            super().insert(0, self.placeholder)
            self.config(fg=self.placeholder_color)

    def _on_focus_in(self, _event=None):
        if super().get() == self.placeholder:
            super().delete(0, "end")
            self.config(fg=self.normal_color)

    def _on_focus_out(self, _event=None):
        if not super().get():
            self._show_placeholder()

    def get_value(self) -> str:
        value = super().get()
        return "" if value == self.placeholder else value


class PlaceholderText(tk.Text):
    def __init__(self, master=None, placeholder="", **kw):
        super().__init__(master, **kw)
        self.placeholder = placeholder
        self._show_placeholder()
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)

    def _show_placeholder(self):
        if not super().get("1.0", "end-1c"):
            super().insert("1.0", self.placeholder)
            self.config(fg="grey")

    def _on_focus_in(self, _event=None):
        if super().get("1.0", "end-1c") == self.placeholder:
            super().delete("1.0", "end")
            self.config(fg="black")

    def _on_focus_out(self, _event=None):
        if not super().get("1.0", "end-1c"):
            self._show_placeholder()

    def get_value(self) -> str:
        value = super().get("1.0", "end-1c")
        return "" if value == self.placeholder else value
