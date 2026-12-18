<div align="center">

# YouTube One Spider — All-in-One YouTube Data Collection

**Search · Channel Videos · Single Videos · Comments · Creator Discovery**

[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-blue)](https://github.com/mashukui/youtube_one_spider) [![Version](https://img.shields.io/badge/version-v1.0-brightgreen)](https://github.com/mashukui/youtube_one_spider) [![License](https://img.shields.io/badge/license-All%20Rights%20Reserved-red)](LICENSE)

[Product Page](https://mashukui.github.io/youtube_one_spider/) · [Get the App](https://mgnb.pro/product/youtube) · [Video Demo](https://www.bilibili.com/video/BV1oUC1zEEsu/) · [Samples](#sample-downloads) · [Issues](https://github.com/mashukui/youtube_one_spider/issues)

</div>

<p align="center">
  <a href="README.md">简体中文</a> | <a href="README.en.md">English</a>
</p>

> A desktop GUI for YouTube data collection, covering keyword search, channel videos, video details, comments, and creator discovery.
>
> Windows and macOS are supported. No Python environment is required. This repository is used for product information, release distribution, and issue tracking. Production collection, licensing and download implementations are not public; a redacted UI skeleton is provided under `src/`.

## Overview

`youtube_one_spider` is the GitHub project page for **YouTube One Spider v1.0**.

It combines five common YouTube data collection workflows in one desktop application:

| Tab | Purpose | Default Output |
| --- | --- | --- |
| Video Search | Search videos by keyword and date, then collect video details | `ytb搜索视频_<timestamp>.csv` |
| Channel Videos | Collect uploads from one or more channel URLs | `ytb主页视频_<timestamp>.csv` |
| Single Videos | Collect details for video URLs, with optional downloads | `ytb单视频_<timestamp>.csv` |
| Comments | Collect top-level comments and replies | `ytb评论_<timestamp>.xlsx` |
| Creator Discovery | Search channels by keyword, country, and subscriber count, with optional contact enrichment | `ytb红人_<timestamp>.csv` |

Typical use cases include cross-border operations, content research, brand monitoring, public-opinion analysis, and lawful data research.

## Table of Contents

- [Project structure](#project-structure)
- [Features](#features)
- [Screenshots](#screenshots)
- [Sample Downloads](#sample-downloads)
- [Output Fields](#output-fields)
- [Quick Start](#quick-start)
- [Supported Platforms](#supported-platforms)
- [API Keys and Quota](#api-keys-and-quota)
- [Video Downloads](#video-downloads)
- [Pricing](#pricing)
- [License and Activation Rules](#license-and-activation-rules)
- [FAQ](#faq)
- [Changelog](#changelog)
- [Compliance](#%EF%B8%8F-compliance)
- [Get the App](#get-the-app)
- [License](#license)

## Project structure

```text
docs/      GitHub Pages product homepage
  images/  Screenshots shared by the README and product homepage
src/       Redacted UI skeleton (10 Python modules)
examples/  Sample export files
```

Skeleton entry point: [src/youtube_one_spider.py](src/youtube_one_spider.py)

## Features

| Feature | Description |
| --- | --- |
| Five collection modules | Search, channel videos, single videos, comments, and creator discovery in one UI |
| Multiple API keys | Multiple YouTube Data API v3 keys with automatic rotation when quota is exhausted |
| Flexible filters | Date range, keyword, country/region, subscriber range, result limit, and more |
| Rich video details | Views, likes, comments, duration, category, tags, definition, captions, live status, and more |
| Optional downloads | MP4 downloads organized by keyword, channel, or single-video folder |
| Comment controls | Sort by date/popularity, limit results, and include or exclude replies |
| Creator enrichment | Optional About-page scraping for email addresses and social links |
| Local exports | CSV/Excel files are written to the application folder |
| Runtime logs | Logs are stored in `logs/` for troubleshooting |

## Screenshots

### 1. Video Search

Search by keyword and date, then export views, likes, comments, category, tags, definition, captions, live status, and more.

![Video search UI](docs/images/search-ui.jpg)

![Video search results](docs/images/search-result.jpg)

### 2. Channel Videos

Enter channel URLs, filter by date and result count, and collect channel subscriber count, video count, total views, creation date, and country.

![Channel videos UI](docs/images/home-ui.jpg)

![Channel video results](docs/images/home-result.jpg)

### 3. Single Videos

Enter video URLs, collect video details, and optionally download MP4 files.

![Single video UI](docs/images/single-ui.jpg)

![Single video results](docs/images/single-result.jpg)

### 4. Comments

Sort by date or popularity, set a result limit, and choose whether to include replies. The final result is an Excel file; an intermediate CSV is kept in `jsons/`.

![Comment collection UI](docs/images/comment-ui.jpg)

![Comment collection results](docs/images/comment-result.jpg)

### 5. Creator Discovery

Search channels by keyword, filter by country/region and subscriber count, and optionally enrich contact information.

![Creator discovery UI](docs/images/creator-ui.jpg)

![Creator discovery results (email columns redacted)](docs/images/creator-result.jpg)

### 6. API Key Setup and Downloads

Before using Video Search, Channel Videos, Single Videos, or Creator Discovery, add a YouTube Data API v3 key in **Configure Key**.

![Configure Key window](docs/images/config-key.jpg)

Downloaded videos are saved under `videos/` in keyword, channel, or single-video folders.

![Video download UI](docs/images/download-ui.jpg)

![Downloaded video files](docs/images/download-result.jpg)

## Sample Downloads

These five samples come from actual v1.0 exports and keep the original column names and order. The CSV files use UTF-8 with a BOM and can be opened in Excel, WPS Office, or pandas.

| Module | Rows | Columns | Download |
| --- | ---: | ---: | --- |
| Video Search | 20 | 21 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_search_sample.csv) |
| Channel Videos | 20 | 23 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_channel_sample.csv) |
| Single Videos | 11 | 18 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_video_sample.csv) |
| Comments | 16 | 13 | [XLSX](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_comments_sample.xlsx) |
| Creator Discovery | 20 | 25 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_creators_sample.csv) |

Values reflect the collection snapshot. Video and channel descriptions, contact details, and local download paths were redacted. The comments sample omits comment text and author profile links, replaces author names and identifiers, and preserves the original reply relationships.

## Output Fields

> The actual CSV/Excel headers are currently in Chinese. The lists below describe the fields in English.

### Video Search (21 fields)

Keyword, page, video title, video ID, video URL, publish time, duration, views, likes, comments, description, category, tags, definition, captions, live status, channel name, channel ID, channel URL, download status, download file.

### Channel Videos (23 fields)

Channel name, channel ID, channel URL, subscriber count, video count, total channel views, channel creation date, channel country, video title, video ID, video URL, publish time, duration, views, likes, comments, description, tags, category, definition, captions, download status, download file.

### Single Videos (18 fields)

Video ID, video title, video URL, publish time, duration, views, likes, comments, description, tags, category, definition, captions, channel name, channel ID, channel URL, download status, download file.

### Comments (13 fields)

Video URL, comment ID, comment text, relative time, author, author channel ID, likes, reply count, parsed timestamp, formatted time, is reply, parent comment ID, author profile URL.

### Creator Discovery (25 fields)

Search keyword, page, video title, video URL, current video views, channel name, channel URL, channel ID, channel canonical URL, country, country code, subscriber count, video count, total views, channel creation date, channel description, channel keywords, Telegram, WhatsApp, Twitter, Facebook, Instagram, TikTok, email notes, email availability.

## Quick Start

1. Get the desktop app from the [product page](https://mgnb.pro/product/youtube). GitHub Releases will be used for packaged builds.
2. Launch the app and log in. New users can select **Register / Renew**.
3. For Video Search, Channel Videos, Single Videos, or Creator Discovery, open **Configure Key** and add a YouTube Data API v3 key.
4. Select a tab and fill in the keyword, URLs, dates, country, subscriber range, and other parameters.
5. Click **Start** and monitor progress in the log panel.
6. Find the CSV/Excel output in the application folder.

> Comment collection does not require an API key. The other four modules require one.

## Supported Platforms

| Platform | Support |
| --- | --- |
| Windows | Supported. Run the Windows client |
| macOS | Supported. Run the macOS client |

yt-dlp and a static ffmpeg binary are bundled. End users do not need to install Python, yt-dlp, or ffmpeg separately.

## API Keys and Quota

- Uses the YouTube Data API v3. For first-time setup, see [How to get a YouTube Data API v3 key (Chinese)](https://mp.weixin.qq.com/s/cFQ8GM3EK5B448qLWytsBw).
- Multiple keys can be entered, one per line.
- When a key reaches its quota or becomes invalid, the app automatically switches to the next key.
- Keys are stored only in the local hidden configuration and are never uploaded to this repository.
- Keep your keys private and never commit them to a public repository.

## Video Downloads

```text
videos/<keyword>/        Video Search downloads
videos/<channel name>/   Channel Videos downloads
videos/单视频/            Single Videos downloads
```

- MP4 compatibility is preferred.
- H.264 video + AAC audio is preferred.
- File name format: `<video_id>_<video_title>.<extension>`.
- A failed download does not prevent the video details from being written to CSV.
- Make sure you have the necessary rights before downloading or using any video.

## Pricing

| Plan | Duration | Price | Recommended Usage |
| --- | --- | --- | --- |
| Day pass | 1 day | 29 CNY | Trial use or small one-time tasks |
| Monthly pass | 1 month | 149 CNY | Short-term collection needs |
| Quarterly pass | 3 months | 349 CNY | Medium-term collection needs |
| Yearly pass | 1 year | 799 CNY | Long-term stable use |

Purchase page: [https://mgnb.pro/product/youtube](https://mgnb.pro/product/youtube)

## License and Activation Rules

- The software uses account and password login (a phone number and password are provided after purchase). One account can only be used on one computer.
- Only one software instance is allowed on a single computer. Multiple concurrent instances are not supported.
- The software is maintained by the author, and future versions will be published through GitHub Releases.

## FAQ

<details>
<summary>Do I need Python?</summary>

No. The app is packaged as a desktop client for Windows and macOS.

</details>

<details>
<summary>Do I need an API key for comments?</summary>

No. Video Search, Channel Videos, Single Videos, and Creator Discovery require a YouTube Data API v3 key.

</details>

<details>
<summary>Where are the result files?</summary>

They are written to the application folder. Comment results are XLSX files; the intermediate CSV is in `jsons/`. Downloaded videos are in `videos/`.

</details>

<details>
<summary>What if my API quota runs out?</summary>

Add multiple API keys in **Configure Key**. The app rotates to the next available key automatically.

</details>

<details>
<summary>What if a video download fails?</summary>

Check your network/proxy, video availability, and write permissions for the application folder. The video details row is still retained in the CSV.

</details>

<details>
<summary>Do I need to buy again after an update?</summary>

No additional purchase is required while your license is valid. See the purchase page for details.

</details>

## Changelog

| Version | Date | Notes |
| --- | --- | --- |
| v1.0 | 2026-12-14 | Initial release: five collection modules, multi-key rotation, video downloads with bundled ffmpeg, comment reply filtering, and creator contact enrichment |

## ⚠️ Compliance

This software is intended for lawful data analysis, learning, research, and authorized business use. Users are responsible for complying with the YouTube Terms of Service, API Services Terms, privacy policies, and applicable laws.

Do not use this software for:

- High-frequency, malicious, or disruptive requests;
- Unauthorized collection, distribution, or sale of personal data;
- Infringement of platform, channel, author, or user rights;
- Any use that violates applicable laws or platform policies.

Users are responsible for their own use of the software.

## Get the App

- Product page / purchase: https://mgnb.pro/product/youtube
- GitHub Releases: https://github.com/mashukui/youtube_one_spider/releases
- WeChat official account: `老男孩的平凡之路` — reply **`油管`** for the latest version

## License

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.

This is commercial software protected by copyright law. Without written authorization from the author, no individual or organization may copy, distribute, publish, reverse engineer, decompile, disassemble, resell, or otherwise commercially exploit this software.

Contact the author for licensing.

---

<div align="center">

More collection tools (Douyin / Xiaohongshu / Weibo / Kuaishou / YouTube): <a href="https://mgnb.pro">马哥数据采集工坊 (mgnb.pro)</a>

</div>
