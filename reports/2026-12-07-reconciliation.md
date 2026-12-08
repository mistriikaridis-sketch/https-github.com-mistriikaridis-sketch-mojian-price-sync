# 模荐经纬价格对账报告（2026-12-07）

> **性质**：对账 + 建议清单，**待人审，尚未生效**。未改生产价、未登录后台、未发布、未产生费用。

## 1. 摘要

- 对账时间：2026-12-07 11:00–11:04 Asia/Shanghai
- 模荐接口快照：`snapshots/2026-12-07/mojian-pricing.json`
- pricing_version：`a42d372ccf0b5dd13ecf71203521f9d2`
- 上架模型数：113（阿里巴巴 56、智谱 28、MiniMax 14、DeepSeek 8、字节跳动 5、Wafer 1、vendor_name 缺失 1）
- 换算口径（固定）：¥1 = 20 积分；$1 = 140 积分（1:7）。积分核对优先用「官方人民币原价 × 20」。展示用 Official $ 仅作对照，不反推。
- 模荐积分字段关系（已核）：`quota_type=0` 时 `suidian_*_per_1m = official_*_price_usd × 140`，且 `official_input_price_usd = model_ratio × 2`；`quota_type=1` 时展示积分 ≈ `model_price × 140`（按次/张/秒等）。

### 分类统计

| 分类 | 条数 |
| --- | ---: |
| 一致 | 94 |
| 差异 | 7 |
| 待确认 | 1 |
| 模荐在架但官方已下线或改路由 | 11 |
| 官方已上新但模荐未上架（重点条，非全量官网页） | 见 §6（约 8 条重点） |

### 抓取来源与完整度

| 厂商 | URL | 本地快照 | 状态 |
| --- | --- | --- | --- |
| 阿里云百炼 | https://help.aliyun.com/zh/model-studio/model-pricing | `aliyun-model-pricing.html` + `aliyun-pricing.md` | 完整（华北2北京 Tab 可解析；阶梯表部分单元格有粘连，已用低档/明示档对照） |
| 智谱 | https://docs.bigmodel.cn/cn/guide/start/pricing | `zhipu-pricing.html` + `zhipu-pricing.md` | 完整 |
| MiniMax 国内 | https://platform.minimax.cn/docs/pricing/overview | `minimax-cn-pricing.html` + `minimax-pricing.md` | 完整；M2.x 未出现在现行/历史价表 |
| DeepSeek | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | `deepseek-pricing.html` + `deepseek-pricing.md` | 完整（含高峰/空闲） |
| 火山方舟 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh | `volcengine-ark-pricing.html` | **不完整**：主文档站为 JS 壳，curl 正文几乎无价表 |
| 火山方舟（同文档旧路径） | https://www.volcengine.com/docs/82379/1544106 | `volcengine-docs-82379-1544106-model-pricing.html` + `volcengine-1544106.txt` | **可用**：抽到大模型/Seedream/Seedance 价；最近更新时间页内显示 2026.12.05 23:28:14。建议浏览器再核一次主 URL |
| Seedream 教程 | https://docs.volcengine.com/docs/ark/seedream-5-0-pro?lang=zh | `volcengine-seedream.html` | 教程页，价格以 1544106 价目为准 |
| Wafer | https://app.wafer.ai/pricing 等 | （未作为一手来源） | 第三方渠道；Seedream 以火山为准 |

## 2. 重要差异（价差大或易伤用户）

### doubao-seedance-2-0-260128（字节跳动）

- 模荐现价：积分 in/out = **280 / None**；Official $ = None / None；quota_type=1；kind=text；model_price=2
- 官方原价：None / None 元/个(5秒) 或 元/秒；多档：[['480p', 2.31], ['720p', 4.97], ['1080p', 12.39], ['4K', 25.27]]
- 按 ¥×20 应为积分：None / None
- 说明：官方名 Doubao-Seedance-2.0；按5秒估算单价。模荐现价无法压成单一档。模荐 model_price=2→280积分≈14.0元，未精确落在官方5秒档（480p2.31/720p4.97/1080p12.39/4K25.27）。pricing_kind 现为 text，疑字段不准。
- 来源：https://www.volcengine.com/docs/82379/1544106 ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.5-i2v-preview（阿里巴巴）

