<div align="center">

# YouTube 聚合采集软件 · youtube_one_spider

**搜索视频 / 主页视频 / 单视频 / 采集评论 / 采集红人**

[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-blue)](https://github.com/mashukui/youtube_one_spider) [![Version](https://img.shields.io/badge/version-v1.0-brightgreen)](https://github.com/mashukui/youtube_one_spider) [![License](https://img.shields.io/badge/license-All%20Rights%20Reserved-red)](LICENSE)

[产品主页](https://mashukui.github.io/youtube_one_spider/) · [获取软件](https://mgnb.pro/product/youtube) · [使用演示](https://www.bilibili.com/video/BV1oUC1zEEsu/) · [示例数据](#示例数据下载) · [问题反馈](https://github.com/mashukui/youtube_one_spider/issues)

</div>

<p align="center">
  <a href="README.md">简体中文</a> | <a href="README.en.md">English</a>
</p>

> 面向 YouTube 数据采集场景的桌面 GUI 工具，支持关键词搜索、频道主页、视频详情、评论和红人信息采集。
>
> 支持 Windows / macOS，下载后免配置 Python 环境；本仓库用于软件介绍、版本发布和问题反馈。完整采集、授权和下载实现不公开，`src/` 提供脱敏界面骨架。

## 软件简介

`youtube_one_spider` 是「爬油管聚合软件 v1.0」的 GitHub 项目主页。

软件把原本分散的 YouTube 数据采集能力合并到一个桌面程序中，通过 5 个 Tab 完成：

| Tab | 用途 | 默认输出 |
| --- | --- | --- |
| 搜索视频 | 按关键词、日期采集视频搜索结果和视频详情 | `ytb搜索视频_时间戳.csv` |
| 主页视频 | 按博主主页链接批量采集上传视频 | `ytb主页视频_时间戳.csv` |
| 单视频 | 按视频链接批量采集视频详情，可选下载 | `ytb单视频_时间戳.csv` |
| 采集评论 | 按视频链接采集一级/二级评论 | `ytb评论_时间戳.xlsx` |
| 采集红人 | 按关键词、国家、粉丝数筛选博主，补充联系方式 | `ytb红人_时间戳.csv` |

适合跨境运营、内容分析、舆情研究、竞品监测和数据研究等合法合规场景。

## 目录

- [项目结构](#项目结构)
- [功能概览](#功能概览)
- [界面与结果](#界面与结果)
- [示例数据下载](#示例数据下载)
- [输出字段](#输出字段)
- [快速开始](#快速开始)
- [演示视频](#演示视频)
- [支持系统](#支持系统)
- [API Key 与配额](#api-key-与配额)
- [视频下载](#视频下载)
- [价格说明](#价格说明)
- [授权规则](#授权规则)
- [常见问题](#常见问题)
- [更新日志](#更新日志)
- [合规声明](#%EF%B8%8F-%E5%90%88%E8%A7%84%E5%A3%B0%E6%98%8E)
- [获取软件](#获取软件)
- [License](#license)

## 项目结构

```text
docs/       GitHub Pages 产品主页
  images/   README 与产品主页共用截图
src/        脱敏界面骨架（10 个 Python 模块）
examples/   采集结果示例
```

界面骨架入口：[src/youtube_one_spider.py](src/youtube_one_spider.py)

## 功能概览

| 功能 | 说明 |
| --- | --- |
| 五个采集模块 | 搜索视频、主页视频、单视频、评论、红人集中在一个界面 |
| 多 API Key | 支持多个 YouTube Data API v3 Key，额度用尽自动轮换 |
| 精细筛选 | 日期范围、关键词、国家/地区、粉丝数、前几条等 |
| 视频详情 | 标题、播放、点赞、评论、时长、分类、标签、清晰度、字幕、直播状态等 |
| 视频下载 | 可选下载 MP4，自动按关键词/博主/单视频分目录 |
| 评论筛选 | 支持按日期/热门排序、采集数量、二级评论包含/不包含 |
| 红人补抓 | 可选访问频道 About 页，补充邮箱和社媒链接 |
| 本地导出 | CSV/Excel 生成在当前软件目录，支持 Excel/WPS/pandas 处理 |
| 运行日志 | `logs/` 记录运行过程，便于排查问题 |

## 界面与结果

### 1. 搜索视频

按关键词、日期采集视频搜索结果，导出播放、点赞、评论、分类、标签、清晰度、字幕、直播状态等字段。

![搜索视频界面](docs/images/search-ui.jpg)

![搜索视频结果](docs/images/search-result.jpg)

### 2. 主页视频

批量输入博主主页链接，按日期和前几条筛选，并补充博主粉丝数、视频总数、总播放量、注册日期和国家。

![主页视频界面](docs/images/home-ui.jpg)

![主页视频结果](docs/images/home-result.jpg)

### 3. 单视频

批量输入视频链接，采集单个视频详情，可选下载 MP4。

![单视频界面](docs/images/single-ui.jpg)

![单视频结果](docs/images/single-result.jpg)

### 4. 采集评论

支持日期/热门排序、采集数量和二级评论筛选。最终结果输出为 Excel，临时 CSV 保存在 `jsons/`。

![采集评论界面](docs/images/comment-ui.jpg)

![采集评论结果](docs/images/comment-result.jpg)

### 5. 采集红人

按关键词搜索博主，支持国家/地区多选、粉丝数筛选和联系方式补抓。

![采集红人界面](docs/images/creator-ui.jpg)

![采集红人结果（邮箱列已脱敏）](docs/images/creator-result.jpg)

### 6. 配置 Key 与视频下载

首次使用搜索视频、主页视频、单视频或采集红人前，需要在【配置Key】中填写 YouTube Data API v3 Key。

![配置Key窗口](docs/images/config-key.jpg)

下载的视频默认保存到 `videos/` 下的关键词、博主昵称或单视频子目录。

![视频下载界面](docs/images/download-ui.jpg)

![下载的视频文件](docs/images/download-result.jpg)

## 示例数据下载

五份样例来自 v1.0 的真实采集导出，保留原始列名和列顺序。CSV 使用带 BOM 的 UTF-8 编码，可用 Excel、WPS 或 pandas 打开。

| 功能 | 数据行 | 列数 | 下载 |
| --- | ---: | ---: | --- |
| 搜索视频 | 20 | 21 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_search_sample.csv) |
| 主页视频 | 20 | 23 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_channel_sample.csv) |
| 单视频 | 11 | 18 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_video_sample.csv) |
| 采集评论 | 16 | 13 | [XLSX](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_comments_sample.xlsx) |
| 采集红人 | 20 | 25 | [CSV](https://raw.githubusercontent.com/mashukui/youtube_one_spider/refs/heads/main/examples/youtube_creators_sample.csv) |

数据为采集时的快照。视频简介、频道描述、联系方式与本机下载路径已脱敏。评论样例省略了正文和评论者主页，替换了作者与标识，保留原有的评论与回复关系。

## 输出字段

### 搜索视频（21 列）

```text
关键词,页码,视频标题,视频id,视频链接,发布时间,视频时长,
播放数,点赞数,评论数,视频简介,视频分类,标签,清晰度,是否有字幕,直播状态,
频道名称,频道id,频道链接,下载状态,下载文件
```

### 主页视频（23 列）

```text
博主名称,博主id,博主主页,博主粉丝数,博主视频总数,博主总播放量,博主注册日期,博主国家,
视频标题,视频id,视频链接,发布时间,视频时长,播放数,点赞数,评论数,视频简介,
标签,分类,清晰度,是否有字幕,下载状态,下载文件
```

### 单视频（18 列）

```text
视频id,视频标题,视频链接,发布时间,视频时长,
播放数,点赞数,评论数,视频简介,标签,分类,清晰度,是否有字幕,
频道名称,频道id,频道链接,下载状态,下载文件
```

### 采集评论（13 列）

```text
video_url,cid,text,time,author,channel,votes,replies,time_parsed,time2,
是否二级评论,父评论ID,评论者主页链接
```

### 采集红人（25 列）

```text
搜索关键词,页码,视频标题,视频链接,当前视频播放数,
博主名称,博主链接,频道id,频道链接,国家,国家代码,
粉丝数,视频总数,总观看次数,注册日期,
频道描述,频道关键词,
telegram链接,whatsapp链接,twitter链接,facebook链接,instagram链接,tiktok链接,
邮箱_说明,邮箱_更多
```

## 快速开始

1. 从 [产品主页](https://mgnb.pro/product/youtube) 获取并安装对应系统版本；GitHub Releases 将同步整理发布。
2. 启动软件，完成账号登录；未注册可点击“注册 / 续费”。
3. 首次使用搜索视频、主页视频、单视频或采集红人前，点击页面右上角 **【配置Key】**，填入 YouTube Data API v3 Key。
4. 选择功能 Tab，填写关键词、视频/主页链接、日期、国家、粉丝数等参数。
5. 点击 **【开始执行】**，在日志区查看进度。
6. 采集结束后，在软件所在目录查看 CSV/Excel 结果。

> 评论采集不需要 API Key；其余四个功能需要配置 Key。

## 演示视频

[点击观看：YouTube 五合一采集软件完整使用演示](https://www.bilibili.com/video/BV1oUC1zEEsu/)

## 支持系统

| 系统 | 支持情况 |
| --- | --- |
| Windows | 支持，下载 Windows 客户端即可运行 |
| macOS | 支持，下载 macOS 客户端即可运行 |

软件已内置 yt-dlp 和静态 ffmpeg，最终用户不需要另外安装 Python、yt-dlp 或 ffmpeg。

## API Key 与配额

- 使用 YouTube Data API v3。首次配置请参考[申请 YouTube Data API v3 Key 的图文教程](https://mp.weixin.qq.com/s/cFQ8GM3EK5B448qLWytsBw)。
- 支持一行填写一个 Key，可配置多个。
- 某个 Key 额度用尽或失效时，软件自动切换到下一个 Key。
- Key 只保存在本地隐藏配置中，不会上传到本仓库。
- 请妥善保管自己的 Key，不要提交到公开仓库或发给他人。

## 视频下载

```text
videos/关键词/      搜索视频下载
videos/博主昵称/    主页视频下载
videos/单视频/      单视频下载
```

- 默认 MP4 兼容优先；
- 优先 H.264 视频 + AAC 音频；
- 下载文件名格式：`<视频ID>_<视频标题>.<扩展名>`；
- 下载失败不会影响同行的视频详情写入 CSV；
- 请确保下载和使用视频的合法授权。

## 价格说明

| 类型 | 使用期限 | 价格 | 适用场景 |
| --- | --- | --- | --- |
| 日卡 | 1 天 | 29 元 | 临时试用、小批量任务 |
| 月卡 | 1 个月 | 149 元 | 短期采集需求 |
| 季卡 | 3 个月 | 349 元 | 中期采集需求 |
| 年卡 | 1 年 | 799 元 | 长期稳定使用 |

开通入口：[https://mgnb.pro/product/youtube](https://mgnb.pro/product/youtube)

## 授权规则

- 软件采用账号密码登录（购买后获得手机号和密码），一机一码，一个账号仅支持一台电脑使用。
- 一台电脑仅允许运行一个软件实例，不支持多开。
- 软件由作者长期维护，后续版本通过 GitHub Releases 发布。

## 常见问题

<details>
<summary>需要安装 Python 吗？</summary>

不需要。软件是桌面客户端，下载对应系统版本即可运行。

</details>

<details>
<summary>采集评论需要 API Key 吗？</summary>

不需要。搜索视频、主页视频、单视频、采集红人需要 YouTube Data API v3 Key。

</details>

<details>
<summary>结果文件保存在哪里？</summary>

默认保存在软件所在目录。评论最终结果为 XLSX，临时 CSV 在 `jsons/`；下载视频在 `videos/`。

</details>

<details>
<summary>API Key 额度不够怎么办？</summary>

可在【配置Key】中填写多个 Key，软件会自动轮换；也可以更换 Key 或等待配额恢复。

</details>

<details>
<summary>视频下载失败怎么办？</summary>

先检查网络/代理、视频是否可访问，以及软件目录是否有写入权限；详情行仍会保留在 CSV 中。

</details>

<details>
<summary>软件更新需要重新购买吗？</summary>

授权有效期内更新版本无需重复购买，以购买页面说明为准。

</details>

## 更新日志

| 版本 | 日期 | 更新内容 |
| --- | --- | --- |
| v1.0 | 2026-12-14 | 首次发布：搜索视频、主页视频、单视频、采集评论、采集红人五个功能；多 Key 轮换；视频下载与内置 ffmpeg；评论二级筛选；红人联系方式补抓 |

## ⚠️ 合规声明

本软件仅供合法合规的数据分析、学习研究和自有业务场景使用。使用者应自行遵守 YouTube 服务条款、API 服务条款、隐私政策以及所在地法律法规。

请勿将本软件用于以下用途：

- 高频、恶意或破坏性请求；
- 未经授权采集、传播或售卖个人敏感信息；
- 侵犯平台、频道作者或用户合法权益的行为；
- 违反法律法规或平台规则的其他用途。

因使用者不当使用造成的风险和责任，由使用者自行承担。

## 获取软件

- 产品主页/开通：https://mgnb.pro/product/youtube
- GitHub Releases：https://github.com/mashukui/youtube_one_spider/releases
- 公众号：`老男孩的平凡之路`，后台回复 **`油管`** 获取最新版

## License

Copyright (c) 2025-2026 马哥python说. All Rights Reserved.

本软件为商业付费软件，受版权法保护。未经作者书面授权，任何个人或组织不得复制、分发、传播、逆向工程、反编译、反汇编或将本软件用于商业转售。

获取授权请联系作者。

---

更多采集工具（抖音 / 小红书 / 微博 / 快手 / 油管）：<a href="https://mgnb.pro">马哥数据采集工坊</a>
