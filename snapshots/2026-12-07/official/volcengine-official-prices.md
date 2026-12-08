# 火山方舟官方价摘录（字节跳动 / Wafer·Seedream 一手来源）

- 官方 URL：https://docs.volcengine.com/docs/ark/model-pricing?lang=zh （与 https://www.volcengine.com/docs/82379/1544106 同文）
- Seedream 能力页：https://docs.volcengine.com/docs/ark/seedream-5-0-pro?lang=zh（能力说明；价以模型价格页为准）
- 页内更新时间：2026.12.05 23:28:14
- 一手依据：今日浏览器摘录 `snapshots/2026-12-07/browser/volcengine-official-prices.md`（抓取 2026-12-07 11:18–11:24 Asia/Shanghai）
- 本次 curl 复核：2026-12-07 16:29 Asia/Shanghai，HTML 已落盘 `official/volcengine-model-pricing.html`（含价表关键字；完整可见表以浏览器摘录为准）
- 币种单位：人民币「元」；LLM 为 元/M token；Seedance 在线推理为 元/M token；Seedream 为 元/张

## Doubao-Seed-2.1-pro（价表未标 260628/260915/0915）

在线推理（常规），输入长度 [0, 1024] K token：输入 6.00 / 缓存命中 1.20 / 输出 30.00 元/M token；缓存存储 0.017 元/M token/小时。  
低优与批量：输入 3.00 / 缓存命中 1.20 / 输出 15.00（对账目录原价用常规档，不覆盖）。

## Doubao-Seed-Evolving（模荐未上架）

常规：输入 6.00 / 缓存命中 1.20 / 输出 30.00（同 pro 常规）。

## Doubao-Seed-2.1-lite / turbo（模荐未上架）

- lite 常规：输入(非音频) 0.80 / 输出 2.70；另有音频输入与低延迟/低优/批量档
- turbo 常规（输入长度 [0, 256]）：输入 3.00 / 输出 15.00

## Doubao-Seedance-2.0（价表未标 260128）

官方按 token，单位 **元/M token**（示例中的元/个、元/秒仅为 16:9、5 秒等条件下的估算，不是计价单位）。

| 输出分辨率 | 输入不含视频 | 输入包含视频 |
| --- | ---: | ---: |
| 480p、720p | 46.00 | 28.00 |
| 1080p | 51.00 | 31.00 |
| 4K | 26.00 | 16.00 |

另有 2.0-fast / 2.0-mini（仅见 480p/720p）。2.5 / 2.5-flash 见浏览器摘录（模荐未上架）。

## Doubao-Seedream-5.0-pro（价表未标 260628）

单位 **元/张**。输入：首张免费，第 2 张起 0.02。  
单图生成输出：P≤2.61M → 0.30；P>2.61M → 0.60。  
图层拆分输出：P≤2.61M → 0.15；P>2.61M → 0.30。  
同页还有 Seedream-5.5（输入 0.05；输出 0.13/0.23/0.52）等，模荐未上架。
