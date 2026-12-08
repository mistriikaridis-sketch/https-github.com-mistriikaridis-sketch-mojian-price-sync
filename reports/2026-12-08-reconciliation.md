# 模荐经纬价格对账报告（严格分类 · 2026-12-08）

> **性质**：对账 + 建议清单，**待人审，尚未生效**。未登录后台、未改生产价、未发布。

> 抓取：2026-12-08 08:31–08:32 Asia/Shanghai；模荐接口 pricing_version `a42d372ccf0b5dd13ecf71203521f9d2`（与昨日相同）；上架 112 个模型（昨日 113）。分类口径沿用 2026-12-07 下午分厂商精核定稿。


## 1. 摘要

| 严格分类 | 今日 | 昨日（下午定稿） |
| --- | ---: | ---: |
| 建议改价（差异） | 0 | 1 |
| 完全一致 | 49 | 49 |
| 仅展示四舍五入 | 7 | 7 |
| 单位或档位未对齐 | 44 | 44 |
| 待确认（计费口径不清） | 1 | 1 |
| 公开价目未见·待确认 | 9 | 9 |
| 在架但官方已改路由 | 2 | 2 |
| **合计** | **112** | **113** |

换算：¥1 = 20 积分，$1 = 140 积分（固定 1:7）。积分核对优先「官方人民币原价 × 20」。展示 Official $ 不反推。


## 2. 相对昨日变化

- **模荐**：`deepseek-v4-flash1`（vendor 为空）已不在接口中，上架 113 → 112。昨日唯一建议改价项随之消失。
- **模荐**：`doubao-seedance-2-0-260128` 计费结构变化——昨日 `billing_mode=tiered_expr`，分档 1080p 无视频入 46 / 有视频入 28、4K 26 / 16；今日分档表达式移除，`quota_type=0`，输入/输出各 **920 积分/百万 tokens**（Official $ 6.571429；920÷20=46 元/M token）。官方 Seedance-2.0：480p/720p 46/28、1080p 51/31、4K 26/16（元/M token，输入不含/包含视频）。920 只对上 480p/720p 不含输入视频一档。仍归「单位或档位未对齐」。
- **阿里云百炼**：新增「HappyWan-视频生成」章节（happywan、happywan-prime，华北2北京 元/秒：happywan 0.3/0.6/1.2；happywan-prime 输出 0.45/0.9/1.8、输入 0.27/0.54/1.08）。另有地域补充行（新加坡地域表补 qwen4-max「全球」10/30；qwen-image-3.0、qwen3.8-omni-flash 补地域行），wan3.0-video 单元格补写「元/秒」。在架模型官方数字无变化。
- **火山方舟**：页内最近更新 2026.12.05 23:28:14 → 2026.12.07 17:02:44；仅排版与小数位格式变化，价格数字不变。
- **智谱 / MiniMax 国内 / DeepSeek**：正文与昨日一致。


## 3. 建议改价（0）

今日无建议改价。


## 4. 不可直接改价 · 单位或档位未对齐（44）

