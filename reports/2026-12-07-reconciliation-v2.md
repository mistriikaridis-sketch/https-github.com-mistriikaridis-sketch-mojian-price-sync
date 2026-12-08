# 模荐经纬价格对账报告 v2（严格分类 · 2026-12-07）

> **性质**：对账 + 分类，**待人审，尚未生效**。未改生产价。精度复核见同目录 `2026-12-07-precision-audit.md`。

> 对账/复核时间：2026-12-07 11:21 Asia/Shanghai；快照：2026-12-07 11:00–11:04 Asia/Shanghai；pricing_version 见 `mojian-pricing.json`。


## 1. 摘要

| 严格分类 | 条数 |
| --- | ---: |
| 完全一致 | 55 |
| 仅展示四舍五入 | 16 |
| 差异 | 1 |
| 单位或档位未对齐 | 29 |
| 待确认 | 1 |
| 公开价目未见·待确认 | 9 |
| 在架但官方已改路由 | 2 |
| **合计** | **113** |

换算：¥1=20 积分，$1=140 积分（1:7）。积分核对优先「官方人民币原价×20」。展示 Official $ 不反推。

DeepSeek 目录对齐**空闲时段**价；高峰约为 2×，需产品决定是否分项展示。


## 2. 差异（单位+档位已对齐，数字仍不同）（1）

### deepseek-v4-flash1（〈vendor缺失〉）