- 模荐现价：积分 in/out = **20.02 / None**；Official $ = None / None；quota_type=1；kind=video_generate；model_price=0.143
- 官方原价：0.3 / None 元/秒；多档：—
- 按 ¥×20 应为积分：6.0 / None
- 差额（模荐−应为，积分）：**14.02**
- 说明：有声480P；模荐现价20.02积分≈1.001元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.2-i2v-plus（阿里巴巴）

- 模荐现价：积分 in/out = **14.0 / None**；Official $ = None / None；quota_type=1；kind=video_generate；model_price=0.1
- 官方原价：0.14 / None 元/秒；多档：—
- 按 ¥×20 应为积分：2.8 / None
- 差额（模荐−应为，积分）：**11.2**
- 说明：无声480P；模荐现价14.0积分≈0.7元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.6-i2v（阿里巴巴）

- 模荐现价：积分 in/out = **20.02 / None**；Official $ = None / None；quota_type=1；kind=video_generate；model_price=0.143
- 官方原价：0.6 / None 元/秒；多档：—
- 按 ¥×20 应为积分：12.0 / None
- 差额（模荐−应为，积分）：**8.02**
- 说明：有声720P；模荐现价20.02积分≈1.001元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.2-i2v-flash（阿里巴巴）

- 模荐现价：积分 in/out = **9.66 / None**；Official $ = None / None；quota_type=1；kind=video_generate；model_price=0.069
- 官方原价：0.1 / None 元/秒；多档：—
- 按 ¥×20 应为积分：2.0 / None
- 差额（模荐−应为，积分）：**7.66**
- 说明：无声480P；模荐现价9.66积分≈0.483元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### wan2.6-i2v-flash（阿里巴巴）

- 模荐现价：积分 in/out = **7.0 / None**；Official $ = None / None；quota_type=1；kind=video_generate；model_price=0.05
- 官方原价：0.3 / None 元/秒；多档：—
- 按 ¥×20 应为积分：6.0 / None
- 差额（模荐−应为，积分）：**1.0**
- 说明：有声720P；模荐现价7.0积分≈0.35元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档
- 来源：https://help.aliyun.com/zh/model-studio/model-pricing ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

### deepseek-v4-flash1（<MISSING>）

- 模荐现价：积分 in/out = **20 / 20**；Official $ = 0.14285714 / 0.14285714；quota_type=0；kind=text；model_price=0
- 官方原价：1.0 / 4.0 ；多档：—
- 按 ¥×20 应为积分：20.0 / 80.0
- 差额（模荐−应为，积分）：**0.0**
- 说明：vendor_name 缺失；输出积分20≠官方空闲输出80；疑似 completion_ratio 配错为1。模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/路由→deepseek-flash。
- 来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ ；抓取：2026-12-07 11:00–11:04 Asia/Shanghai

## 3. 差异明细（全量）

- **wan2.6-i2v** / 阿里巴巴：模荐 20.02/None → 应为 12.0/None；官方 CNY 0.6/None 元/秒；有声720P；模荐现价20.02积分≈1.001元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档；https://help.aliyun.com/zh/model-studio/model-pricing
- **wan2.6-i2v-flash** / 阿里巴巴：模荐 7.0/None → 应为 6.0/None；官方 CNY 0.3/None 元/秒；有声720P；模荐现价7.0积分≈0.35元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档；https://help.aliyun.com/zh/model-studio/model-pricing
- **doubao-seedance-2-0-260128** / 字节跳动：模荐 280/None → 应为 None/None；官方 CNY None/None 元/个(5秒) 或 元/秒；官方名 Doubao-Seedance-2.0；按5秒估算单价。模荐现价无法压成单一档。模荐 model_price=2→280积分≈14.0元，未精确落在官方5秒档（480p2.31/720p4.97/1080p12.39/4K25.27）。pricing_kind 现为 text，疑字段不准。；https://www.volcengine.com/docs/82379/1544106
- **wan2.2-i2v-plus** / 阿里巴巴：模荐 14.0/None → 应为 2.8/None；官方 CNY 0.14/None 元/秒；无声480P；模荐现价14.0积分≈0.7元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档；https://help.aliyun.com/zh/model-studio/model-pricing
- **deepseek-v4-flash1** / <MISSING>：模荐 20/20 → 应为 20.0/80.0；官方 CNY 1.0/4.0 ；vendor_name 缺失；输出积分20≠官方空闲输出80；疑似 completion_ratio 配错为1。模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/路由→deepseek-flash。；https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
- **wan2.2-i2v-flash** / 阿里巴巴：模荐 9.66/None → 应为 2.0/None；官方 CNY 0.1/None 元/秒；无声480P；模荐现价9.66积分≈0.483元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档；https://help.aliyun.com/zh/model-studio/model-pricing
- **wan2.5-i2v-preview** / 阿里巴巴：模荐 20.02/None → 应为 6.0/None；官方 CNY 0.3/None 元/秒；有声480P；模荐现价20.02积分≈1.001元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档；https://help.aliyun.com/zh/model-studio/model-pricing