| 厂商 | 模型 | 模荐现积分 | 官方人民币 | 单位 · 档位 | 说明 |
| --- | --- | --- | --- | --- | --- |
| 阿里巴巴 | `happyhorse-1.0-video-edit` | 18 / — | 720P 0.9；1080P 1.6 | 元/秒 · 分分辨率 | 输入和输出均按视频秒数计费；模荐 18 积分接近 720P |
| 阿里巴巴 | `happyhorse-1.1-i2v` | 9 / — | 480P 0.45；720P 0.9；1080P 1.2 | 元/秒 · 分分辨率 | 输出按成功生成视频秒数；模荐 9 积分接近 480P |
| 阿里巴巴 | `happyhorse-1.1-r2v` | 9 / — | 480P 0.45；720P 0.9；1080P 1.2 | 元/秒 · 分分辨率 | 输出按成功生成视频秒数；模荐 9 积分接近 480P |
| 阿里巴巴 | `happyhorse-1.1-t2v` | 9 / — | 480P 0.45；720P 0.9；1080P 1.2 | 元/秒 · 分分辨率 | 输出按成功生成视频秒数；模荐 9 积分接近 480P（0.45×20） |
| 阿里巴巴 | `qwen-flash` | 3 / 30 | 0.15 / 1.5 | 元/百万Token · 0<Token≤128K | 另有 128K–256K 0.6/6；256K–1M 1.2/12 |
| 阿里巴巴 | `qwen-image-3.0` | 3.6 / — | 输出 0.18（1k/2k 同价） | 元/张 · 输出 1k / 2k | 另有输入 0.02 元/张，模荐未单列 |
| 阿里巴巴 | `qwen-image-3.0-pro` | 5 / — | 输出 0.25（1k） | 元/张 · 输出 1k | 另有 2k 输出 0.5 元/张、输入 0.02 元/张 |
| 阿里巴巴 | `qwen-plus` | 16 / 40 | 0.8 / 2 | 元/百万Token · 0<Token≤128K·输出取非思维链价 2 | 另有同档思维链+回答 8；128K–256K 2.4/20/24；256K–1M 4.8/48/64 |
| 阿里巴巴 | `qwen3-coder-flash` | 20 / 80 | 1 / 4 | 元/百万Token · 0<Token≤32K | 另有 32K–128K 1.5/6；128K–256K 2.5/10；256K–1M 5/25 |
| 阿里巴巴 | `qwen3-vl-plus` | 20 / 200 | 1 / 10 | 元/百万Token · 0<Token≤32K | 另有 32K–128K 1.5/15；128K–256K 3/30 |
| 阿里巴巴 | `qwen3.5-122b-a10b` | 16 / 128 | 0.8 / 6.4 | 元/百万Token · 0<Token≤128K | 另有 128K–256K 2/16 |
| 阿里巴巴 | `qwen3.5-27b` | 12 / 96 | 0.6 / 4.8 | 元/百万Token · 0<Token≤128K | 另有 128K–256K 1.8/14.4 |
| 阿里巴巴 | `qwen3.5-35b-a3b` | 8 / 64 | 0.4 / 3.2 | 元/百万Token · 0<Token≤128K | 另有 128K–256K 1.6/12.8 |
| 阿里巴巴 | `qwen3.5-397b-a17b` | 24 / 144 | 1.2 / 7.2 | 元/百万Token · 0<Token≤128K | 另有 128K–256K 3/18 |
| 阿里巴巴 | `qwen3.5-flash` | 4 / 40 | 0.2 / 2 | 元/百万Token · 0<Token≤128K | 另有 128K–256K 0.8/8；256K–1M 1.2/12 |
| 阿里巴巴 | `qwen3.5-plus` | 16 / 96 | 0.8 / 4.8 | 元/百万Token · 0<Token≤128K | 另有 128K–256K 2/12；256K–1M 4/24 |
| 阿里巴巴 | `qwen3.6-flash` | 24 / 144 | 1.2 / 7.2 | 元/百万Token · 0<Token≤256K | 另有 256K–1M 4.8/28.8 |
| 阿里巴巴 | `qwen3.6-plus` | 40 / 240 | 2 / 12 | 元/百万Token · 0<Token≤256K | 另有 256K–1M 8/48 |
| 阿里巴巴 | `qwen3.7-flash` | 4 / 16 | 0.2 / 0.8 | 元/百万Token · 0<Token≤32K | 另有 32K–256K 0.6/2.4；256K–1M 1.2/4.8 |
| 阿里巴巴 | `qwen3.7-flash-2026-07-15` | 4 / 16 | 0.2 / 0.8 | 元/百万Token · 0<Token≤32K | 另有 32K–256K 0.6/2.4；256K–1M 1.2/4.8 |
| 阿里巴巴 | `qwen3.7-plus` | 40 / 160 | 2 / 8 | 元/百万Token · 0<Token≤256K·目录原价 | 另有 256K–1M 原价 6/24。官方别名行标「限时8折」，对账用原价 |
| 阿里巴巴 | `wan2.2-i2v-flash` | 9.7 / — | 无声 480P 0.10；720P 0.20；1080P 0.48 | 元/秒 · 无声·分分辨率 | 模荐 9.7 积分≈0.485 元，接近无声 1080P |
| 阿里巴巴 | `wan2.2-i2v-plus` | 14 / — | 无声 480P 0.14；1080P 0.70（未见 720P） | 元/秒 · 无声·分分辨率 | 模荐 14 积分对齐无声 1080P 每秒价，仍是按秒多档 |
| 阿里巴巴 | `wan2.5-i2v-preview` | 20 / — | 有声 480P 0.3；720P 0.6；1080P 1.0 | 元/秒 · 有声·分分辨率 | 模荐 20 积分≈1.0 元，接近有声 1080P |
| 阿里巴巴 | `wan2.6-i2v` | 20 / — | 有声 720P 0.6；1080P 1.0 | 元/秒 · 有声·分分辨率 | 模荐 20 积分≈1.0 元，接近有声 1080P |
| 阿里巴巴 | `wan2.6-i2v-flash` | 7 / — | 有声 720P 0.3 / 1080P 0.5；无声 720P 0.15 / 1080P 0.25 | 元/秒 · 有声/无声·分分辨率 | 模荐 7 积分≈0.35 元，对不上任何一档 |
| 阿里巴巴 | `wan3.0-video` | 6 / — | 480P 0.3；720P 0.6；1080P 1.2 | 元/秒 · 分分辨率 | 输入+输出均按时长；今日该行单元格已补写「元/秒」（昨日未写单位）；模荐 6 积分接近 480P |
| 阿里巴巴 | `wan3.0-video-prime` | 9 / — | 480P 0.45；720P 0.9；1080P 1.8 | 元/秒 · 分分辨率 | 输入+输出均按时长；模荐 9 积分接近 480P |
| 阿里巴巴 | `wanx2.1-i2v-plus` | 14 / — | 无声 720P 0.70 | 元/秒 · 无声 720P | 模荐 14 积分数字对齐每秒价，但官方单位是元/秒 |
| 阿里巴巴 | `wanx2.1-i2v-turbo` | 4.8 / — | 无声 480P/720P 均 0.24 | 元/秒 · 无声 | 模荐 4.8 积分≈0.24 元，单位仍是元/秒 |
| 智谱 | `GLM-4.5-Air` | 16 / 120 | 0.8 / 6 | 元/百万Tokens · 输入 [0, 32K)·输出 ≥0.2K | 另有同输入输出 [0, 0.2K) 0.8/2；输入 [32K, 128K) 1.2/8 |
| 智谱 | `GLM-4.5V` | 40 / 120 | 2 / 6 | 元/百万Tokens · 输入 [0, 32K) | 另有 [32K, 64K) 4/12 |
| 智谱 | `GLM-4.6V` | 20 / 60 | 1 / 3 | 元/百万Tokens · 输入 [0, 32K) | 另有 [32K, 128K) 2/6 |
| 智谱 | `GLM-4.6V-FlashX` | 3 / 30 | 0.15 / 1.5 | 元/百万Tokens · 输入 [0, 32K) | 另有 [32K, 128K) 0.3/3 |
| 智谱 | `GLM-4.7` | 40 / 160 | 2 / 8 | 元/百万Tokens · 输入 [0, 32K)·输出 [0, 0.2K) | 另有同输入输出 ≥0.2K 3/14；输入 [32K, 200K) 4/16 |
| 智谱 | `GLM-5` | 80 / 360 | 4 / 18 | 元/百万Tokens · 输入 [0, 32K) | 另有 ≥32K 6/22 |
| 智谱 | `GLM-5-Turbo` | 100 / 440 | 5 / 22 | 元/百万Tokens · 输入 [0, 32K) | 另有 ≥32K 7/26 |
| 智谱 | `GLM-5.1` | 120 / 480 | 6 / 24 | 元/百万Tokens · 输入 [0, 32K) | 另有 ≥32K 8/28 |
| 智谱 | `GLM-5V-Turbo` | 100 / 440 | 5 / 22 | 元/百万Tokens · 输入 [0, 32K) | 另有 ≥32K 7/26 |
| MiniMax | `MiniMax-H3` | 16 / — | 2K 0.80；768P 0.50 | 元/秒(输出视频) · 分分辨率 | 另有输入视频同价、超出 5 张图 0.20 元/张；模荐 16 积分接近 2K 每秒价 |
| MiniMax | `MiniMax-Hailuo-2.3` | 70 / — | 768P 6s 2.00；768P 10s 4.00；1080P 6s 3.50 | 元/视频 · 分分辨率·时长 | 模荐 70 积分=3.5 元，仅对齐 1080P 6s 一档 |
| MiniMax | `MiniMax-M3` | 42 / 168 | 2.1 / 8.4 | 元/百万 tokens · 历史模型·≤512k·永久五折后 | 同表另有原价 4.20/16.80、>512k 折后 4.20/16.80、优先档 ×1.5；折扣与多档并存 |
| 字节跳动 | `doubao-seedance-2-0-260128` | 920 / 920 | 480p/720p 46 / 28；1080p 51 / 31；4K 26 / 16 | 元/M token · 分分辨率 × 输入不含/包含视频 | 【相对昨日变化】模荐由分档表达式（1080p 无视频入 46 / 有视频入 28；4K 26 / 16）改为按 token 单点：输入/输出各 920 积分/百万 tokens（=46 元/M token，Official $ 6.571429）。920 只等于官方 480p/720p「输入不含视频」一档；1080p、4K、含输入视频各档均未体现。分档被压成单点，仍不可直接改价。pricing_kind 仍为 text（与视频不符） |
| Wafer | `doubao-seedream-5-0-pro-260628` | 11.9 / —（由 model_price×140 推导） | 单图 P≤2.61M 0.30；P>2.61M 0.60；图层拆分 0.15 / 0.30 | 元/张(输出) · 分像素·场景 | 输入首张免费、第 2 张起 0.02。模荐接口无 suidian_unit_price，model_price=0.085→×140=11.9，接近高档 0.60×20=12；多档优先，不单列改价。官方价以火山方舟为准，Wafer 不作一手 |