- 模荐积分 in/out：**20/20**；quota_type=0；pricing_kind=text；Official$=0.142857/0.142857
- 官方人民币：1.0/4.0；单位：元/百万tokens；档位：空闲（若映射 Flash）
- 按¥×20 应算积分：20/80
- 说明：vendor_name 缺失；假定 Flash 空闲价。输入 20==20；输出 20≠80。差额计算：20-80=-60（第一版误写差额0.0）。疑 completion_ratio=1 配错（应为4）。
- 来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ ；快照：`deepseek-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai


## 3. 仅展示四舍五入（16）

### CogVideoX-2（智谱）

- 模荐积分 in/out：**9.94/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：0.5/None；单位：元/次；档位：多分辨率（历史accordion）
- 按¥×20 应算积分：10/—
- 说明：应 10.0/None（CNY 0.5/None×20）；模荐 9.94/None；model_price=0.071 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### CogVideoX-3（智谱）

- 模荐积分 in/out：**20/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：1.0/None；单位：元/次；档位：多分辨率
- 按¥×20 应算积分：20/—
- 说明：应 20.0/None（CNY 1.0/None×20）；模荐 19.9999996/None；model_price=0.14285714 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### CogView-4（智谱）

- 模荐积分 in/out：**1.2/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.06/None；单位：元/次；档位：多分辨率（历史accordion）
- 按¥×20 应算积分：1.2/—
- 说明：应 1.2/None（CNY 0.06/None×20）；模荐 1.2000001999999999/None；model_price=0.00857143 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-Image（智谱）

- 模荐积分 in/out：**2/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.1/None；单位：元/次；档位：多分辨率
- 按¥×20 应算积分：2/—
- 说明：应 2.0/None（CNY 0.1/None×20）；模荐 1.9999994/None；model_price=0.01428571 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### Vidu2-Image（智谱）

- 模荐积分 in/out：**25.06/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：1.25/None；单位：元/次；档位：720p（历史accordion）
- 按¥×20 应算积分：25/—
- 说明：应 25.0/None（CNY 1.25/None×20）；模荐 25.06/None；model_price=0.179 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### Vidu2-Reference（智谱）

- 模荐积分 in/out：**49.98/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：2.5/None；单位：元/次；档位：720p（历史accordion）
- 按¥×20 应算积分：50/—
- 说明：应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### Vidu2-Start-End（智谱）

- 模荐积分 in/out：**25.06/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：1.25/None；单位：元/次；档位：720p（历史accordion）
- 按¥×20 应算积分：25/—
- 说明：应 25.0/None（CNY 1.25/None×20）；模荐 25.06/None；model_price=0.179 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### ViduQ1-Image（智谱）

- 模荐积分 in/out：**49.98/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：2.5/None；单位：元/次；档位：1080p 图生视频（历史accordion）
- 按¥×20 应算积分：50/—
- 说明：应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### ViduQ1-Start-End（智谱）

- 模荐积分 in/out：**49.98/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：2.5/None；单位：元/次；档位：1080p（历史accordion）
- 按¥×20 应算积分：50/—
- 说明：应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### ViduQ1-Text（智谱）

- 模荐积分 in/out：**49.98/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：2.5/None；单位：元/次；档位：1080p（历史accordion）
- 按¥×20 应算积分：50/—
- 说明：应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen-image-2.0（阿里巴巴）

- 模荐积分 in/out：**4.004/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.2/None；单位：元/张；档位：华北2北京
- 按¥×20 应算积分：4/—
- 说明：应 4.0/None（CNY 0.2/None×20）；模荐 4.0040000000000004/None；model_price=0.0286 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen-image-2.0-pro（阿里巴巴）

- 模荐积分 in/out：**9.996/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.5/None；单位：元/张；档位：华北2北京
- 按¥×20 应算积分：10/—
- 说明：应 10.0/None（CNY 0.5/None×20）；模荐 9.996/None；model_price=0.0714 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen-image-2.1-pro（阿里巴巴）

- 模荐积分 in/out：**5/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.25/None；单位：元/张；档位：华北2北京
- 按¥×20 应算积分：5/—
- 说明：应 5.0/None（CNY 0.25/None×20）；模荐 5.000000600000001/None；model_price=0.03571429 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen-image-2.1-turbo（阿里巴巴）

- 模荐积分 in/out：**2/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.1/None；单位：元/张；档位：华北2北京
- 按¥×20 应算积分：2/—
- 说明：应 2.0/None（CNY 0.1/None×20）；模荐 1.9999994/None；model_price=0.01428571 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen-image-3.0（阿里巴巴）

- 模荐积分 in/out：**3.6/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.18/None；单位：元/张(输出1k)；档位：输出1k；另输入0.02元/张
- 按¥×20 应算积分：3.6/—
- 说明：应 3.5999999999999996/None（CNY 0.18/None×20）；模荐 3.6000006/None；model_price=0.02571429 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen-image-3.0-pro（阿里巴巴）

- 模荐积分 in/out：**5/—**；quota_type=1；pricing_kind=image_generate；Official$=—/—
- 官方人民币：0.25/None；单位：元/张(输出1k)；档位：输出1k；另输入0.02元/张
- 按¥×20 应算积分：5/—
- 说明：应 5.0/None（CNY 0.25/None×20）；模荐 5.000000600000001/None；model_price=0.03571429 completion_ratio=0；差额可归因于美元中间列/浮点截断
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai


## 4. 单位或档位未对齐（29）

### MiniMax-H3（MiniMax）

- 模荐积分 in/out：**16/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方人民币：0.8/None；单位：元/秒(输出视频)；档位：2K 输出
- 官方分档：{'2K': 0.8, '768P': 0.5}
- 现价像哪档（仅观察）：['数字对齐 2K ¥0.80/秒 → 16积分（浮点 15.999999）']
- 说明：官方分 2K/768P 等多档+输入素材费；模荐单点。数字接近 2K 档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-Hailuo-2.3（MiniMax）

- 模荐积分 in/out：**70/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'文/图生 768P 6s': 2.0, '768P 10s': 4.0, '1080P 6s': 3.5}
- 现价像哪档（仅观察）：['≈每秒价·1080P 6s(3.5元/秒)']
- 说明：模荐单点70积分=3.5元，仅对齐 1080P 6s 一档
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M3（MiniMax）

- 模荐积分 in/out：**42/168**；quota_type=0；pricing_kind=text；Official$=0.3/1.2
- 官方人民币：2.1/8.4；单位：元/百万 tokens；档位：历史accordion · ≤512k 永久五折后
- 按¥×20 应算积分：42/168
- 说明：数字对齐所引档「历史accordion · ≤512k 永久五折后」：2.1/8.4→42.0/168.0；但官方另有档位未在模荐展开。>512k 五折后 4.20/16.80；优先档×1.5
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### doubao-seedream-5-0-pro-260628（Wafer）

- 模荐积分 in/out：**11.9/—**；quota_type=1；pricing_kind=text；Official$=—/—
- 官方人民币：0.6/None；单位：元/张(输出)；档位：单图生成 P>2.61M
- 按¥×20 应算积分：12/—
- 说明：模荐 11.9 vs 应 12（0.60×20）。差 0.1 来自 model_price=0.085 截断（0.60/7≈0.085714→×140=12）。且官方多像素/场景档，模荐单点。
- 来源：https://www.volcengine.com/docs/82379/1544106 ；快照：`volcengine-1544106.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### doubao-seedance-2-0-260128（字节跳动）