## 4. 待确认

- **speech-2.8-turbo** / 阿里巴巴：模荐 40.000001/None；原因：百炼页写 MiniMax/speech-2.8-turbo；音色复刻另收9.9元/音色（首次合成时）；模荐40积分=2元，像按“每万字符”记一次固定价，但未体现“元/万字符”累进。按百万字符应 4000.0 积分。单位需人审。；https://help.aliyun.com/zh/model-studio/model-pricing

补充：火山主 URL（docs.volcengine.com/.../ark/model-pricing）curl 为 JS-only，字节跳动/Wafer 条目本次主要依据 `www.volcengine.com/docs/82379/1544106` 抽正文；人审前建议浏览器打开主 URL 复核。

## 5. 模荐在架但官方已下线或改路由

- **MiniMax-M2.7-highspeed** / MiniMax：模荐 84/336；国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview
- **GLM-4.5** / 智谱：模荐 80/280；现行 pricing.md 文本表未列出 GLM-4.5（可能已归档/下线，需浏览器在模型概览确认）；https://docs.bigmodel.cn/cn/guide/start/pricing
- **MiniMax-M2.5-highspeed** / MiniMax：模荐 84/336；国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview
- **MiniMax-M2.1** / MiniMax：模荐 42/168；国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview
- **MiniMax-M2.1-highspeed** / MiniMax：模荐 84/336；国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview
- **deepseek-v4-flash** / DeepSeek：模荐 20/80；模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/路由→deepseek-flash。官方声明旧模型名仍可调用但已下线，由 V4.1-Flash-1017 提供服务。；https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
- **DeepSeek-V4-Flash-Vision-Exp** / DeepSeek：模荐 20/80；模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/路由→deepseek-flash。官方声明旧模型名仍可调用但已下线，由 V4.1-Flash-1017 提供服务。；https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
- **MiniMax-M2.5** / MiniMax：模荐 42/168；国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview
- **MiniMax-M2.7** / MiniMax：模荐 42/168；国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview
- **deepseek-v4-flash-0731** / DeepSeek：模荐 20/80；模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/路由→deepseek-flash。官方声明旧模型名仍可调用但已下线，由 V4.1-Flash-1017 提供服务。；https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
- **MiniMax-M2** / MiniMax：模荐 42/168；国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview

## 6. 官方已上新但模荐未上架（重点，非全量）

仅列已对照厂商中、与在架产品线直接对应的主力新模型：

