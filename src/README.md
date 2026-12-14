# 骨架代码

本目录提供 `youtube_one_spider` 的**脱敏界面与模块骨架**，用于展示项目结构，不是完整软件。

## 文件

```text
youtube_one_spider.py   登录窗口与程序入口
ytb_ui_widgets.py       通用 Tkinter 控件与配置窗口
ytb_ui_tabs.py          五个功能 Tab
ytb_common.py           公共工具与 API 客户端接口
ytb_search_spider.py    搜索视频采集接口
ytb_home_video.py       主页视频采集接口
ytb_single_video.py     单视频采集接口
ytb_cmt_spider.py       评论采集接口
youtube_user.py         红人采集接口
ytb_downloader.py       视频下载接口
```

## 运行

```bash
python3 src/youtube_one_spider.py
```

登录窗接受任意非空账号密码，仅用于演示界面流程。

## 说明

- 五个 Tab 可以打开，但点击“开始执行”只会输出脱敏提示；
- 不包含真实 API 请求、分页、解析、授权、Key 轮换、下载或联系方式补抓；
- 不包含任何 API Key、数据库密码、授权服务器地址或用户数据；
- 完整实现不公开。

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.
