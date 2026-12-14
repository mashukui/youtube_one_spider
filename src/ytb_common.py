"""Shared utilities and API client skeleton.

The real project uses requests, pandas, quota-aware API key rotation and
response caching. Those implementations are intentionally omitted here.

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.
"""

from __future__ import annotations

import json
import logging
import re
import time
from datetime import datetime
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_WAIT_SEC = 2.0


class AllKeysUnavailable(RuntimeError):
    """Raised by the production client when every configured key is unusable."""


def timestamp_str() -> str:
    return datetime.now().strftime("%Y%m%d%H%M%S")


def extract_video_id(value: str) -> str:
    """Extract a YouTube video id from common public URL formats."""
    text = (value or "").strip()
    if not text:
        return ""
    if "youtu.be/" in text:
        return text.split("youtu.be/", 1)[1].split("?")[0].split("&")[0].strip("/")
    match = re.search(r"(?:[?&]v=|/shorts/|/embed/)([A-Za-z0-9_-]{6,})", text)
    if match:
        return match.group(1)
    return text if re.fullmatch(r"[A-Za-z0-9_-]{6,}", text) else ""


def extract_channel_ref(value: str) -> tuple[str, str]:
    """Return (kind, value) for channel, handle, custom and legacy URLs."""
    text = (value or "").strip().rstrip("/")
    match = re.search(r"youtube\.com/channel/(UC[A-Za-z0-9_-]+)", text)
    if match:
        return "channel_id", match.group(1)
    match = re.search(r"youtube\.com/@([A-Za-z0-9._-]+)", text)
    if match:
        return "handle", "@" + match.group(1)
    match = re.search(r"youtube\.com/(?:c|user)/([A-Za-z0-9._-]+)", text)
    if match:
        return "legacy", match.group(1)
    return "unknown", text


def short_text(value, limit: int = 50) -> str:
    text = str(value or "").replace("\n", " ").strip()
    return text if len(text) <= limit else text[: max(0, limit - 1)] + "…"


def build_category_name_map(client, details_map, tk_show=None) -> dict:
    """[专有代码已移除] 原实现会批量请求 videoCategories 并建立分类名映射。"""
    if tk_show:
        tk_show("[专有代码已移除] 分类名称映射需要专有实现")
    return {}


def load_app_settings(path=None) -> dict:
    config_path = Path(path) if path else BASE_DIR / "config.demo.json"
    try:
        payload = json.loads(config_path.read_text(encoding="utf-8"))
        return payload if isinstance(payload, dict) else {}
    except (OSError, ValueError):
        return {}


def save_app_settings(settings: dict, path=None) -> None:
    config_path = Path(path) if path else BASE_DIR / "config.demo.json"
    config_path.write_text(
        json.dumps(settings, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_api_config(path=None) -> list[str]:
    """[专有代码已移除] 原实现读取隐藏配置并校验多个 API Key。"""
    settings = load_app_settings(path)
    keys = settings.get("api_keys", [])
    return [str(key).strip() for key in keys if str(key).strip()]


class YouTubeApiClient:
    """Public API client shape; no network calls are implemented."""

    def __init__(self, api_keys, logger=None, ui_log_func=None,
                 key_index_change_func=None, **kwargs):
        self.api_keys = [str(key).strip() for key in (api_keys or []) if str(key).strip()]
        self.logger = logger or logging.getLogger(__name__)
        self.ui_log_func = ui_log_func
        self.key_index_change_func = key_index_change_func
        self.current_index = 0 if self.api_keys else None

    @property
    def api_key(self):
        return self.api_keys[self.current_index] if self.current_index is not None else ""

    def _show_message(self, message: str) -> None:
        self.logger.info(message)
        if self.ui_log_func:
            self.ui_log_func(message)

    def _request(self, endpoint: str, params: dict):
        """[专有代码已移除] 原实现负责请求、配额检测和 Key 轮换。"""
        raise NotImplementedError("API request implementation is not public")

    def search_videos(self, keyword, page_token=None, max_results=50, region_code=None,
                      published_after=None, published_before=None, order="relevance"):
        self._show_message("[专有代码已移除] search_videos 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")

    def get_channels(self, channel_ids):
        self._show_message("[专有代码已移除] get_channels 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")

    def get_videos(self, video_ids, part="snippet,statistics"):
        self._show_message("[专有代码已移除] get_videos 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")

    def get_regions(self, hl):
        self._show_message("[专有代码已移除] get_regions 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")

    def get_video_categories(self, category_ids, hl="zh-CN"):
        self._show_message("[专有代码已移除] get_video_categories 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")

    def lookup_channels(self, **params):
        self._show_message("[专有代码已移除] lookup_channels 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")

    def search_channel_id(self, query):
        self._show_message("[专有代码已移除] search_channel_id 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")

    def get_playlist_items(self, playlist_id, page_token=""):
        self._show_message("[专有代码已移除] get_playlist_items 需要专有实现")
        raise NotImplementedError("YouTube API collection is not public")


class Log_week:
    def get_logger(self):
        logger = logging.getLogger("youtube_one_spider.skeleton")
        if logger.handlers:
            return logger
        logger.setLevel(logging.DEBUG)
        formatter = logging.Formatter(
            "[%(asctime)s-%(filename)s][%(funcName)s-%(lineno)d]--%(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        stream = logging.StreamHandler()
        stream.setFormatter(formatter)
        log_dir = BASE_DIR / "logs"
        log_dir.mkdir(exist_ok=True)
        file_handler = TimedRotatingFileHandler(
            log_dir / time.strftime("%Y-%m-%d.log"),
            when="MIDNIGHT",
            backupCount=7,
            encoding="utf-8",
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(stream)
        logger.addHandler(file_handler)
        return logger


def append_log(text_widget, message: str, max_lines: int = 3000) -> None:
    if text_widget is None:
        return
    try:
        text_widget.insert("end", message + "\n")
        text_widget.see("end")
        lines = int(text_widget.index("end-1c").split(".")[0])
        if lines > max_lines:
            text_widget.delete("1.0", f"{lines - max_lines}.0")
    except Exception:
        pass