- **GLM-5.4**（智谱）：8 / 28 元/百万Tokens → 160 / 560 积分；来源 https://docs.bigmodel.cn/cn/guide/start/pricing；抓取 2026-12-07 11:00–11:04 Asia/Shanghai
- **MiniMax-M4**（MiniMax）：5 / 20 元/百万Tokens → 100 / 400 积分；来源 https://platform.minimax.cn/docs/pricing/overview；抓取 2026-12-07 11:00–11:04 Asia/Shanghai
- **MiniMax-H3-Image（及 Highspeed）**（MiniMax）：按 token 计价的新图片模型；模荐仍以 image-01 历史按张价在架；来源 https://platform.minimax.cn/docs/pricing/overview；抓取 2026-12-07 11:00–11:04 Asia/Shanghai
- **Doubao-Seed-Evolving**（字节跳动）：6 / 30 元/M token → 120 / 600 积分；来源 https://www.volcengine.com/docs/82379/1544106；抓取 2026-12-07 11:00–11:04 Asia/Shanghai
- **Doubao-Seed-2.1-lite / turbo**（字节跳动）：lite 0.8/2.7；turbo 3/15（元/M token）；来源 https://www.volcengine.com/docs/82379/1544106；抓取 2026-12-07 11:00–11:04 Asia/Shanghai
- **Doubao-Seedance-2.5 / 2.5-flash**（字节跳动）：视频新一代，分 480p–4K；来源 https://www.volcengine.com/docs/82379/1544106；抓取 2026-12-07 11:00–11:04 Asia/Shanghai
- **Doubao-Seedream-5.5**（字节跳动）：图片新一代，按像素档；模荐 Wafer 线仍为 5.0-pro；来源 https://www.volcengine.com/docs/82379/1544106；抓取 2026-12-07 11:00–11:04 Asia/Shanghai
- **计费名收敛为 deepseek-flash / deepseek-v4-pro**（DeepSeek）：旧 flash 名路由到 V4.1-Flash-1017；非“上新”而是命名收敛；来源 https://api-docs.deepseek.com/zh-cn/quick_start/pricing/；抓取 2026-12-07 11:00–11:04 Asia/Shanghai

## 7. 一致项摘要

共 **94** 条与官方人民币原价×20（或已注明档位）一致，含：智谱主力文本/视觉/多模态、DeepSeek 空闲价对齐、火山 Seed-2.1-pro 系、阿里多数文本/图片/部分视频、MiniMax M3.1-Flash/M3五折价/image-01/H3/speech-2.8-hd 等。

按厂商计数（一致）：
- 阿里巴巴: 50
- 智谱: 27
- MiniMax: 7
- DeepSeek: 5
- 字节跳动: 4
- Wafer: 1

完整一致清单见附录。

## 8. 换算与核对说明

1. 一手来源只用厂商人民币原价；折扣/活动价只标注，不覆盖目录原价（例：qwen3.7-plus 页注限时8折，模荐保持原价 2/8 元 → 40/160 积分，判一致）。
2. DeepSeek / 部分火山 DeepSeek 托管价有高峰/空闲：本次以**空闲价**与模荐数字对齐；高峰约为 2×，需产品决定是否分项展示。
3. 缓存命中、Batch、阶梯、分辨率/时长档在各条 note 中保留，不压成单数。
4. 不使用实时汇率。

## 9. 需要浏览器补抓

1. https://docs.volcengine.com/docs/ark/model-pricing?lang=zh — curl/WebFetch 为 JS 壳，正文价表不全（HTTP 200 但无有效价表）。本次用 https://www.volcengine.com/docs/82379/1544106 补齐，仍建议浏览器打开主 URL 核对是否同文。
2. 阿里云百炼价目中部分模型有多档阶梯（qwen-plus / coder / vl-plus 等）：markdown 表格 JSX 导致「Token 区间」与「单价」单元格偶发粘连；低档已对上的保持一致，但**完整阶梯表**建议浏览器再截一张。
3. MiniMax 历史 M2.x：现行页无价，若后台仍有隐藏价目需登录控制台（本次按规范不登录）——维持「疑下线/改路由」。

## 附录 A：一致模型列表

