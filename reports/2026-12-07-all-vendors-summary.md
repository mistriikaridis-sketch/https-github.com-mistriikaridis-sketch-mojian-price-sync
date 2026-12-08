# 模荐在售六家价格对账总清单（2026-12-07）

供 Mateo 逐个比对。范围：阿里巴巴 56 + 智谱 28 + MiniMax 14 + DeepSeek 8 + 字节跳动 5 + Wafer 1，另含 `deepseek-v4-flash1`（vendor 空）。合计在架按接口 113；本清单按厂商分节。  
**只做对账与建议，不改生产价、不发布、不产生费用。** 未经「可以同步」不得写成已生效官网价格。

换算：¥1 = 20 积分，$1 = 140 积分（固定 1:7）。更稳妥：人民币原价 × 20。展示 Official $ 已四舍五入，不作一手反推。

---

## 一、建议改价（全部六家合计）

| # | 厂商 | 模型 | 模荐积分 | 官方目录原价 | 应积分 | 换算 | 官网 | 抓取（Asia/Shanghai） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | DeepSeek（vendor 空） | `deepseek-v4-flash1` | 入 20 / **出 20** | Flash 空闲 1 / **4** 元/百万 tokens | 20 / **80** | 4×20=80；疑 `completion_ratio` 1→4 | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | 2026-12-07 16:29 |

**其余五家建议改价：0。**  
单位/档位未对齐、缓存/峰谷、折扣、仅展示四舍五入 **一律不进本表**。

---

## 二、六家合计计数

| 厂商 | 上架 | 建议改价 | 完全一致 | 仅展示四舍五入 | 单位或档位未对齐 | 待确认/公开价目未见 | 在架但官方已改路由 | 专项报告 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 阿里巴巴 | 56 | 0 | 21 | 4 | 30 | 1 | 0 | `2026-12-07-alibaba-audit.md` |
| 智谱 | 28 | 0 | 15 | 3 | 9 | 1 | 0 | `2026-12-07-zhipu-audit.md` |
| MiniMax | 14 | 0 | 4 | 0 | 3 | 7 | 0 | `2026-12-07-minimax-audit.md` |
| DeepSeek+flash1 | 8+1 | 1 | 5 | 0 | 0 | 1 | 2 | `2026-12-07-deepseek-audit.md` |
| 字节跳动 | 5 | 0 | 4 | 0 | 1 | 0 | 0 | `2026-12-07-bytedance-audit.md` |
| Wafer | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 同上（Seedream 节） |
| **合计** | **113**※ | **1** | **49** | **7** | **44** | **10** | **2** | |

※ 接口 model_count=113；表中 DeepSeek 按 8+1 分列，与 113 一致。

---

## 三、按厂商分节（关键条目）

### 1. 阿里巴巴（56）

- 官网：https://help.aliyun.com/zh/model-studio/model-pricing （华北2 北京）
- 抓取：页内更新 2026-12-07 12:49:54；摘录 15:36:24 Asia/Shanghai
- 建议改价：无
- 完全一致 21：如 qwen-max 2.4/9.6→48/192；qwen3.7-max 12/36→240/720 等（见专项）
- 仅展示四舍五入 4：qwen-image-2.0 系列（如 0.2 元/张应 4，模荐 4.004）
- 单位或档位未对齐 30：文本多档（qwen-plus 等）、图片分项、视频按秒/分辨率（happyhorse / wan* 等）
- 待确认 1：`speech-2.8-turbo`（单价对齐，是否按字符累加接口未见）
- 详情：`reports/2026-12-07-alibaba-audit.md`

### 2. 智谱（28）

- 官网：https://docs.bigmodel.cn/cn/guide/start/pricing
- 抓取：2026-12-07 16:04 Asia/Shanghai（Last-Modified 2026-12-05 19:21:35 GMT）
- 建议改价：无
- 完全一致 15：如 GLM-5.3 8/28→160/560；CogView-4 0.06 元/次→1.2 等
- 仅展示四舍五入 3：CogVideoX-2、Vidu2-Image、Vidu2-Start-End
- 单位或档位未对齐 9：GLM-5.1 / 5-Turbo / 5 / 4.7 / 4.5-Air / 5V-Turbo / 4.6V / 4.6V-FlashX / 4.5V（模荐对齐其中一档，官方另有更高档）
- 公开价目未见·待确认 1：`GLM-4.5`（价目未列；模型页称即将下线，未写自动改路由）
- 详情：`reports/2026-12-07-zhipu-audit.md`

### 3. MiniMax（14）

- 官网：https://platform.minimax.cn/docs/pricing/overview
- 抓取：2026-12-07 16:29 Asia/Shanghai（页改 2026-12-03 20:19:43）
- 建议改价：无
- 完全一致 4：M3.1-Flash 1/4→20/80；image-01 / image-01-live 0.025→0.5；speech-2.8-hd 3.5 元/万字符→7000/百万字符刻度
- 单位或档位未对齐 3：M3（永久五折+多档）；H3（按秒多档）；Hailuo-2.3（按视频多档，70 积分仅齐 1080P 6s）
- 公开价目未见·待确认 7：全部 M2 / M2.1 / M2.5 / M2.7 及 highspeed
- 详情：`reports/2026-12-07-minimax-audit.md`

