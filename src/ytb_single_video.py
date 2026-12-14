"""Single-video detail collector skeleton.

Production implementation: parse video ids, request details, write CSV and
optionally download MP4 files.

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.
"""

from __future__ import annotations

import logging

from ytb_common import timestamp_str
from ytb_downloader import YtbDownloadManager


class YtbSingleVideoSpider:
    HEADER = [
        "视频id", "视频标题", "视频链接", "发布时间", "视频时长",
        "播放数", "点赞数", "评论数", "视频简介", "标签", "分类", "清晰度",
        "是否有字幕", "频道名称", "频道id", "频道链接",
        "下载状态", "下载文件",
    ]

    def __init__(self, video_url_list, download_enabled, txt_msglist, logger):
        self.video_url_list = video_url_list or []
        self.download_enabled = bool(download_enabled)
        self.txt_msglist = txt_msglist
        self.logger = logger or logging.getLogger(__name__)
        self.current_api_key_index = None
        self.result_file = f"ytb单视频_{timestamp_str()}.csv"
        self.downloader = YtbDownloadManager(download_enabled, self.tk_show, logger)

    def tk_show(self, context: str) -> None:
        self.logger.info(context)
        if self.txt_msglist is not None:
            self.txt_msglist.insert("end", context + "\n")
            self.txt_msglist.see("end")

    def set_current_api_key_index(self, key_index) -> None:
        self.current_api_key_index = key_index

    def _init_csv(self) -> None:
        """[专有代码已移除] 原实现创建单视频 CSV 表头。"""
        pass

    def spider(self) -> None:
        """[专有代码已移除] 原实现解析链接、请求详情并调用下载器。"""
        self.tk_show("[专有代码已移除] 单视频采集需要专有实现")