- DeepSeek / DeepSeek-V4.1-Flash：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 积分 20.0/80.0
- DeepSeek / deepseek-flash：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 积分 20.0/80.0
- DeepSeek / deepseek-v4-pro：模荐 90/270 ↔ 官方 CNY 4.5/13.5 → 积分 90.0/270.0
- DeepSeek / deepseek-v4-pro-0813：模荐 90/270 ↔ 官方 CNY 4.5/13.5 → 积分 90.0/270.0
- DeepSeek / deepseek-v4.1-flash-1017：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 积分 20.0/80.0
- MiniMax / MiniMax-H3：模荐 15.999999/None ↔ 官方 CNY 0.8/None → 积分 16.0/None
- MiniMax / MiniMax-Hailuo-2.3：模荐 70.0/None ↔ 官方 CNY None/None → 积分 70.0/None
- MiniMax / MiniMax-M3：模荐 42/168 ↔ 官方 CNY 2.1/8.4 → 积分 42.0/168.0
- MiniMax / MiniMax-M3.1-Flash：模荐 20/80 ↔ 官方 CNY 1.0/4.0 → 积分 20.0/80.0
- MiniMax / image-01：模荐 0.5/None ↔ 官方 CNY 0.025/None → 积分 0.5/None
- MiniMax / image-01-live：模荐 0.5/None ↔ 官方 CNY 0.025/None → 积分 0.5/None
- MiniMax / speech-2.8-hd：模荐 7000/0 ↔ 官方 CNY 3.5/None → 积分 7000.0/None
- Wafer / doubao-seedream-5-0-pro-260628：模荐 11.9/None ↔ 官方 CNY None/None → 积分 12/None
- 字节跳动 / doubao-seed-2-1-pro-260628：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 积分 120.0/600.0
- 字节跳动 / doubao-seed-2-1-pro-260915：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 积分 120.0/600.0
- 字节跳动 / doubao-seed-2.1-pro：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 积分 120.0/600.0
- 字节跳动 / doubao-seed-2.1-pro-0915：模荐 120/600 ↔ 官方 CNY 6.0/30.0 → 积分 120.0/600.0
- 智谱 / CodeGeeX-4：模荐 2/0 ↔ 官方 CNY 0.1/None → 积分 2.0/0
- 智谱 / CogVideoX-2：模荐 9.94/None ↔ 官方 CNY 0.5/None → 积分 10.0/None
- 智谱 / CogVideoX-3：模荐 20.0/None ↔ 官方 CNY 1.0/None → 积分 20.0/None
- 智谱 / CogView-4：模荐 1.2/None ↔ 官方 CNY 0.06/None → 积分 1.2/None
- 智谱 / Embedding-3：模荐 10/0 ↔ 官方 CNY 0.5/None → 积分 10.0/0
- 智谱 / GLM-4-Plus：模荐 100/100 ↔ 官方 CNY 5/5 → 积分 100/100
- 智谱 / GLM-4.5-Air：模荐 16/120 ↔ 官方 CNY 0.8/6 → 积分 16.0/120
- 智谱 / GLM-4.5V：模荐 40/120 ↔ 官方 CNY 2/6 → 积分 40/120
- 智谱 / GLM-4.6V：模荐 20/60 ↔ 官方 CNY 1/3 → 积分 20/60
- 智谱 / GLM-4.6V-FlashX：模荐 3/30 ↔ 官方 CNY 0.15/1.5 → 积分 3.0/30.0
- 智谱 / GLM-4.7：模荐 40/160 ↔ 官方 CNY 2/8 → 积分 40/160
- 智谱 / GLM-4.7-FlashX：模荐 10/60 ↔ 官方 CNY 0.5/3 → 积分 10.0/60
- 智谱 / GLM-5：模荐 80/360 ↔ 官方 CNY 4/18 → 积分 80/360
- 智谱 / GLM-5-Turbo：模荐 100/440 ↔ 官方 CNY 5/22 → 积分 100/440
- 智谱 / GLM-5.1：模荐 120/480 ↔ 官方 CNY 6/24 → 积分 120/480
- 智谱 / GLM-5.2：模荐 160/560 ↔ 官方 CNY 8/28 → 积分 160/560
- 智谱 / GLM-5.3：模荐 160/560 ↔ 官方 CNY 8/28 → 积分 160/560
- 智谱 / GLM-5.3-Flash：模荐 16/56 ↔ 官方 CNY 0.8/2.8 → 积分 16.0/56.0
- 智谱 / GLM-5.3-FlashX：模荐 40/140 ↔ 官方 CNY 2/7 → 积分 40/140
- 智谱 / GLM-5V-Turbo：模荐 100/440 ↔ 官方 CNY 5/22 → 积分 100/440
- 智谱 / GLM-Image：模荐 1.999999/None ↔ 官方 CNY 0.1/None → 积分 2.0/None
- 智谱 / Vidu2-Image：模荐 25.06/None ↔ 官方 CNY 1.25/None → 积分 25.0/None
- 智谱 / Vidu2-Reference：模荐 49.98/None ↔ 官方 CNY 2.5/None → 积分 50.0/None
- 智谱 / Vidu2-Start-End：模荐 25.06/None ↔ 官方 CNY 1.25/None → 积分 25.0/None
- 智谱 / ViduQ1-Image：模荐 49.98/None ↔ 官方 CNY 2.5/None → 积分 50.0/None
- 智谱 / ViduQ1-Start-End：模荐 49.98/None ↔ 官方 CNY 2.5/None → 积分 50.0/None
- 智谱 / ViduQ1-Text：模荐 49.98/None ↔ 官方 CNY 2.5/None → 积分 50.0/None
- 阿里巴巴 / happyhorse-1.0-video-edit：模荐 18.0/None ↔ 官方 CNY 0.9/None → 积分 18.0/None
- 阿里巴巴 / happyhorse-1.1-i2v：模荐 8.999999/None ↔ 官方 CNY 0.45/None → 积分 9.0/None
- 阿里巴巴 / happyhorse-1.1-r2v：模荐 8.999999/None ↔ 官方 CNY 0.45/None → 积分 9.0/None
- 阿里巴巴 / happyhorse-1.1-t2v：模荐 8.999999/None ↔ 官方 CNY 0.45/None → 积分 9.0/None
- 阿里巴巴 / qwen-doc-turbo：模荐 12/20 ↔ 官方 CNY 0.6/1 → 积分 12.0/20
- 阿里巴巴 / qwen-flash：模荐 3/30 ↔ 官方 CNY 0.15/1.5 → 积分 3.0/30.0
- 阿里巴巴 / qwen-image-2.0：模荐 4.004/None ↔ 官方 CNY 0.2/None → 积分 4.0/None
- 阿里巴巴 / qwen-image-2.0-pro：模荐 9.996/None ↔ 官方 CNY 0.5/None → 积分 10.0/None
- 阿里巴巴 / qwen-image-2.1-pro：模荐 5.000001/None ↔ 官方 CNY 0.25/None → 积分 5.0/None
- 阿里巴巴 / qwen-image-2.1-turbo：模荐 1.999999/None ↔ 官方 CNY 0.1/None → 积分 2.0/None
- 阿里巴巴 / qwen-image-3.0：模荐 3.600001/None ↔ 官方 CNY 0.18/None → 积分 3.6/None
- 阿里巴巴 / qwen-image-3.0-pro：模荐 5.000001/None ↔ 官方 CNY 0.25/None → 积分 5.0/None
- 阿里巴巴 / qwen-long：模荐 10/40 ↔ 官方 CNY 0.5/2 → 积分 10.0/40
- 阿里巴巴 / qwen-max：模荐 48/192 ↔ 官方 CNY 2.4/9.6 → 积分 48.0/192.0
- 阿里巴巴 / qwen-mt-flash：模荐 14/39 ↔ 官方 CNY 0.7/1.95 → 积分 14.0/39.0
- 阿里巴巴 / qwen-mt-lite：模荐 12/32 ↔ 官方 CNY 0.6/1.6 → 积分 12.0/32.0
- 阿里巴巴 / qwen-mt-plus：模荐 36/108 ↔ 官方 CNY 1.8/5.4 → 积分 36.0/108.0
- 阿里巴巴 / qwen-plus：模荐 16/40 ↔ 官方 CNY 0.8/2 → 积分 16.0/40
- 阿里巴巴 / qwen-vl-ocr：模荐 6/10 ↔ 官方 CNY 0.3/0.5 → 积分 6.0/10.0
- 阿里巴巴 / qwen3-coder-flash：模荐 20/80 ↔ 官方 CNY 1/4 → 积分 20/80
- 阿里巴巴 / qwen3-vl-plus：模荐 20/200 ↔ 官方 CNY 1/10 → 积分 20/200
- 阿里巴巴 / qwen3.5-122b-a10b：模荐 16/128 ↔ 官方 CNY 0.8/6.4 → 积分 16.0/128.0
- 阿里巴巴 / qwen3.5-27b：模荐 12/96 ↔ 官方 CNY 0.6/4.8 → 积分 12.0/96.0
- 阿里巴巴 / qwen3.5-35b-a3b：模荐 8/64 ↔ 官方 CNY 0.4/3.2 → 积分 8.0/64.0
- 阿里巴巴 / qwen3.5-397b-a17b：模荐 24/144 ↔ 官方 CNY 1.2/7.2 → 积分 24.0/144.0
- 阿里巴巴 / qwen3.5-flash：模荐 4/40 ↔ 官方 CNY 0.2/2 → 积分 4.0/40
- 阿里巴巴 / qwen3.5-ocr：模荐 10/40 ↔ 官方 CNY 0.5/2 → 积分 10.0/40
- 阿里巴巴 / qwen3.5-plus：模荐 16/96 ↔ 官方 CNY 0.8/4.8 → 积分 16.0/96.0
- 阿里巴巴 / qwen3.6-27b：模荐 60/360 ↔ 官方 CNY 3/18 → 积分 60/360
- 阿里巴巴 / qwen3.6-35b-a3b：模荐 36/216 ↔ 官方 CNY 1.8/10.8 → 积分 36.0/216.0
- 阿里巴巴 / qwen3.6-flash：模荐 24/144 ↔ 官方 CNY 1.2/7.2 → 积分 24.0/144.0
- 阿里巴巴 / qwen3.6-plus：模荐 40/240 ↔ 官方 CNY 2/12 → 积分 40/240
- 阿里巴巴 / qwen3.7-flash：模荐 4/16 ↔ 官方 CNY 0.2/0.8 → 积分 4.0/16.0
- 阿里巴巴 / qwen3.7-flash-2026-07-15：模荐 4/16 ↔ 官方 CNY 0.2/0.8 → 积分 4.0/16.0
- 阿里巴巴 / qwen3.7-max：模荐 240/720 ↔ 官方 CNY 12/36 → 积分 240/720
- 阿里巴巴 / qwen3.7-plus：模荐 40/160 ↔ 官方 CNY 2/8 → 积分 40/160
- 阿里巴巴 / qwen3.7-text-embedding：模荐 10/0 ↔ 官方 CNY 0.5/None → 积分 10.0/0
- 阿里巴巴 / qwen3.7-text-embedding-flash：模荐 2.5/0 ↔ 官方 CNY 0.125/None → 积分 2.5/0
- 阿里巴巴 / qwen3.7-text-rerank：模荐 10/0 ↔ 官方 CNY 0.5/None → 积分 10.0/0
- 阿里巴巴 / qwen3.8-2.4t-a95b：模荐 240/720 ↔ 官方 CNY 12/36 → 积分 240/720
- 阿里巴巴 / qwen3.8-27b：模荐 60/240 ↔ 官方 CNY 3/12 → 积分 60/240
- 阿里巴巴 / qwen3.8-flash：模荐 16/54 ↔ 官方 CNY 0.8/2.7 → 积分 16.0/54.0
- 阿里巴巴 / qwen3.8-max：模荐 240/720 ↔ 官方 CNY 12/36 → 积分 240/720
- 阿里巴巴 / qwen3.8-omni-flash：模荐 16/54 ↔ 官方 CNY 0.8/2.7 → 积分 16.0/54.0
- 阿里巴巴 / tongyi-xiaomi-analysis-flash：模荐 4/8 ↔ 官方 CNY 0.2/0.4 → 积分 4.0/8.0
- 阿里巴巴 / tongyi-xiaomi-analysis-pro：模荐 20/54 ↔ 官方 CNY 1.0/2.7 → 积分 20.0/54.0
- 阿里巴巴 / wan3.0-video：模荐 6.0/None ↔ 官方 CNY 0.3/None → 积分 6.0/None
- 阿里巴巴 / wan3.0-video-prime：模荐 8.999999/None ↔ 官方 CNY 0.45/None → 积分 9.0/None
- 阿里巴巴 / wanx2.1-i2v-plus：模荐 14.0/None ↔ 官方 CNY 0.7/None → 积分 14.0/None
- 阿里巴巴 / wanx2.1-i2v-turbo：模荐 4.76/None ↔ 官方 CNY 0.24/None → 积分 4.8/None

## 附录 B：vendor_name 缺失

- 模型：`deepseek-v4-flash1`（vendor_id 空）；同时输出积分异常（20/20，completion_ratio=1）。归入差异 + 数据质量问题。
