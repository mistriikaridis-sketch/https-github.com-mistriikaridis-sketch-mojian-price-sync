# 四家精核汇总（字节跳动 / DeepSeek / MiniMax / Wafer）· 2026-12-07

供 Mateo 逐个比对。换算：¥1=20 积分，$1=140（固定 1:7）。不自动改价、不发布。  
六家总汇总见：`reports/2026-12-07-all-vendors-summary.md`。

## 建议改价（优先）

| 厂商 | 模型 | 模荐 | 官方（空闲/目录） | 应积分 | 说明 | 官网 |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek（vendor 空） | `deepseek-v4-flash1` | 输入 20 / **输出 20** | Flash 空闲 1 / **4** 元/百万 tokens | 20 / **80** | 输出差；疑 completion_ratio=1 应为 4。抓取 2026-12-07 16:29 Asia/Shanghai | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ |

字节跳动、MiniMax、Wafer：**建议改价 0**。

## 各厂商计数

| 厂商 | 上架数 | 建议改价 | 完全一致 | 仅展示四舍五入 | 单位或档位未对齐 | 公开价目未见·待确认 | 在架但官方已改路由 | 差异 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 字节跳动 | 5 | 0 | 4 | 0 | 1 | 0 | 0 | 0 |
| Wafer | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| DeepSeek+flash1 | 8+1 | 1 | 5 | 0 | 0 | 1 | 2 | 0※ |
| MiniMax | 14 | 0 | 4 | 0 | 3 | 7 | 0 | 0 |

※ flash1 已计入「建议改价」，不再单列「差异」。

## 抓取信息

| 厂商 | 官网 | 时间（Asia/Shanghai） |
| --- | --- | --- |
| 字节 / Wafer·Seedream | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh | 浏览器摘录 11:18–11:24（页更 2026.12.05 23:28:14）；curl 复核 16:29 |
| DeepSeek | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | 16:29（与 11:00 快照一致） |
| MiniMax | https://platform.minimax.cn/docs/pricing/overview | 16:29（页改 2026-12-03 20:19:43） |

## 官方已上新未上架（摘）

- 火山：Seed-Evolving、Seed-2.1-lite/turbo、Seedance-2.5/2.5-flash、Seedream-5.5 等
- MiniMax：M4、H3-Image、H3-Highspeed/Lite、Hailuo-2.3-Fast 等
- DeepSeek：主文本模型已有对应挂名

## 报告路径

- `reports/2026-12-07-bytedance-audit.md`（含 Wafer/Seedream）
- `reports/2026-12-07-deepseek-audit.md`
- `reports/2026-12-07-minimax-audit.md`