### 4. DeepSeek（8 + flash1）

- 官网：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
- 抓取：2026-12-07 16:29 Asia/Shanghai
- **建议改价 1**：`deepseek-v4-flash1` 输出 20→80（见上表）
- 完全一致 5：deepseek-flash、DeepSeek-V4.1-Flash、deepseek-v4.1-flash-1017、deepseek-v4-pro、deepseek-v4-pro-0813（均按**空闲**价；高峰 2 倍另注）
- 在架但官方已改路由 2：deepseek-v4-flash、DeepSeek-V4-Flash-Vision-Exp → 由 V4.1-Flash-1017 承接，按 Flash 价
- 公开价目未见·待确认 1：deepseek-v4-flash-0731（脚注未列该 ID）
- 详情：`reports/2026-12-07-deepseek-audit.md`

### 5. 字节跳动（5）

- 官网：https://docs.volcengine.com/docs/ark/model-pricing?lang=zh
- 抓取：浏览器摘录 2026-12-07 11:18–11:24 Asia/Shanghai（页更 2026.12.05 23:28:14）；curl 复核 16:29
- 建议改价：无
- 完全一致 4：四个 `doubao-seed-*-pro*` → 官方 Seed-2.1-pro 常规 6/30 元/M token → 120/600（价表无版本号后缀）
- 单位或档位未对齐 1：`doubao-seedance-2-0-260128` — 官方元/M token 多分辨率；模荐 tiered_expr 中 1080p 档数字等于官方 480p/720p（46/28）而非官方 1080p（51/31）；4K 一致；定价表 $0 / 广场动态计费
- 详情：`reports/2026-12-07-bytedance-audit.md`

### 6. Wafer（1）

- 官方价以火山方舟为准（同上 URL）；Wafer 聚合页不作一手
- `doubao-seedream-5-0-pro-260628`：单位或档位未对齐 — 官方元/张多像素/场景档（单图高档 0.60→应 12）；模荐无 suidian_unit、model_price=0.085→推导 11.9；多档优先，不单列改价
- 详情：见字节报告 Seedream 节

---

## 四、官方已上新、模荐未上架（摘，有标价）

| 厂商 | 模型 | 官方价摘要 | 合积分（×20） | 来源 |
| --- | --- | --- | --- | --- |
| 智谱 | GLM-5.4 | 8/28 元/百万 Tokens | 160/560 | bigmodel 定价页 |
| 智谱 | GLM-5.3-FlashX-Legal | 2/7 | 40/140 | 同上 |
| MiniMax | MiniMax-M4 | 5/20（缓存 0.30） | 100/400 | minimax.cn 定价概览 |
| MiniMax | MiniMax-H3-Image（及 Highspeed） | 文15/图入10或20/图出25或50 元/百万 tokens | 多档 | 同上 |
| MiniMax | H3-Highspeed / Lite、Hailuo-2.3-Fast 等 | 按秒或按视频多档 | 多档 | 同上 |
| 火山 | Doubao-Seed-Evolving | 6/30 元/M token | 120/600 | 方舟模型价格 |
| 火山 | Seed-2.1-lite / turbo | 0.80/2.70；3.00/15.00 | 16/54；60/300 | 同上 |
| 火山 | Seedance-2.5 / 2.5-flash、Seedream-5.5 等 | 多档 | 多档 | 同上 |

阿里专项未单列「上新未上架」总表；百炼页模型极多，未在本总清单逐一扩写。

---

## 五、仍缺一手 / 需浏览器补抓

| 项 | 原因 |
| --- | --- |
| MiniMax M2.x 七个 | 国内公开定价概览无价；未登录、未猜价 |
| `deepseek-v4-flash-0731` | 官方脚注未列该 ID |
| 智谱 `GLM-4.5` | 价目页未见现行目录价 |
| 火山价表版本号 | Seed/Seedance/Seedream 的 260915 等 ID 价表未标注（名称级已对齐） |
| Seedance 最低 token 用量表 | 浏览器摘录注明为站外表，本次未打开 |
| Wafer / OpenRouter 聚合页 | 不作一手；Seedream 已用火山 |

---

## 六、文件索引

| 文件 | 用途 |
| --- | --- |
| `reports/2026-12-07-all-vendors-summary.md` | 本总清单 |
| `reports/2026-12-07-four-vendors-summary.md` | 四家精核短汇总 |
| `reports/2026-12-07-alibaba-audit.md` | 阿里精核 |
| `reports/2026-12-07-zhipu-audit.md` | 智谱精核 |
| `reports/2026-12-07-bytedance-audit.md` | 字节+Wafer |
| `reports/2026-12-07-deepseek-audit.md` | DeepSeek |
| `reports/2026-12-07-minimax-audit.md` | MiniMax |
| `snapshots/2026-12-07/official/*-official-prices.md` | 官方价摘录 |
| `snapshots/2026-12-07/browser/volcengine-official-prices.md` | 火山浏览器全文摘录 |

pricing_version：`a42d372ccf0b5dd13ecf71203521f9d2`（16:29 接口复核与 10:59 快照同版本）。
