# MiniMax 对账（国内站官方价目页核对）

- 范围：模荐在架 MiniMax 14 个；pricing_version `a42d372ccf0b5dd13ecf71203521f9d2`
- 官方一手来源：https://platform.minimax.cn/docs/pricing/overview（**禁止**与 https://platform.minimax.io/docs/pricing/overview 美元价混用）
- 抓取：2026-12-07 16:29 Asia/Shanghai（curl，与同日 11:00 快照一致）；页内 dateModified 2026-12-03T12:19:43.869Z（2026-12-03 20:19:43 Asia/Shanghai）
- 换算：人民币原价 × 20 = 积分
- 口径：折扣/多档/按秒·按视频不压成单一改价；公开页未见则待确认，不猜、不登录；不把建议写成已生效价格

## 汇总

| 分类 | 数量 |
| --- | ---: |
| 建议改价 | 0 |
| 完全一致 | 4 |
| 单位或档位未对齐 | 3 |
| 公开价目未见·待确认 | 7 |

## 建议改价

无。

## 完全一致（4）

- `MiniMax-M3.1-Flash`：官方 1.00 / 4.00 元/百万 tokens（缓存读取 0.10）→ 20 / 80；模荐 20 / 80
- `image-01`：官方 0.025 元/张 → 0.5；模荐 `suidian_unit_price`=0.5
- `image-01-live`：同上 0.5
- `speech-2.8-hd`：官方 3.50 元/万字符；模荐 qt=0 按「百万字符」刻度：3.5×100=350 元/百万字符 → 7000 积分；模荐 7000 / 0

## 单位或档位未对齐（3）

- `MiniMax-M3`：模荐 42 / 168 = 2.1 / 8.4，对齐历史 accordion「≤512k · 永久五折后」一列；同表还有原价 4.20/16.80、>512k 折后 4.20/16.80、优先档 ×1.5。折扣与多档并存，**不建议改成一个积分价**。
- `MiniMax-H3`：官方 2K ¥0.80/秒、768P ¥0.50/秒，另有输入视频同价、超出图片 ¥0.20/张。模荐 `suidian_unit_price`≈16（≈0.8 元）接近 2K 每秒价，但是按秒多档，不能改单一目录价。
- `MiniMax-Hailuo-2.3`：官方 768P 6s=2.00、768P 10s=4.00、1080P 6s=3.50 元/视频。模荐 70 积分=3.5 元，仅对齐 1080P 6s；其余档未展开。

## 公开价目未见·待确认（7）

国内定价概览现行正文未见下列 ID（≠已确认下线）。不编造官方价。

- `MiniMax-M2`（模荐 42/168）
- `MiniMax-M2.1`（42/168）
- `MiniMax-M2.1-highspeed`（84/336）
- `MiniMax-M2.5`（42/168）
- `MiniMax-M2.5-highspeed`（84/336）
- `MiniMax-M2.7`（42/168）
- `MiniMax-M2.7-highspeed`（84/336）

## 官方已上新、模荐未上架（有标价）

- `MiniMax-M4`：5 / 20 元/百万 tokens（缓存 0.30）→ 合 100 / 400
- `MiniMax-H3-Image`：文本 15 / 图入 10 / 图出 25 元/百万 tokens；Highspeed 15/20/50；大图可 5 折
- `MiniMax-H3-Highspeed` / `H3-Lite` / `H3-Max` 等视频档
- `MiniMax-Hailuo-2.3-Fast`：768P 6s 1.35、10s 2.25、1080P 6s 2.31 元/视频

## 与 v2 的分类变更

- 分类数量与归属与 v2 一致；本次用 16:29 国内站 HTML 重证数字（M3.1-Flash、image、speech、Hailuo、H3、M4、H3-Image）。
- M2.x 仍待确认（公开页仍无价，无需登录提示，但也读不到价）。

摘录：`snapshots/2026-12-07/official/minimax-official-prices.md`