## 5. 待确认（10）


### 5.1 计费口径不清（1）

- `speech-2.8-turbo`（阿里巴巴）：模荐 40 / —；官方 2 元/万字符。官方单价已明确（百炼页写作 MiniMax/speech-2.8-turbo）；模荐 40 积分=2 元，数字一致，但公开接口看不到模荐是否按字符累加。复刻音色另收一次性 9.9 元，模荐未见。来源 https://help.aliyun.com/zh/model-studio/model-pricing

### 5.2 公开价目未见·待确认（9）

- `GLM-4.5`（智谱）：模荐 80 / 280。价目页未列 GLM-4.5（有 GLM-4.5-Air / GLM-4.5V）；模型页原文「即将下线」，未写自动改路由。不得写成已下线。来源 https://docs.bigmodel.cn/cn/guide/start/pricing
- `MiniMax-M2`（MiniMax）：模荐 42 / 168。国内定价概览现行正文未见该 ID（≠已确认下线）。来源 https://platform.minimax.cn/docs/pricing/overview
- `MiniMax-M2.1`（MiniMax）：模荐 42 / 168。国内定价概览现行正文未见该 ID（≠已确认下线）。来源 https://platform.minimax.cn/docs/pricing/overview
- `MiniMax-M2.1-highspeed`（MiniMax）：模荐 84 / 336。国内定价概览现行正文未见该 ID（≠已确认下线）。来源 https://platform.minimax.cn/docs/pricing/overview
- `MiniMax-M2.5`（MiniMax）：模荐 42 / 168。国内定价概览现行正文未见该 ID（≠已确认下线）。来源 https://platform.minimax.cn/docs/pricing/overview
- `MiniMax-M2.5-highspeed`（MiniMax）：模荐 84 / 336。国内定价概览现行正文未见该 ID（≠已确认下线）。来源 https://platform.minimax.cn/docs/pricing/overview
- `MiniMax-M2.7`（MiniMax）：模荐 42 / 168。国内定价概览现行正文未见该 ID（≠已确认下线）。来源 https://platform.minimax.cn/docs/pricing/overview
- `MiniMax-M2.7-highspeed`（MiniMax）：模荐 84 / 336。国内定价概览现行正文未见该 ID（≠已确认下线）。来源 https://platform.minimax.cn/docs/pricing/overview
- `deepseek-v4-flash-0731`（DeepSeek）：模荐 20 / 80。公开价目脚注只列 deepseek-v4-flash / deepseek-v4-flash-vision-exp，未列该 ID。模荐 20/80 与 Flash 空闲价一致，但不能据此确认官方路由。来源 https://api-docs.deepseek.com/zh-cn/quick_start/pricing/