- 模荐积分 in/out：**280/—**；quota_type=1；pricing_kind=text；Official$=—/—
- 官方5秒估算示例（非固定打包）：{'480p': 2.31, '720p': 4.97, '1080p': 12.39, '4K': 25.27}
- token单价：{'480p/720p 输入不含视频': 46.0, '1080p': 51.0, '4K': 26.0, '480p/720p 输入含视频': 28.0, '1080p 含视频': 31.0, '4K 含视频': 16.0}
- 说明：官方按 token 计费；5秒示例价仅估算。模荐单点280积分≈14元，未精确落在任一5秒示例档；pricing_kind=text 疑误
- 来源：https://www.volcengine.com/docs/82379/1544106 ；快照：`volcengine-1544106.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-4.5-Air（智谱）

- 模荐积分 in/out：**16/120**；quota_type=0；pricing_kind=text；Official$=0.114286/0.857143
- 官方人民币：0.8/6；单位：元/百万Tokens；档位：输入[0,32K)·输出≥0.2K（历史accordion）
- 按¥×20 应算积分：16/120
- 说明：数字对齐所引档「输入[0,32K)·输出≥0.2K（历史accordion）」：0.8/6→16.0/120；但官方另有档位未在模荐展开。另有同输入输出[0,0.2K) 出2；输入[32K,128K) 1.2/8
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-4.5V（智谱）

- 模荐积分 in/out：**40/120**；quota_type=0；pricing_kind=image_recognize；Official$=0.285714/0.857143
- 官方人民币：2/6；单位：元/百万Tokens；档位：输入[0,32K)
- 按¥×20 应算积分：40/120
- 说明：数字对齐所引档「输入[0,32K)」：2/6→40/120；但官方另有档位未在模荐展开。[32K,64K) 4/12
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-4.6V（智谱）

- 模荐积分 in/out：**20/60**；quota_type=0；pricing_kind=image_recognize；Official$=0.142857/0.428571
- 官方人民币：1/3；单位：元/百万Tokens；档位：输入[0,32K)
- 按¥×20 应算积分：20/60
- 说明：数字对齐所引档「输入[0,32K)」：1/3→20/60；但官方另有档位未在模荐展开。[32K,128K) 2/6
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-4.6V-FlashX（智谱）

- 模荐积分 in/out：**3/30**；quota_type=0；pricing_kind=image_recognize；Official$=0.0214286/0.214286
- 官方人民币：0.15/1.5；单位：元/百万Tokens；档位：输入[0,32K)
- 按¥×20 应算积分：3/30
- 说明：数字对齐所引档「输入[0,32K)」：0.15/1.5→3.0/30.0；但官方另有档位未在模荐展开。[32K,128K) 0.3/3
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-4.7（智谱）

- 模荐积分 in/out：**40/160**；quota_type=0；pricing_kind=text；Official$=0.285714/1.14286
- 官方人民币：2/8；单位：元/百万Tokens；档位：输入[0,32K)·输出[0,0.2K)
- 按¥×20 应算积分：40/160
- 说明：数字对齐所引档「输入[0,32K)·输出[0,0.2K)」：2/8→40/160；但官方另有档位未在模荐展开。同输入出≥0.2K 为 3/14；输入[32K,200K) 4/16
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-5（智谱）

- 模荐积分 in/out：**80/360**；quota_type=0；pricing_kind=text；Official$=0.571429/2.57143
- 官方人民币：4/18；单位：元/百万Tokens；档位：输入[0,32K)
- 按¥×20 应算积分：80/360
- 说明：数字对齐所引档「输入[0,32K)」：4/18→80/360；但官方另有档位未在模荐展开。≥32K 为 6/22
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-5-Turbo（智谱）

