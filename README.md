<div align="center">

<img src="docs/screenshots/icon_subsh.png" width="88" height="88" alt="SubSh Logo" />

# SubSh · 上海地铁离线导航图

**轻量、纯粹、100% 离线的上海地铁 1:1 矢量线网与换乘工具**

[![Android](https://img.shields.io/badge/Android-7.0%2B-3DDC84?logo=android&logoColor=white)](https://github.com/YunfanLi123/SubSh/releases/latest)
[![Size](https://img.shields.io/badge/APK%20Size-165%20KB-FF4B5C)](https://github.com/YunfanLi123/SubSh/releases/latest)
[![Offline](https://img.shields.io/badge/100%25%20Offline-Zero%20Permissions-0EA5E9)](https://github.com/YunfanLi123/SubSh/releases/latest)
[![License](https://img.shields.io/badge/License-MIT-64748B)](LICENSE)

[**立即下载纯净版 APK（165 KB）**](https://github.com/YunfanLi123/SubSh/raw/v1.0.0/releases/%E4%B8%8A%E6%B5%B7%E5%9C%B0%E9%93%81.apk) &nbsp;·&nbsp; [**下载 1080p 有声宣传片**](https://github.com/YunfanLi123/SubSh/raw/v1.0.0/docs/media/SubSh_promo.mp4)

</div>

---

<p align="center">
  <a href="docs/media/SubSh_promo.mp4">
    <img src="docs/screenshots/promo_preview.gif" alt="SubSh 发布宣传片预览" width="100%" />
  </a>
  <br />
  <sub>点击上方动图或直链下载 1080p 有声宣传片 <a href="https://github.com/YunfanLi123/SubSh/raw/v1.0.0/docs/media/SubSh_promo.mp4"><code>SubSh_promo.mp4</code></a></sub>
</p>

## 核心亮点

- **1:1 官方拓扑纯矢量绘制**：完整覆盖上海地铁 21 条运营线路、416 座车站及黄浦江 / 长江轮廓，任意放大文字与线条始终锐利，彻底告别位图发糊。
- **丝滑手势缩放体验**：支持对数等比缩放（最高 `3.2×`）、智能三段双击（全网 → 片区 → 枢纽特写）、**单指双击按住上下滑缩**、双指捏合惯性与防跳屏，以及站名无级淡入。
- **离线多方案路线规划与对比**：内置全网最短路与换乘引擎，按站数由少到多标号 `1 / 2 / 3 / 4`，明确给出换乘站与开行方向，支持任意勾选多条方案同屏对比并自动淡化其余线路。
- **快捷地标检索**：点击输入框直达上海各大火车站 / 机场、985 / 211 高校及核心地标景点，同时支持中文、全拼与首字母检索；顶部栏支持一键收起为迷你胶囊。
- **全网首末班时刻与发车间隔**：内置各站双向首末班车及工作日 / 双休日高峰平峰发车间隔，支持 1 分钟精度滑块与 `− / +` 微调，实时查看任意时刻全网有车站点与每段线路运行状态。
- **极致克制**：安装包仅 **165 KB**，零广告、零联网、零敏感权限，安装即用。

## 实机预览

<p align="center">
  <img src="docs/screenshots/showcase_banner.png" alt="SubSh 实机展示" width="100%" />
</p>

| 启动封面 | 1:1 矢量特写 | 多方案路线对比 | 全网首末班时刻 |
| :---: | :---: | :---: | :---: |
| <img src="docs/screenshots/01_splash.png" width="210" /> | <img src="docs/screenshots/02_vector_zoom.png" width="210" /> | <img src="docs/screenshots/03_route_compare.png" width="210" /> | <img src="docs/screenshots/04_timetable.png" width="210" /> |

## 安装使用

1. 点击直链下载 [**上海地铁.apk**](https://github.com/YunfanLi123/SubSh/raw/v1.0.0/releases/%E4%B8%8A%E6%B5%B7%E5%9C%B0%E9%93%81.apk)（`168,871` 字节，已 v2/v3 正式签名，位于 `releases/上海地铁.apk`）。
2. 在 Android 手机（Android 7.0 及以上）直接点击安装即可离线使用；若无需安装，也可直接用浏览器打开 `web/index.html`。

## 目录结构

```text
SubSh/
├── web/                  # 纯矢量前端应用与离线拓扑/时刻数据
│   ├── index.html
│   └── metro_map.js
├── android/              # 轻量原生 WebView 外壳、清单与各分辨率图标
│   ├── AndroidManifest.xml
│   ├── src/com/shmetro/offline/MainActivity.java
│   └── res/mipmap-*/ic_launcher.png
├── scripts/              # 图标生成与 APK 打包脚本
│   ├── build_apk.py
│   └── make_icons.py
└── docs/                 # 实机展示截图与宣传片
    ├── screenshots/
    └── media/
```

## 本地自行构建 APK

配置 JDK 17 与 Android SDK 34（`ANDROID_SDK_ROOT`、`JAVA_HOME`）后运行：

```bash
python scripts/build_apk.py
```

输出签名的安装包位于 `build/SubSh.apk`。

## License

[MIT](LICENSE)