## 6. 在架但官方已改路由（2）

- `deepseek-v4-flash`（DeepSeek）：脚注(1)：旧模型名 deepseek-v4-flash、deepseek-v4-flash-vision-exp 仍可调用，但对应模型已下线，请求由 DeepSeek-V4.1-Flash-1017 提供服务，并按 Flash 价格计费。模荐 20/80 与 Flash 空闲价一致。来源 https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
- `DeepSeek-V4-Flash-Vision-Exp`（DeepSeek）：同上脚注(1)，原文列出 deepseek-v4-flash-vision-exp。模荐 20/80 与 Flash 空闲价一致。来源 https://api-docs.deepseek.com/zh-cn/quick_start/pricing/

## 7. 官方已上新、模荐未上架（11）

| 模型 | 厂商 | 官方人民币 · 单位 | 应算积分 | 备注 | 来源 |
| --- | --- | --- | --- | --- | --- |
| GLM-5.4 | 智谱 | 8 / 28 元/百万Tokens | 160 / 560 | 昨日已列 | https://docs.bigmodel.cn/cn/guide/start/pricing |
| GLM-5.3-FlashX-Legal | 智谱 | 2 / 7 元/百万Tokens | 40 / 140 | 昨日总清单已列 | https://docs.bigmodel.cn/cn/guide/start/pricing |
| MiniMax-M4 | MiniMax | 5 / 20 元/百万 tokens（缓存 0.30） | 100 / 400 | 昨日已列 | https://platform.minimax.cn/docs/pricing/overview |
| MiniMax-H3-Image / Highspeed | MiniMax | 按 token 分档（文 15 / 图入 10 或 20 / 图出 25 或 50） | 多档 | 昨日已列 | https://platform.minimax.cn/docs/pricing/overview |
| Doubao-Seed-Evolving | 字节跳动 | 6 / 30 元/M token | 120 / 600 | 昨日已列 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh |
| Doubao-Seed-2.1-lite | 字节跳动 | 0.80 / 2.70 元/M token | 16 / 54 | 昨日已列 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh |
| Doubao-Seed-2.1-turbo | 字节跳动 | 3.00 / 15.00 元/M token | 60 / 300 | 昨日已列 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh |
| Doubao-Seedance-2.5 / 2.5-flash | 字节跳动 | 按元/M token + 分辨率分档 | 多档 | 昨日已列 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh |
| Doubao-Seedream-5.5 | 字节跳动 | 输入 0.05；输出按像素档 0.13 / 0.23 / 0.52 元/张 | 多档 | 昨日已列 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh |
| qwen4-max | 阿里巴巴 | 10 / 30 元/百万Token（华北2北京·0<Token≤1M） | 200 / 600 | 千问Max 首位；昨日官方页已有、昨日日报未单列 | https://help.aliyun.com/zh/model-studio/model-pricing |
| happywan / happywan-prime | 阿里巴巴 | 华北2北京·元/秒：happywan 480P 0.3 / 720P 0.6 / 1080P 1.2（输入=输出）；happywan-prime 输出 480P 0.45 / 720P 0.9 / 1080P 1.8，输入 0.27 / 0.54 / 1.08 | 多档 | 【今日新增章节】HappyWan-视频生成；输入和输出均按视频秒数计费 | https://help.aliyun.com/zh/model-studio/model-pricing |