- 模荐积分 in/out：**100/440**；quota_type=0；pricing_kind=text；Official$=0.714286/3.14286
- 官方人民币：5/22；单位：元/百万Tokens；档位：输入[0,32K)
- 按¥×20 应算积分：100/440
- 说明：数字对齐所引档「输入[0,32K)」：5/22→100/440；但官方另有档位未在模荐展开。≥32K 为 7/26
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-5.1（智谱）

- 模荐积分 in/out：**120/480**；quota_type=0；pricing_kind=text；Official$=0.857143/3.42857
- 官方人民币：6/24；单位：元/百万Tokens；档位：输入[0,32K)
- 按¥×20 应算积分：120/480
- 说明：数字对齐所引档「输入[0,32K)」：6/24→120/480；但官方另有档位未在模荐展开。≥32K 为 8/28
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-5V-Turbo（智谱）

- 模荐积分 in/out：**100/440**；quota_type=0；pricing_kind=image_recognize；Official$=0.714286/3.14286
- 官方人民币：5/22；单位：元/百万Tokens；档位：输入[0,32K)
- 按¥×20 应算积分：100/440
- 说明：数字对齐所引档「输入[0,32K)」：5/22→100/440；但官方另有档位未在模荐展开。≥32K 为 7/26
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### happyhorse-1.0-video-edit（阿里巴巴）

- 模荐积分 in/out：**18/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'720P': 0.9, '1080P': 1.6}
- 现价像哪档（仅观察）：['≈每秒价·720P(0.9元/秒)']
- 说明：输入和输出均按视频秒数计费
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### happyhorse-1.1-i2v（阿里巴巴）

- 模荐积分 in/out：**9/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'480P': 0.45, '720P': 0.9, '1080P': 1.2}
- 现价像哪档（仅观察）：['≈每秒价·480P(0.45元/秒)']
- 说明：输出按成功生成视频秒数；分分辨率
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### happyhorse-1.1-r2v（阿里巴巴）

- 模荐积分 in/out：**9/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'480P': 0.45, '720P': 0.9, '1080P': 1.2}
- 现价像哪档（仅观察）：['≈每秒价·480P(0.45元/秒)']
- 说明：输出按成功生成视频秒数；分分辨率
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### happyhorse-1.1-t2v（阿里巴巴）

- 模荐积分 in/out：**9/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'480P': 0.45, '720P': 0.9, '1080P': 1.2}
- 现价像哪档（仅观察）：['≈每秒价·480P(0.45元/秒)']
- 说明：输出按成功生成视频秒数；分分辨率
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen-plus（阿里巴巴）

- 模荐积分 in/out：**16/40**；quota_type=0；pricing_kind=text；Official$=0.114286/0.285714
- 官方人民币：0.8/2；单位：元/百万Token；档位：0<Token≤128K · 输出列取非思维链价2
- 按¥×20 应算积分：16/40
- 说明：数字对齐所引档「0<Token≤128K · 输出列取非思维链价2」：0.8/2→16.0/40；但官方另有档位未在模荐展开。同档思维链+回答为8；更高阶梯 128K-256K 输入2.4/出20/思维链24；256K-1M 4.8/48/64
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### qwen3.5-plus（阿里巴巴）

- 模荐积分 in/out：**16/96**；quota_type=0；pricing_kind=text；Official$=0.114286/0.685714
- 官方人民币：0.8/4.8；单位：元/百万Token；档位：0<Token≤128K
- 按¥×20 应算积分：16/96
- 说明：数字对齐所引档「0<Token≤128K」：0.8/4.8→16.0/96.0；但官方另有档位未在模荐展开。另有 128K-256K 2/12；256K-1M 4/24
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.2-i2v-flash（阿里巴巴）

- 模荐积分 in/out：**9.66/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'无声480P': 0.1, '无声720P': 0.2, '无声1080P': 0.48}
- 现价像哪档（仅观察）：['≈每秒价·无声1080P(0.48元/秒)']
- 说明：输入不计费，输出按成功生成的视频秒数计费
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.2-i2v-plus（阿里巴巴）

- 模荐积分 in/out：**14/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'无声480P': 0.14, '无声1080P': 0.7}
- 现价像哪档（仅观察）：['≈无声480P×5秒(0.14×5=0.70元)', '≈每秒价·无声1080P(0.7元/秒)']
- 说明：输入不计费，输出按成功生成的视频秒数计费
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.5-i2v-preview（阿里巴巴）

