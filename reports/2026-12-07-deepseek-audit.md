# DeepSeek 对账（官方价目页核对）

- 范围：模荐 vendor=DeepSeek 8 个 + `deepseek-v4-flash1`（vendor_name 为空，按 DeepSeek 一并核）；pricing_version `a42d372ccf0b5dd13ecf71203521f9d2`
- 官方一手来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
- 抓取：2026-12-07 16:29 Asia/Shanghai（curl，与同日 11:00 快照一致）
- 换算：空闲时段人民币原价 × 20 = 积分；高峰价只分项注明，不覆盖目录
- 口径：不把建议写成已生效价格

## 汇总

| 分类 | 数量 |
| --- | ---: |
| 建议改价 | 1 |
| 完全一致 | 5 |
| 在架但官方已改路由 | 2 |
| 公开价目未见·待确认 | 1 |

（上表合计 9 = 8 个 DeepSeek + flash1）

## 建议改价（1）

### `deepseek-v4-flash1`（vendor_name 为空）

| 项 | 模荐 | 官方空闲（Flash） | 应积分 |
| --- | --- | --- | ---: |
| 输入 | `suidian_input_per_1m`=20；official $≈0.14285714 | 1 元/百万 tokens | 20 |
| 输出 | `suidian_output_per_1m`=20；official $≈0.14285714；`completion_ratio`=1 | 4 元/百万 tokens | **80** |

- 输入一致；**输出 20 ≠ 80**。换算：4×20=80；或 4/7×140≈80。
- 同系列其它 Flash 均为 completion_ratio=4、输出 80。疑配错 completion_ratio。
- 单位（百万 tokens）与档位（按 Flash 空闲目录价）已对齐，属可同步的单一目录数字偏差。
- 来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ ，抓取 2026-12-07 16:29 Asia/Shanghai。
- **未经「可以同步」不得写成已生效官网价。** 建议人审项：输出积分改为 80（并修正 completion_ratio=4）；同时补 vendor_name=DeepSeek。

高峰价（输入未命中 2 / 输出 8）不写入建议改价。

## 完全一致（5）

均对齐 Flash 或 Pro 的**空闲**目录价；高峰为 2 倍另注。

- `deepseek-flash`：20 / 80（官方 flash 空闲 1 / 4；缓存命中 0.02→0.4，与 cache_ratio=0.02 一致）
- `DeepSeek-V4.1-Flash`：20 / 80
- `deepseek-v4.1-flash-1017`：20 / 80
- `deepseek-v4-pro`：90 / 270（空闲 4.5 / 13.5；缓存命中 0.15→3）
- `deepseek-v4-pro-0813`：90 / 270

## 在架但官方已改路由（2）

脚注原文：旧模型名仍可调用，对应模型已下线，由 DeepSeek-V4.1-Flash-1017 服务并按 Flash 价格计费。模荐积分仍为 20/80，与 Flash 空闲价一致，但 ID 已非现行官方主名。

- `deepseek-v4-flash`
- `DeepSeek-V4-Flash-Vision-Exp`（脚注写作 `deepseek-v4-flash-vision-exp`）

## 公开价目未见·待确认（1）

- `deepseek-v4-flash-0731`：公开价目脚注未列出该 ID（仅列 deepseek-v4-flash / deepseek-v4-flash-vision-exp）。模荐 20/80 与 Flash 空闲价一致，**不能据此确认官方路由**。

## 官方已上新、模荐未上架

现行公开价目主推即为 `deepseek-flash` 与 `deepseek-v4-pro`（模荐已有对应/别名）。无额外「有标价且模荐完全未挂」的文本主模型。Search/Fetch/OCR/TTS 等工具价未纳入本次上架建议。

## 与 v2 的分类变更

- `deepseek-v4-flash1`：v2 记「差异」并列为可同步；本次官方页重证，**升级为建议改价**（输出 20→80），结论方向与 v2 一致，不以 v2 数字直接照搬。
- 其余分类与 v2 一致。

摘录：`snapshots/2026-12-07/official/deepseek-official-prices.md`