## 8. 备查

### 8.1 仅展示四舍五入（7）

- `qwen-image-2.0`（阿里巴巴）：官方 0.2 元/张 → 应 4 积分；接口积分 4；模型广场展示 4.004（model_price=0.0286×140）。不要当涨跌价改。
- `qwen-image-2.0-pro`（阿里巴巴）：官方 0.5 元/张 → 应 10 积分；接口积分 10；模型广场展示 9.996（model_price=0.0714×140）。不要当涨跌价改。
- `qwen-image-2.1-pro`（阿里巴巴）：官方 0.25 元/张 → 应 5 积分；接口积分 5；模型广场展示 5.0000006（model_price=0.03571429×140）。不要当涨跌价改。
- `qwen-image-2.1-turbo`（阿里巴巴）：官方 0.1 元/张 → 应 2 积分；接口积分 2；模型广场展示 1.9999994（model_price=0.01428571×140）。不要当涨跌价改。
- `CogVideoX-2`（智谱）：官方 0.5 元/次 → 应 10 积分；接口积分 9.9；模型广场展示 9.94（model_price=0.071×140）。不要当涨跌价改。
- `Vidu2-Image`（智谱）：官方 1.25 元/次 → 应 25 积分；接口积分 25.1；模型广场展示 25.06（model_price=0.179×140）。不要当涨跌价改。
- `Vidu2-Start-End`（智谱）：官方 1.25 元/次 → 应 25 积分；接口积分 25.1；模型广场展示 25.06（model_price=0.179×140）。不要当涨跌价改。