- 模荐积分 in/out：**20.02/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'有声480P': 0.3, '有声720P': 0.6, '有声1080P': 1.0}
- 现价像哪档（仅观察）：['≈每秒价·有声1080P(1.0元/秒)']
- 说明：输入不计费，输出按成功生成的视频秒数计费
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.6-i2v（阿里巴巴）

- 模荐积分 in/out：**20.02/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'有声720P': 0.6, '有声1080P': 1.0}
- 现价像哪档（仅观察）：['≈每秒价·有声1080P(1.0元/秒)']
- 说明：输入不计费，输出按成功生成的视频秒数计费
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.6-i2v-flash（阿里巴巴）

- 模荐积分 in/out：**7/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'有声720P': 0.3, '有声1080P': 0.5, '无声720P': 0.15, '无声1080P': 0.25}
- 说明：输入不计费，输出按成功生成的视频秒数计费；分有声/无声与分辨率
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan3.0-video（阿里巴巴）

- 模荐积分 in/out：**6/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'480P': 0.3, '720P': 0.6, '1080P': 1.2}
- 现价像哪档（仅观察）：['≈每秒价·480P(0.3元/秒)']
- 说明：输入视频和输出视频均按视频秒数计费；计费时长=输入+输出
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan3.0-video-prime（阿里巴巴）

- 模荐积分 in/out：**9/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'480P': 0.45, '720P': 0.9, '1080P': 1.8}
- 现价像哪档（仅观察）：['≈每秒价·480P(0.45元/秒)']
- 说明：输入视频和输出视频均按视频秒数计费；计费时长=输入+输出
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wanx2.1-i2v-plus（阿里巴巴）

- 模荐积分 in/out：**14/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'无声720P': 0.7}
- 现价像哪档（仅观察）：['≈每秒价·无声720P(0.7元/秒)']
- 说明：输入不计费，输出按成功生成的视频秒数计费
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wanx2.1-i2v-turbo（阿里巴巴）

- 模荐积分 in/out：**4.76/—**；quota_type=1；pricing_kind=video_generate；Official$=—/—
- 官方分档：{'无声480P': 0.24, '无声720P': 0.24}
- 现价像哪档（仅观察）：['≈每秒价·无声480P(0.24元/秒)', '≈每秒价·无声720P(0.24元/秒)']
- 说明：输入不计费，输出按成功生成的视频秒数计费
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai


## 5. 待确认（1）

### speech-2.8-turbo（阿里巴巴）

- 模荐积分 in/out：**40/—**；quota_type=1；pricing_kind=speech_synthesis；Official$=—/—
- 官方人民币：2.0/None；单位：元/万字符；档位：百炼页 MiniMax/speech-2.8-turbo；复刻音色另9.9元/音色（首次合成时收取）
- 说明：官方单位已明确为每万字符2元。模荐 qt=1 单点≈40积分=2元，与「每万字符」数字一致，但公开接口无法确认实际是否按字符数累加计费。
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；快照：`aliyun-model-pricing.txt` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai


## 6. 公开价目未见·待确认（不得写成已确认下线）（9）

### deepseek-v4-flash-0731（DeepSeek）

- 模荐积分 in/out：**20/80**；quota_type=0；pricing_kind=text；Official$=0.142857/0.571429
- 官方人民币：1.0/4.0；单位：元/百万tokens；档位：None
- 说明：公开价目脚注未列出该 ID（仅列 deepseek-v4-flash / deepseek-v4-flash-vision-exp）。模荐价与 Flash 空闲价一致，但不能据此确认官方路由。
- 来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ ；快照：`deepseek-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M2（MiniMax）

- 模荐积分 in/out：**42/168**；quota_type=0；pricing_kind=text；Official$=0.3/1.2
- 说明：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M2.1（MiniMax）

- 模荐积分 in/out：**42/168**；quota_type=0；pricing_kind=text；Official$=0.3/1.2
- 说明：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M2.1-highspeed（MiniMax）

- 模荐积分 in/out：**84/336**；quota_type=0；pricing_kind=text；Official$=0.6/2.4
- 说明：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M2.5（MiniMax）

- 模荐积分 in/out：**42/168**；quota_type=0；pricing_kind=text；Official$=0.3/1.2
- 说明：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M2.5-highspeed（MiniMax）

- 模荐积分 in/out：**84/336**；quota_type=0；pricing_kind=text；Official$=0.6/2.4
- 说明：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M2.7（MiniMax）

- 模荐积分 in/out：**42/168**；quota_type=0；pricing_kind=text；Official$=0.3/1.2
- 说明：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### MiniMax-M2.7-highspeed（MiniMax）

- 模荐积分 in/out：**84/336**；quota_type=0；pricing_kind=text；Official$=0.6/2.4
- 说明：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- 来源：https://platform.minimax.cn/docs/pricing/overview ；快照：`minimax-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### GLM-4.5（智谱）

- 模荐积分 in/out：**80/280**；quota_type=0；pricing_kind=text；Official$=0.571429/2
- 说明：现行 zhipu-pricing.md 未列出 GLM-4.5（有 GLM-4.5-Air / GLM-4.5V）。不得写成已确认下线。
- 来源：https://docs.bigmodel.cn/cn/guide/start/pricing ；快照：`zhipu-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai


## 7. 在架但官方已改路由（有原文依据）（2）

### DeepSeek-V4-Flash-Vision-Exp（DeepSeek）

- 模荐积分 in/out：**20/80**；quota_type=0；pricing_kind=text；Official$=0.142857/0.571429
- 官方人民币：1.0/4.0；单位：元/百万tokens；档位：空闲（按 Flash 计费）
- 按¥×20 应算积分：20/80
- 说明：同上脚注(1)，原文列出 deepseek-v4-flash-vision-exp。
- 来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ ；快照：`deepseek-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### deepseek-v4-flash（DeepSeek）

- 模荐积分 in/out：**20/80**；quota_type=0；pricing_kind=text；Official$=0.142857/0.571429
- 官方人民币：1.0/4.0；单位：元/百万tokens；档位：空闲（按 Flash 计费）
- 按¥×20 应算积分：20/80
- 说明：脚注(1)：旧模型名 deepseek-v4-flash、deepseek-v4-flash-vision-exp 仍可调用，但对应模型已下线，请求由 DeepSeek-V4.1-Flash-1017 提供服务，并按 Flash 价格计费。
- 来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ ；快照：`deepseek-pricing.md` ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai


## 8. 完全一致（55）

单位与所引档位一致，且积分 **精确等于** 官方人民币原价×20。

- DeepSeek / DeepSeek-V4.1-Flash：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 20/80
- DeepSeek / deepseek-flash：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 20/80
- DeepSeek / deepseek-v4-pro：模荐 90/270 ↔ 官方 CNY 4.5/13.5 → 90/270
- DeepSeek / deepseek-v4-pro-0813：模荐 90/270 ↔ 官方 CNY 4.5/13.5 → 90/270
- DeepSeek / deepseek-v4.1-flash-1017：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 20/80
- MiniMax / MiniMax-M3.1-Flash：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 20/80
- MiniMax / image-01：模荐 0.5/— ↔ 官方 CNY 0.025/None → 0.5/—
- MiniMax / image-01-live：模荐 0.5/— ↔ 官方 CNY 0.025/None → 0.5/—
- MiniMax / speech-2.8-hd：模荐 7000/0 ↔ 官方 CNY 3.5/None → 7000/0；模荐 qt=0 以「百万字符」刻度展示：3.5元/万字符 = 350元/百万字符 → 7000积分/百万字符
- 字节跳动 / doubao-seed-2-1-pro-260628：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 120/600；主 URL docs.volcengine.com/.../ark/model-pricing 为 JS 壳，本次用 82379/1544106；页内更新 2026-12-05
- 字节跳动 / doubao-seed-2-1-pro-260915：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 120/600；主 URL docs.volcengine.com/.../ark/model-pricing 为 JS 壳，本次用 82379/1544106；页内更新 2026-12-05
- 字节跳动 / doubao-seed-2.1-pro：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 120/600；主 URL docs.volcengine.com/.../ark/model-pricing 为 JS 壳，本次用 82379/1544106；页内更新 2026-12-05
- 字节跳动 / doubao-seed-2.1-pro-0915：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 120/600；主 URL docs.volcengine.com/.../ark/model-pricing 为 JS 壳，本次用 82379/1544106；页内更新 2026-12-05
- 智谱 / CodeGeeX-4：模荐 2/0 ↔ 官方 CNY 0.1/None → 2/—
- 智谱 / Embedding-3：模荐 10/0 ↔ 官方 CNY 0.5/None → 10/—
- 智谱 / GLM-4-Plus：模荐 100/100 ↔ 官方 CNY 5/5 → 100/100
- 智谱 / GLM-4.7-FlashX：模荐 10/60 ↔ 官方 CNY 0.5/3 → 10/60
- 智谱 / GLM-5.2：模荐 160/560 ↔ 官方 CNY 8/28 → 160/560
- 智谱 / GLM-5.3：模荐 160/560 ↔ 官方 CNY 8/28 → 160/560
- 智谱 / GLM-5.3-Flash：模荐 16/56 ↔ 官方 CNY 0.8/2.8 → 16/56
- 智谱 / GLM-5.3-FlashX：模荐 40/140 ↔ 官方 CNY 2/7 → 40/140
- 阿里巴巴 / qwen-doc-turbo：模荐 12/20 ↔ 官方 CNY 0.6/1 → 12/20
- 阿里巴巴 / qwen-flash：模荐 3/30 ↔ 官方 CNY 0.15/1.5 → 3/30
- 阿里巴巴 / qwen-long：模荐 10/40 ↔ 官方 CNY 0.5/2 → 10/40
- 阿里巴巴 / qwen-max：模荐 48/192 ↔ 官方 CNY 2.4/9.6 → 48/192
- 阿里巴巴 / qwen-mt-flash：模荐 14/39 ↔ 官方 CNY 0.7/1.95 → 14/39
- 阿里巴巴 / qwen-mt-lite：模荐 12/32 ↔ 官方 CNY 0.6/1.6 → 12/32
- 阿里巴巴 / qwen-mt-plus：模荐 36/108 ↔ 官方 CNY 1.8/5.4 → 36/108
- 阿里巴巴 / qwen-vl-ocr：模荐 6/10 ↔ 官方 CNY 0.3/0.5 → 6/10
- 阿里巴巴 / qwen3-coder-flash：模荐 20/80 ↔ 官方 CNY 1/4 → 20/80
- 阿里巴巴 / qwen3-vl-plus：模荐 20/200 ↔ 官方 CNY 1/10 → 20/200
- 阿里巴巴 / qwen3.5-122b-a10b：模荐 16/128 ↔ 官方 CNY 0.8/6.4 → 16/128
- 阿里巴巴 / qwen3.5-27b：模荐 12/96 ↔ 官方 CNY 0.6/4.8 → 12/96
- 阿里巴巴 / qwen3.5-35b-a3b：模荐 8/64 ↔ 官方 CNY 0.4/3.2 → 8/64
- 阿里巴巴 / qwen3.5-397b-a17b：模荐 24/144 ↔ 官方 CNY 1.2/7.2 → 24/144
- 阿里巴巴 / qwen3.5-flash：模荐 4/40 ↔ 官方 CNY 0.2/2 → 4/40
- 阿里巴巴 / qwen3.5-ocr：模荐 10/40 ↔ 官方 CNY 0.5/2 → 10/40
- 阿里巴巴 / qwen3.6-27b：模荐 60/360 ↔ 官方 CNY 3/18 → 60/360
- 阿里巴巴 / qwen3.6-35b-a3b：模荐 36/216 ↔ 官方 CNY 1.8/10.8 → 36/216
- 阿里巴巴 / qwen3.6-flash：模荐 24/144 ↔ 官方 CNY 1.2/7.2 → 24/144
- 阿里巴巴 / qwen3.6-plus：模荐 40/240 ↔ 官方 CNY 2/12 → 40/240
- 阿里巴巴 / qwen3.7-flash：模荐 4/16 ↔ 官方 CNY 0.2/0.8 → 4/16
- 阿里巴巴 / qwen3.7-flash-2026-07-15：模荐 4/16 ↔ 官方 CNY 0.2/0.8 → 4/16
- 阿里巴巴 / qwen3.7-max：模荐 240/720 ↔ 官方 CNY 12/36 → 240/720
- 阿里巴巴 / qwen3.7-plus：模荐 40/160 ↔ 官方 CNY 2/8 → 40/160
- 阿里巴巴 / qwen3.7-text-embedding：模荐 10/0 ↔ 官方 CNY 0.5/None → 10/—
- 阿里巴巴 / qwen3.7-text-embedding-flash：模荐 2.5/0 ↔ 官方 CNY 0.125/None → 2.5/—
- 阿里巴巴 / qwen3.7-text-rerank：模荐 10/0 ↔ 官方 CNY 0.5/None → 10/—
- 阿里巴巴 / qwen3.8-2.4t-a95b：模荐 240/720 ↔ 官方 CNY 12/36 → 240/720
- 阿里巴巴 / qwen3.8-27b：模荐 60/240 ↔ 官方 CNY 3/12 → 60/240
- 阿里巴巴 / qwen3.8-flash：模荐 16/54 ↔ 官方 CNY 0.8/2.7 → 16/54
- 阿里巴巴 / qwen3.8-max：模荐 240/720 ↔ 官方 CNY 12/36 → 240/720
- 阿里巴巴 / qwen3.8-omni-flash：模荐 16/54 ↔ 官方 CNY 0.8/2.7 → 16/54
- 阿里巴巴 / tongyi-xiaomi-analysis-flash：模荐 4/8 ↔ 官方 CNY 0.2/0.4 → 4/8
- 阿里巴巴 / tongyi-xiaomi-analysis-pro：模荐 20/54 ↔ 官方 CNY 1.0/2.7 → 20/54


## 9. 官方已上新但模荐未上架（重点）

仅列已对照厂商、与在架产品线对应的主力新模型（价格均来自本次快照原文）：

| 模型 | 厂商 | 官方人民币 | 应算积分 | 来源 |
| --- | --- | --- | --- | --- |
| GLM-5.4 | 智谱 | 8/28 元/百万Tokens | 160/560 | https://docs.bigmodel.cn/cn/guide/start/pricing |
| MiniMax-M4 | MiniMax | 5/20 元/百万tokens | 100/400 | https://platform.minimax.cn/docs/pricing/overview |
| MiniMax-H3-Image / Highspeed | MiniMax | 按 token（文15/图入10或20/图出25或50）；另有单张参考测算 | 不宜压成单点 | 同上 |
| Doubao-Seed-Evolving | 字节跳动 | 6/30 元/M token（输入[0,1024]） | 120/600 | https://www.volcengine.com/docs/82379/1544106 |
| Doubao-Seed-2.1-lite | 字节跳动 | 0.80 / 2.70 | 16/54 | 同上 |
| Doubao-Seed-2.1-turbo | 字节跳动 | 3.00 / 15.00（输入[0,256]） | 60/300 | 同上 |
| Doubao-Seedance-2.5 / 2.5-flash | 字节跳动 | 按元/M token + 分辨率；5秒示例另列 | 多档 | 同上 |
| Doubao-Seedream-5.5 | 字节跳动 | 输入0.05；输出按像素档 0.13/0.23/0.52 | 多档 | 同上 |

## 10. 抓取完整度

| 厂商 | URL | 快照 | 状态 |
| --- | --- | --- | --- |
| 阿里云百炼 | https://help.aliyun.com/zh/model-studio/model-pricing | aliyun-model-pricing.txt / .html / aliyun-pricing.md | 可用；阶梯建议浏览器再截 |
| 智谱 | https://docs.bigmodel.cn/cn/guide/start/pricing | zhipu-pricing.md | 可用 |
| MiniMax 国内 | https://platform.minimax.cn/docs/pricing/overview | minimax-pricing.md | 可用 |
| DeepSeek | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | deepseek-pricing.md | 可用 |
| 火山方舟主URL | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh | volcengine-ark-pricing.html | **JS壳，不完整** |
| 火山 82379/1544106 | https://www.volcengine.com/docs/82379/1544106 | volcengine-1544106.txt | **可用**（页内更新2026-12-05）；建议浏览器复核主URL |
| 浏览器摘录目录 | snapshots/.../browser/ | — | **不存在** |

## 11. 红线回执

- 未编造官方价；找不到或映射不定 → 待确认/公开价目未见

- 第三方 Wafer 不作一手来源；Seedream 以火山为准

- 折扣（如 qwen3.7-plus 限时8折）只标注，对账用原价

- 峰谷/阶梯/缓存/按张秒次分项，不压成一个数

- 未经 Mateo「可以同步」，不把建议写成已生效官网价