### 8.2 完全一致（49）

- 阿里巴巴 / `qwen-doc-turbo`：模荐 12 / 20 ↔ 官方 0.6 / 1 元/百万Token → 12 / 20（华北2北京·目录原价）
- 阿里巴巴 / `qwen-long`：模荐 10 / 40 ↔ 官方 0.5 / 2 元/百万Token → 10 / 40（华北2北京·目录原价）
- 阿里巴巴 / `qwen-max`：模荐 48 / 192 ↔ 官方 2.4 / 9.6 元/百万Token → 48 / 192（华北2北京·无阶梯）
- 阿里巴巴 / `qwen-mt-flash`：模荐 14 / 39 ↔ 官方 0.7 / 1.95 元/百万Token → 14 / 39（华北2北京·目录原价）
- 阿里巴巴 / `qwen-mt-lite`：模荐 12 / 32 ↔ 官方 0.6 / 1.6 元/百万Token → 12 / 32（华北2北京·目录原价）
- 阿里巴巴 / `qwen-mt-plus`：模荐 36 / 108 ↔ 官方 1.8 / 5.4 元/百万Token → 36 / 108（华北2北京·目录原价）
- 阿里巴巴 / `qwen-vl-ocr`：模荐 6 / 10 ↔ 官方 0.3 / 0.5 元/百万Token → 6 / 10（华北2北京·目录原价）
- 阿里巴巴 / `qwen3.5-ocr`：模荐 10 / 40 ↔ 官方 0.5 / 2 元/百万Token → 10 / 40（华北2北京·目录原价）
- 阿里巴巴 / `qwen3.6-27b`：模荐 60 / 360 ↔ 官方 3 / 18 元/百万Token → 60 / 360（华北2北京·目录原价·页内只列 0–256K 一档）
- 阿里巴巴 / `qwen3.6-35b-a3b`：模荐 36 / 216 ↔ 官方 1.8 / 10.8 元/百万Token → 36 / 216（华北2北京·目录原价·页内只列 0–256K 一档）
- 阿里巴巴 / `qwen3.7-max`：模荐 240 / 720 ↔ 官方 12 / 36 元/百万Token → 240 / 720（华北2北京·目录原价·0–1M 一档）
- 阿里巴巴 / `qwen3.7-text-embedding`：模荐 10 / 0 ↔ 官方 0.5 / — 元/百万Token → 10 / —（华北2北京·输出不计费）
- 阿里巴巴 / `qwen3.7-text-embedding-flash`：模荐 2.5 / 0 ↔ 官方 0.125 / — 元/百万Token → 2.5 / —（华北2北京·输出不计费）
- 阿里巴巴 / `qwen3.7-text-rerank`：模荐 10 / 0 ↔ 官方 0.5 / — 元/百万Token → 10 / —（文本输入·输出不计费）
- 阿里巴巴 / `qwen3.8-2.4t-a95b`：模荐 240 / 720 ↔ 官方 12 / 36 元/百万Token → 240 / 720（华北2北京·目录原价·0–1M 一档）
- 阿里巴巴 / `qwen3.8-27b`：模荐 60 / 240 ↔ 官方 3 / 12 元/百万Token → 60 / 240（华北2北京·目录原价）
- 阿里巴巴 / `qwen3.8-flash`：模荐 16 / 54 ↔ 官方 0.8 / 2.7 元/百万Token → 16 / 54（华北2北京·目录原价）
- 阿里巴巴 / `qwen3.8-max`：模荐 240 / 720 ↔ 官方 12 / 36 元/百万Token → 240 / 720（华北2北京·目录原价）
- 阿里巴巴 / `qwen3.8-omni-flash`：模荐 16 / 54 ↔ 官方 0.8 / 2.7 元/百万Token → 16 / 54（中国内地档·另有缓存命中输入 0.1，不改目录原价）
- 阿里巴巴 / `tongyi-xiaomi-analysis-flash`：模荐 4 / 8 ↔ 官方 0.2 / 0.4 元/百万Token → 4 / 8（华北2北京·目录原价）
- 阿里巴巴 / `tongyi-xiaomi-analysis-pro`：模荐 20 / 54 ↔ 官方 1.0 / 2.7 元/百万Token → 20 / 54（华北2北京·目录原价）
- 智谱 / `CodeGeeX-4`：模荐 2 / 0 ↔ 官方 0.1 / — 元/百万Tokens → 2 / —（单档）
- 智谱 / `CogVideoX-3`：模荐 20 / — ↔ 官方 1 / — 元/次 → 20 / —（多分辨率）
- 智谱 / `CogView-4`：模荐 1.2 / — ↔ 官方 0.06 / — 元/次 → 1.2 / —（多分辨率·Batch 0.03 不覆盖目录价）
- 智谱 / `Embedding-3`：模荐 10 / 0 ↔ 官方 0.5 / — 元/百万Tokens → 10 / —（单档·Batch 0.25 不覆盖目录价）
- 智谱 / `GLM-4-Plus`：模荐 100 / 100 ↔ 官方 5 / 5 元/百万Tokens → 100 / 100（128K·缓存命中 2.5）
- 智谱 / `GLM-4.7-FlashX`：模荐 10 / 60 ↔ 官方 0.5 / 3 元/百万Tokens → 10 / 60（200K·缓存命中 0.1）
- 智谱 / `GLM-5.2`：模荐 160 / 560 ↔ 官方 8 / 28 元/百万Tokens → 160 / 560（单档·缓存命中 2）
- 智谱 / `GLM-5.3`：模荐 160 / 560 ↔ 官方 8 / 28 元/百万Tokens → 160 / 560（单档·缓存命中 2）
- 智谱 / `GLM-5.3-Flash`：模荐 16 / 56 ↔ 官方 0.8 / 2.8 元/百万Tokens → 16 / 56（单档·缓存命中 0.23）
- 智谱 / `GLM-5.3-FlashX`：模荐 40 / 140 ↔ 官方 2 / 7 元/百万Tokens → 40 / 140（单档·缓存命中 0.57）
- 智谱 / `GLM-Image`：模荐 2 / — ↔ 官方 0.1 / — 元/次 → 2 / —（多分辨率）
- 智谱 / `Vidu2-Reference`：模荐 50 / — ↔ 官方 2.5 / — 元/次 → 50 / —（720p）
- 智谱 / `ViduQ1-Image`：模荐 50 / — ↔ 官方 2.5 / — 元/次 → 50 / —（1080p 图生视频）
- 智谱 / `ViduQ1-Start-End`：模荐 50 / — ↔ 官方 2.5 / — 元/次 → 50 / —（1080p）
- 智谱 / `ViduQ1-Text`：模荐 50 / — ↔ 官方 2.5 / — 元/次 → 50 / —（1080p）
- MiniMax / `image-01`：模荐 0.5 / — ↔ 官方 0.025 / — 元/张 → 0.5 / —（现行）
- MiniMax / `image-01-live`：模荐 0.5 / — ↔ 官方 0.025 / — 元/张 → 0.5 / —（现行）
- MiniMax / `MiniMax-M3.1-Flash`：模荐 20 / 80 ↔ 官方 1 / 4 元/百万 tokens → 20 / 80（现行·缓存读取 0.10）
- MiniMax / `speech-2.8-hd`：模荐 7000 / 0 ↔ 官方 3.5 / — 元/万字符 → 7000 / —（现行 TTS·模荐按「百万字符」刻度：3.5×100=350 元/百万字符→7000 积分）
- DeepSeek / `deepseek-flash`：模荐 20 / 80 ↔ 官方 1 / 4 元/百万tokens → 20 / 80（空闲时段·缓存未命中输入/输出；高峰 2/8；缓存命中空闲 0.02）
- DeepSeek / `deepseek-v4-pro`：模荐 90 / 270 ↔ 官方 4.5 / 13.5 元/百万tokens → 90 / 270（空闲时段·缓存未命中输入/输出；高峰 9.0/27.0；缓存命中空闲 0.15）
- DeepSeek / `deepseek-v4-pro-0813`：模荐 90 / 270 ↔ 官方 4.5 / 13.5 元/百万tokens → 90 / 270（空闲时段·缓存未命中输入/输出；高峰 9.0/27.0；缓存命中空闲 0.15）
- DeepSeek / `DeepSeek-V4.1-Flash`：模荐 20 / 80 ↔ 官方 1 / 4 元/百万tokens → 20 / 80（空闲时段·缓存未命中输入/输出；高峰 2/8；缓存命中空闲 0.02）
- DeepSeek / `deepseek-v4.1-flash-1017`：模荐 20 / 80 ↔ 官方 1 / 4 元/百万tokens → 20 / 80（空闲时段·缓存未命中输入/输出；高峰 2/8；缓存命中空闲 0.02）
- 字节跳动 / `doubao-seed-2-1-pro-260628`：模荐 120 / 600 ↔ 官方 6 / 30 元/M token → 120 / 600（常规在线推理·价表未标注版本号）
- 字节跳动 / `doubao-seed-2-1-pro-260915`：模荐 120 / 600 ↔ 官方 6 / 30 元/M token → 120 / 600（常规在线推理·价表未标注版本号）
- 字节跳动 / `doubao-seed-2.1-pro`：模荐 120 / 600 ↔ 官方 6 / 30 元/M token → 120 / 600（常规在线推理·价表未标注版本号）
- 字节跳动 / `doubao-seed-2.1-pro-0915`：模荐 120 / 600 ↔ 官方 6 / 30 元/M token → 120 / 600（常规在线推理·价表未标注版本号）

## 9. 抓取完整度

| 来源 | URL | 今日快照 | 状态 |
| --- | --- | --- | --- |
| 模荐接口 | https://modelrec.net/api/pricing | snapshots/2026-12-08/mojian-pricing.json | 可用，112 个模型 |
| 阿里云百炼 | https://help.aliyun.com/zh/model-studio/model-pricing | snapshots/2026-12-08/aliyun-model-pricing.html/.txt | 可用 |
| 智谱 | https://docs.bigmodel.cn/cn/guide/start/pricing | snapshots/2026-12-08/zhipu-pricing.html/.txt | 可用，正文同昨日 |
| MiniMax 国内 | https://platform.minimax.cn/docs/pricing/overview | snapshots/2026-12-08/minimax-cn-pricing.html/.txt | 可用，正文同昨日 |
| DeepSeek | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | snapshots/2026-12-08/deepseek-pricing.html/.txt | 可用，与昨日文件逐字节一致 |
| 火山方舟 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh | snapshots/2026-12-08/volcengine-ark-pricing.html/.txt | 可用；页内更新 2026.12.07 17:02:44 |

## 10. 红线回执

- 未编造官方价；找不到或映射不定 → 待确认 / 公开价目未见。
- 第三方 Wafer 不作一手来源；Seedream 以火山方舟为准。
- 折扣（如 qwen3.7-plus 限时8折、MiniMax-M3 永久五折）只标注，对账用目录原价。
- 峰谷 / 阶梯 / 缓存 / 按张秒次分项写清，不压成一个数。
- 未经 Mateo「可以同步」，不把建议写成已生效官网价。
