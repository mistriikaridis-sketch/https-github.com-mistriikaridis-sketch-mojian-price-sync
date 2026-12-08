# 模荐阶梯/分档定价排查清单（供 Mateo 逐个优化 · 2026-12-08）

> **性质**：对账 + 优化清单，**待人审，尚未生效**。未登录后台、未改生产价、未发布、未产生费用。
>
> 模荐数据：`snapshots/2026-12-08/mojian-pricing.json`（08:31 抓取，112 个在架，pricing_version `a42d372ccf0b5dd13ecf71203521f9d2`）；11:57 再拉一次公开接口，价格字段与 08:31 一致。
> 官方价：各厂商官方价目页今日 08:31–08:32（上海时间）快照，逐项对照 12-07 精核摘录。换算：积分 = 官方人民币原价 × 20（¥1 = 20 积分，$1 = 140 积分，固定 1:7）。

## 1. 摘要

- **需逐个优化：42 条**（= 今日对账「单位或档位未对齐」44 条 − 2 条官方只有一档价、只是计费单位不一致的 wanx2.1，见第 4 节备查）。

| 厂商 | 条数 | 其中：输入长度阶梯 | 图片分辨率/像素分档 | 按秒/按视频多档 |
| --- | ---: | ---: | ---: | ---: |
| 阿里巴巴 | 28 | 15 | 2 | 11 |
| 智谱 | 9 | 9 | 0 | 0 |
| MiniMax | 3 | 1 | 0 | 2 |
| 字节跳动 | 1 | 0 | 0 | 1 |
| Wafer | 1 | 0 | 1 | 0 |
| **合计** | **42** | **25** | **3** | **14** |

**「长度阶梯只取基础档」：25 条**（阿里 15、智谱 9、MiniMax 1）：

- 阿里巴巴（15）：`qwen-plus`、`qwen3.5-plus`、`qwen-flash`、`qwen3-coder-flash`、`qwen3-vl-plus`、`qwen3.5-397b-a17b`、`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-flash`、`qwen3.6-flash`、`qwen3.6-plus`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.7-plus`
- 智谱（9）：`GLM-5.1`、`GLM-5-Turbo`、`GLM-5`、`GLM-5V-Turbo`、`GLM-4.7`、`GLM-4.5-Air`、`GLM-4.6V`、`GLM-4.6V-FlashX`、`GLM-4.5V`
- MiniMax（1）：`MiniMax-M3`

其中三个特例：

- `qwen3.7-flash-2026-07-15`：模荐接口已有 `billing_mode=tiered_expr`，阶梯 3 档齐全且与官方一致；只是列表积分列显示基础档 4/16。**可作其他长度阶梯模型的配置样板。**
- `MiniMax-M3`：模荐 42/168 对齐的是官方「≤512k·永久五折后」，不是目录原价 4.20/16.80；折扣与长度多档并存，需先定口径。
- `GLM-4.5-Air`：模荐 16/120 对齐的是第 2 档「输入 [0,32K)·输出 ≥0.2K」，不是最低输出档（输出 2 元 → 40 积分）。

**Seedance**：`doubao-seedance-2-0-260128` 今日模荐由分档表达式改为单点 920/920 积分/百万 tokens，只对上官方 480p/720p「输入不含视频」一档；官方仍是 6 档，已列入 C 类。

**DeepSeek 峰谷价**：8 个在架 DeepSeek 都按空闲时段对齐，高峰价未展开；官方无长度阶梯，放第 4 节备查，不计入上面 42 条。

## 2. 怎么读这张表

- 「官网各档完整价格」：官方人民币原价，按官网档位条件逐档写；「应算积分」= 各档人民币 × 20。
- 「模荐对齐了哪一档」：模荐现积分等于官方哪一档；「缺了哪些档」：官网有、模荐没体现的档。
- 「官方来源 URL」是完整可点击链接；「抓取依据」是今日快照路径。
- 阿里云百炼阶梯规则原文：单价取决于**单次请求的输入 Token 总量**，该请求的**所有 Token 均按对应阶梯的单价结算**（K=1,000，M=1,000,000）。
- 折扣/活动价（qwen3.7-plus 限时8折、MiniMax-M3 永久五折）只标注，不覆盖目录原价。缓存命中、Batch 半价不覆盖目录原价。

## 3. 主表（按厂商分组；每家先列「输入长度阶梯」）

### 3.1 阿里巴巴（28 条）· 官网：[阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)

**A 输入长度阶梯（含输出长度档）**（15）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `qwen-plus` | 入 16 / 出 40 | **0<Token≤128K**：入 0.8 / 出·非思考 2<br>**128K<Token≤256K**：入 2.4 / 出·非思考 20<br>**256K<Token≤1M**：入 4.8 / 出·非思考 48<br>思考模式（思维链+回答）输出：0–128K 8 / 128K–256K 24 / 256K–1M 64 | 元/百万Token | 0<Token≤128K：入 16 / 出·非思考 40<br>128K<Token≤256K：入 48 / 出·非思考 400<br>256K<Token≤1M：入 96 / 出·非思考 960<br>思考输出：160 / 480 / 1280 | 第 1 档 0–128K·非思考输出（0.8/2 → 16/40） | 128K–256K、256K–1M 两档；以及各档「思考模式（思维链+回答）」输出列 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 思考模式输出：0–128K 8 元（160 积分）；128K–256K 24 元（480）；256K–1M 64 元（1280）。行内标注 Batch调用半价（不覆盖目录原价）。模荐接口无 billing_expr。 |
| 2 | `qwen3.5-plus` | 入 16 / 出 96 | **0<Token≤128K**：入 0.8 / 出 4.8<br>**128K<Token≤256K**：入 2 / 出 12<br>**256K<Token≤1M**：入 4 / 出 24 | 元/百万Token | 0<Token≤128K：入 16 / 出 96<br>128K<Token≤256K：入 40 / 出 240<br>256K<Token≤1M：入 80 / 出 480 | 第 1 档 0–128K（0.8/4.8 → 16/96） | 128K–256K、256K–1M 两档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 思考=非思考同价。模荐接口无 billing_expr。 |
| 3 | `qwen-flash` | 入 3 / 出 30 | **0<Token≤128K**：入 0.15 / 出 1.5<br>**128K<Token≤256K**：入 0.6 / 出 6<br>**256K<Token≤1M**：入 1.2 / 出 12 | 元/百万Token | 0<Token≤128K：入 3 / 出 30<br>128K<Token≤256K：入 12 / 出 120<br>256K<Token≤1M：入 24 / 出 240 | 第 1 档 0–128K（0.15/1.5 → 3/30） | 128K–256K、256K–1M 两档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输出列为「思维链+回答」，非思考和思考同价。行内标注 Batch调用半价、上下文缓存享有折扣。 |
| 4 | `qwen3-coder-flash` | 入 20 / 出 80 | **0<Token≤32K**：入 1 / 出 4<br>**32K<Token≤128K**：入 1.5 / 出 6<br>**128K<Token≤256K**：入 2.5 / 出 10<br>**256K<Token≤1M**：入 5 / 出 25 | 元/百万Token | 0<Token≤32K：入 20 / 出 80<br>32K<Token≤128K：入 30 / 出 120<br>128K<Token≤256K：入 50 / 出 200<br>256K<Token≤1M：入 100 / 出 500 | 第 1 档 0–32K（1/4 → 20/80） | 32K–128K、128K–256K、256K–1M 三档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 官方共 4 档。 |
| 5 | `qwen3-vl-plus` | 入 20 / 出 200 | **0<Token≤32K**：入 1 / 出 10<br>**32K<Token≤128K**：入 1.5 / 出 15<br>**128K<Token≤256K**：入 3 / 出 30 | 元/百万Token | 0<Token≤32K：入 20 / 出 200<br>32K<Token≤128K：入 30 / 出 300<br>128K<Token≤256K：入 60 / 出 600 | 第 1 档 0–32K（1/10 → 20/200） | 32K–128K、128K–256K 两档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输出列「思维链+回答」。行内标注 Batch调用半价、上下文缓存享有折扣；模荐 cache_ratio=0.2 → 缓存读取 4 积分（官方价表未列具体缓存单价）。 |
| 6 | `qwen3.5-397b-a17b` | 入 24 / 出 144 | **0<Token≤128K**：入 1.2 / 出 7.2<br>**128K<Token≤256K**：入 3 / 出 18 | 元/百万Token | 0<Token≤128K：入 24 / 出 144<br>128K<Token≤256K：入 60 / 出 360 | 第 1 档 0–128K（1.2/7.2 → 24/144） | 128K–256K 一档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 思考=非思考同价。 |
| 7 | `qwen3.5-122b-a10b` | 入 16 / 出 128 | **0<Token≤128K**：入 0.8 / 出 6.4<br>**128K<Token≤256K**：入 2 / 出 16 | 元/百万Token | 0<Token≤128K：入 16 / 出 128<br>128K<Token≤256K：入 40 / 出 320 | 第 1 档 0–128K（0.8/6.4 → 16/128） | 128K–256K 一档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 思考=非思考同价。 |
| 8 | `qwen3.5-27b` | 入 12 / 出 96 | **0<Token≤128K**：入 0.6 / 出 4.8<br>**128K<Token≤256K**：入 1.8 / 出 14.4 | 元/百万Token | 0<Token≤128K：入 12 / 出 96<br>128K<Token≤256K：入 36 / 出 288 | 第 1 档 0–128K（0.6/4.8 → 12/96） | 128K–256K 一档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 思考=非思考同价。 |
| 9 | `qwen3.5-35b-a3b` | 入 8 / 出 64 | **0<Token≤128K**：入 0.4 / 出 3.2<br>**128K<Token≤256K**：入 1.6 / 出 12.8 | 元/百万Token | 0<Token≤128K：入 8 / 出 64<br>128K<Token≤256K：入 32 / 出 256 | 第 1 档 0–128K（0.4/3.2 → 8/64） | 128K–256K 一档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 思考=非思考同价。 |
| 10 | `qwen3.5-flash` | 入 4 / 出 40 | **0<Token≤128K**：入 0.2 / 出 2<br>**128K<Token≤256K**：入 0.8 / 出 8<br>**256K<Token≤1M**：入 1.2 / 出 12 | 元/百万Token | 0<Token≤128K：入 4 / 出 40<br>128K<Token≤256K：入 16 / 出 160<br>256K<Token≤1M：入 24 / 出 240 | 第 1 档 0–128K（0.2/2 → 4/40） | 128K–256K、256K–1M 两档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输出列「思维链+回答」。行内标注 Batch调用半价、上下文缓存享有折扣。 |
| 11 | `qwen3.6-flash` | 入 24 / 出 144 | **0<Token≤256K**：入 1.2 / 出 7.2<br>**256K<Token≤1M**：入 4.8 / 出 28.8 | 元/百万Token | 0<Token≤256K：入 24 / 出 144<br>256K<Token≤1M：入 96 / 出 576 | 第 1 档 0–256K（1.2/7.2 → 24/144） | 256K–1M 一档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 行内标注 Batch调用半价、上下文缓存享有折扣。 |
| 12 | `qwen3.6-plus` | 入 40 / 出 240 | **0<Token≤256K**：入 2 / 出 12<br>**256K<Token≤1M**：入 8 / 出 48 | 元/百万Token | 0<Token≤256K：入 40 / 出 240<br>256K<Token≤1M：入 160 / 出 960 | 第 1 档 0–256K（2/12 → 40/240） | 256K–1M 一档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 思考=非思考同价。 |
| 13 | `qwen3.7-flash` | 入 4 / 出 16 | **0<Token≤32K**：入 0.2 / 出 0.8<br>**32K<Token≤256K**：入 0.6 / 出 2.4<br>**256K<Token≤1M**：入 1.2 / 出 4.8 | 元/百万Token | 0<Token≤32K：入 4 / 出 16<br>32K<Token≤256K：入 12 / 出 48<br>256K<Token≤1M：入 24 / 出 96 | 第 1 档 0–32K（0.2/0.8 → 4/16） | 32K–256K、256K–1M 两档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 行内写「当前能力等同于 qwen3.7-flash-2026-07-15」。**模荐接口无 billing_expr**（同价的日期版已配阶梯，见下条），可直接参照日期版的阶梯表达式补齐。 |
| 14 | `qwen3.7-flash-2026-07-15` | 入 4 / 出 16 | **0<Token≤32K**：入 0.2 / 出 0.8<br>**32K<Token≤256K**：入 0.6 / 出 2.4<br>**256K<Token≤1M**：入 1.2 / 出 4.8 | 元/百万Token | 0<Token≤32K：入 4 / 出 16<br>32K<Token≤256K：入 12 / 出 48<br>256K<Token≤1M：入 24 / 出 96 | 列表积分列为第 1 档 0–32K（4/16）；**接口 billing_expr 已配 3 档** | 接口阶梯已齐；列表/价目表只露基础档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | **特例**：模荐 `billing_mode=tiered_expr`：base len≤32K 入 0.0286 / 出 0.114299（×140 → 4.004 / 16.002 积分）；tier_2 32K<len≤256K 0.0857 / 0.3429（→ 11.998 / 48.006）；tier_3 0.1714 / 0.685697（→ 23.996 / 95.998）；缓存读取系数 0.0057 / 0.0171 / 0.0343（→ 0.798 / 2.394 / 4.802）。与官方 0.2/0.8、0.6/2.4、1.2/4.8 一致。12-07 广场详情截图 tier_3 行未显示 Length 条件，可顺手核对。 |
| 15 | `qwen3.7-plus` | 入 40 / 出 160 | **0<Token≤256K**：入 2 / 出 8<br>**256K<Token≤1M**：入 6 / 出 24 | 元/百万Token | 0<Token≤256K：入 40 / 出 160<br>256K<Token≤1M：入 120 / 出 480 | 第 1 档 0–256K 目录原价（2/8 → 40/160） | 256K–1M 一档 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 官方该行写作「原价2元（限时8折）」等——**限时8折为活动价，不覆盖目录原价**，本表用原价。思考=非思考同价。 |

**B 图片分辨率/像素分档（含输入图分项）**（2）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16 | `qwen-image-3.0` | 按次 3.6 | **输出 1k**：0.18；**输出 2k**：0.18；**输入图**：0.02（1k/2k 合并单元格） | 元/张 | 输出 3.6 / 3.6；输入 0.4 | 输出 1k/2k 0.18 元/张（→ 3.6） | 输入图 0.02 元/张（模荐未单列） | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输出 1k 与 2k 同价 0.18，输出价格本身无分档；不齐的是输入图单价（分项未列）。 |
| 17 | `qwen-image-3.0-pro` | 按次 5 | **输出 1k**：0.25；**输出 2k**：0.5；**输入图**：0.02 | 元/张 | 输出 1k 5 / 2k 10；输入 0.4 | 输出 1k 0.25 元/张（→ 5） | 输出 2k 一档；输入图 0.02 元/张 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输出按 1k/2k 分档，2k 为 1k 的 2 倍。 |

**C 按秒/按视频计费且多档**（11）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 18 | `happyhorse-1.1-t2v` | 按次 9 | **480P** 0.45；**720P** 0.9；**1080P** 1.2 | 元/秒（输出） | 480P 9；720P 18；1080P 24 | 按次 9 ≈ 480P 0.45×20 = 9 | 720P、1080P 两档；且模荐按「次」计，官方按「秒」计 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输入不计费，输出按成功生成视频秒数。页内未见有声/无声分档。 |
| 19 | `happyhorse-1.1-i2v` | 按次 9 | **480P** 0.45；**720P** 0.9；**1080P** 1.2 | 元/秒（输出） | 480P 9；720P 18；1080P 24 | 按次 9 ≈ 480P 0.45×20 = 9 | 720P、1080P 两档；且模荐按「次」计，官方按「秒」计 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输入不计费，输出按成功生成视频秒数。页内未见有声/无声分档。 |
| 20 | `happyhorse-1.1-r2v` | 按次 9 | **480P** 0.45；**720P** 0.9；**1080P** 1.2 | 元/秒（输出） | 480P 9；720P 18；1080P 24 | 按次 9 ≈ 480P 0.45×20 = 9 | 720P、1080P 两档；且模荐按「次」计，官方按「秒」计 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 输入不计费，输出按成功生成视频秒数。页内未见有声/无声分档。 |
| 21 | `happyhorse-1.0-video-edit` | 按次 18 | **720P** 0.9；**1080P** 1.6（列头「输入和输出单价」） | 元/秒（输入和输出均按秒） | 720P 18；1080P 32 | 按次 18 ≈ 720P 0.9×20 = 18 | 1080P 一档；输入视频秒数计费未体现；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 官方计费规则：输入视频和输出视频均按视频秒数计费。页内未见 480P 档。 |
| 22 | `wan3.0-video` | 按次 6 | **480P** 0.3；**720P** 0.6；**1080P** 1.2 | 元/秒（输入+输出均按时长） | 480P 6；720P 12；1080P 24 | 按次 6 ≈ 480P 0.3×20 = 6 | 720P、1080P 两档；输入视频时长计费未体现；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 今日该行单元格已补写「元/秒」（昨日只写数字）。 |
| 23 | `wan3.0-video-prime` | 按次 9 | **480P** 0.45；**720P** 0.9；**1080P** 1.8 | 元/秒（输入+输出均按时长） | 480P 9；720P 18；1080P 36 | 按次 9 ≈ 480P 0.45×20 = 9 | 720P、1080P 两档；输入视频时长计费未体现；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 官方注明资源紧张时个别任务可能降级为 wan3.0-video 并按其单价计费。 |
| 24 | `wan2.6-i2v` | 按次 20 | **有声 720P** 0.6；**有声 1080P** 1 | 元/秒（输出） | 有声 720P 12；有声 1080P 20 | 按次 20 ≈ 有声 1080P 1×20 = 20 | 有声 720P 一档；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 页内只列有声视频，无无声档。 |
| 25 | `wan2.6-i2v-flash` | 按次 7 | **有声 720P** 0.3；**有声 1080P** 0.5；**无声 720P** 0.15；**无声 1080P** 0.25 | 元/秒（输出） | 有声 720P 6；有声 1080P 10；无声 720P 3；无声 1080P 5 | 按次 7（≈0.35 元）**对不上任何一档** | 有声 720P/1080P、无声 720P/1080P 全部 4 档；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 模荐 7 积分介于无声 1080P（5）与有声 720P（6）之间，需 Mateo 确认当初取价依据。 |
| 26 | `wan2.5-i2v-preview` | 按次 20 | **有声 480P** 0.3；**有声 720P** 0.6；**有声 1080P** 1 | 元/秒（输出） | 有声 480P 6；有声 720P 12；有声 1080P 20 | 按次 20 ≈ 有声 1080P 1×20 = 20 | 有声 480P、720P 两档；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 页内只列有声视频。 |
| 27 | `wan2.2-i2v-flash` | 按次 9.7 | **无声 480P** 0.10；**无声 720P** 0.20；**无声 1080P** 0.48 | 元/秒（输出） | 无声 480P 2；无声 720P 4；无声 1080P 9.6 | 按次 9.7 ≈ 无声 1080P 0.48×20 = 9.6（差 0.1） | 无声 480P、720P 两档；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 页内只列无声视频。 |
| 28 | `wan2.2-i2v-plus` | 按次 14 | **无声 480P** 0.14；**无声 1080P** 0.70 | 元/秒（输出） | 无声 480P 2.8；无声 1080P 14 | 按次 14 = 无声 1080P 0.70×20 | 无声 480P 一档；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing)（华北2 北京） | `snapshots/2026-12-08/aliyun-model-pricing.txt`（08:31 抓取；逐项对照 `snapshots/2026-12-07/browser/aliyun-official-prices.md`） | 页内只列无声视频，未见 720P 档。 |

### 3.2 智谱（9 条）· 官网：[智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing)

**A 输入长度阶梯（含输出长度档）**（9）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 29 | `GLM-5.1` | 入 120 / 出 480 | **输入 [0, 32K)**：入 6 / 出 24<br>**输入 ≥32K**：入 8 / 出 28 | 元/百万Tokens | 输入 [0, 32K)：入 120 / 出 480<br>输入 ≥32K：入 160 / 出 560 | 第 1 档 输入 [0, 32K)（6/24 → 120/480） | 输入 ≥32K 一档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方缓存命中（元/百万Tokens）：1.3 / 2（按档分列；不覆盖目录原价）。 |
| 30 | `GLM-5-Turbo` | 入 100 / 出 440 | **输入 [0, 32K)**：入 5 / 出 22<br>**输入 ≥32K**：入 7 / 出 26 | 元/百万Tokens | 输入 [0, 32K)：入 100 / 出 440<br>输入 ≥32K：入 140 / 出 520 | 第 1 档 输入 [0, 32K)（5/22 → 100/440） | 输入 ≥32K 一档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方缓存命中（元/百万Tokens）：1.2 / 1.8（按档分列；不覆盖目录原价）。 |
| 31 | `GLM-5` | 入 80 / 出 360 | **输入 [0, 32K)**：入 4 / 出 18<br>**输入 ≥32K**：入 6 / 出 22 | 元/百万Tokens | 输入 [0, 32K)：入 80 / 出 360<br>输入 ≥32K：入 120 / 出 440 | 第 1 档 输入 [0, 32K)（4/18 → 80/360） | 输入 ≥32K 一档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方缓存命中（元/百万Tokens）：1 / 1.5（按档分列；不覆盖目录原价）。 |
| 32 | `GLM-5V-Turbo` | 入 100 / 出 440 | **输入 [0, 32K)**：入 5 / 出 22<br>**输入 ≥32K**：入 7 / 出 26 | 元/百万Tokens | 输入 [0, 32K)：入 100 / 出 440<br>输入 ≥32K：入 140 / 出 520 | 第 1 档 输入 [0, 32K)（5/22 → 100/440） | 输入 ≥32K 一档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方缓存命中（元/百万Tokens）：1.2 / 1.8（按档分列；不覆盖目录原价）。 |
| 33 | `GLM-4.7` | 入 40 / 出 160 | **输入 [0, 32K)，输出 [0, 0.2K)**：入 2 / 出 8<br>**输入 [0, 32K)，输出 ≥0.2K**：入 3 / 出 14<br>**输入 [32K, 200K)**：入 4 / 出 16 | 元/百万Tokens | 输入 [0, 32K)，输出 [0, 0.2K)：入 40 / 出 160<br>输入 [0, 32K)，输出 ≥0.2K：入 60 / 出 280<br>输入 [32K, 200K)：入 80 / 出 320 | 第 1 档：输入 [0, 32K)·输出 [0, 0.2K)（2/8 → 40/160） | 同输入长度下「输出 ≥0.2K」档；输入 [32K, 200K) 档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方同时按输入长度和输出长度分档。缓存命中 0.4 / 0.6 / 0.8。 |
| 34 | `GLM-4.5-Air` | 入 16 / 出 120 | **输入 [0, 32K)，输出 [0, 0.2K)**：入 0.8 / 出 2<br>**输入 [0, 32K)，输出 ≥0.2K**：入 0.8 / 出 6<br>**输入 [32K, 128K)**：入 1.2 / 出 8 | 元/百万Tokens | 输入 [0, 32K)，输出 [0, 0.2K)：入 16 / 出 40<br>输入 [0, 32K)，输出 ≥0.2K：入 16 / 出 120<br>输入 [32K, 128K)：入 24 / 出 160 | 第 2 档：输入 [0, 32K)·输出 ≥0.2K（0.8/6 → 16/120） | 输出 [0, 0.2K) 档（输出 2 元 → 40 积分）；输入 [32K, 128K) 档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | **注意**：模荐取的不是最低输出档。缓存命中 0.16 / 0.16 / 0.24。 |
| 35 | `GLM-4.6V` | 入 20 / 出 60 | **输入 [0, 32K)**：入 1 / 出 3<br>**输入 [32K, 128K)**：入 2 / 出 6 | 元/百万Tokens | 输入 [0, 32K)：入 20 / 出 60<br>输入 [32K, 128K)：入 40 / 出 120 | 第 1 档 输入 [0, 32K)（1/3 → 20/60） | 输入 [32K, 128K) 一档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方缓存命中（元/百万Tokens）：0.2 / 0.4。 |
| 36 | `GLM-4.6V-FlashX` | 入 3 / 出 30 | **输入 [0, 32K)**：入 0.15 / 出 1.5<br>**输入 [32K, 128K)**：入 0.3 / 出 3 | 元/百万Tokens | 输入 [0, 32K)：入 3 / 出 30<br>输入 [32K, 128K)：入 6 / 出 60 | 第 1 档 输入 [0, 32K)（0.15/1.5 → 3/30） | 输入 [32K, 128K) 一档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方缓存命中（元/百万Tokens）：0.03 / 0.03。 |
| 37 | `GLM-4.5V` | 入 40 / 出 120 | **输入 [0, 32K)**：入 2 / 出 6<br>**输入 [32K, 64K)**：入 4 / 出 12 | 元/百万Tokens | 输入 [0, 32K)：入 40 / 出 120<br>输入 [32K, 64K)：入 80 / 出 240 | 第 1 档 输入 [0, 32K)（2/6 → 40/120） | 输入 [32K, 64K) 一档 | [智谱·API 定价](https://docs.bigmodel.cn/cn/guide/start/pricing) | `snapshots/2026-12-08/zhipu-pricing.txt`（08:31 抓取，正文同昨日）；昨日摘录 `snapshots/2026-12-07/official/zhipu-official-prices.md`（16:04） | 官方缓存命中（元/百万Tokens）：0.4 / 0.8。 |

### 3.3 MiniMax（3 条）· 官网：[MiniMax 国内·定价概览](https://platform.minimax.cn/docs/pricing/overview)

**A 输入长度阶梯（含输出长度档）**（1）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 38 | `MiniMax-M3` | 入 42 / 出 168 | **标准·≤512k 输入 tokens·目录原价**：入 4.2 / 出 16.8<br>**标准·>512k 输入 tokens·目录原价**：入 8.4 / 出 33.6<br>折后（永久五折）：≤512k 2.10/8.40；>512k 4.20/16.80 | 元/百万 tokens | 标准·≤512k 输入 tokens·目录原价：入 84 / 出 336<br>标准·>512k 输入 tokens·目录原价：入 168 / 出 672<br>折后积分：≤512k 42/168；>512k 84/336 | 对齐「≤512k·永久五折后」2.10/8.40（→ 42/168） | ≤512k 目录原价；>512k 原价与折后；优先档（×1.5） | [MiniMax 国内·定价概览](https://platform.minimax.cn/docs/pricing/overview) | `snapshots/2026-12-08/minimax-cn-pricing.txt`（08:31 抓取；页内 dateModified 2026-12-03 20:19:43 上海时间） | 官方「历史模型」表，标注「永久五折」：≤512k 折后 2.10/8.40；>512k 折后 4.20/16.80。优先服务（service_tier=priority）按标准价 ×1.5：≤512k 原价 6.30/25.20、折后 3.15/12.60；>512k 原价 12.60/50.40、折后 6.30/25.20。缓存读取原价/折后：≤512k 0.84/0.42，>512k 1.68/0.84（模荐 cache_ratio=0.2 → 8.4 积分 = 折后 0.42 元）。**折扣与多档并存，先定口径：模荐是否有意按折后价挂？** |

**C 按秒/按视频计费且多档**（2）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 39 | `MiniMax-H3` | 按次 16 | **输出 2K** 0.80/秒；**输出 768P** 0.50/秒；**输入视频** 2K 0.80 / 768P 0.50 每秒；**输入图片**（超出 5 张）0.20/张 | 元/秒（输出视频） | 输出 16 / 10；输入视频 16 / 10；输入图片 4 | 按次 16 = 2K 0.80×20 | 768P 输出档；输入视频每秒；超出免费额度的输入图片每张；单位 次≠秒 | [MiniMax 国内·定价概览](https://platform.minimax.cn/docs/pricing/overview) | `snapshots/2026-12-08/minimax-cn-pricing.txt`（08:31 抓取；页内 dateModified 2026-12-03 20:19:43 上海时间） | 官方：图片输入每次任务前 5 张免费；视频输入按输入时长及输出分辨率计费。 |
| 40 | `MiniMax-Hailuo-2.3` | 按次 70 | **768P 6s** 2.00；**768P 10s** 4.00；**1080P 6s** 3.50 | 元/视频 | 768P 6s 40；768P 10s 80；1080P 6s 70 | 按次 70 = 1080P 6s 3.50×20 | 768P 6s、768P 10s 两档 | [MiniMax 国内·定价概览](https://platform.minimax.cn/docs/pricing/overview) | `snapshots/2026-12-08/minimax-cn-pricing.txt`（08:31 抓取；页内 dateModified 2026-12-03 20:19:43 上海时间） | 官方列在视频「历史模型」表；文生视频、图生视频同价。 |

### 3.4 字节跳动（1 条）· 官网：[火山方舟·模型价格](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)

**C 按秒/按视频计费且多档**（1）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 41 | `doubao-seedance-2-0-260128` | 入 920 / 出 920 | **480p/720p** 不含输入视频 46.00 / 含输入视频 28.00；**1080p** 51.00 / 31.00；**4K** 26.00 / 16.00 | 元/M token | 480p/720p 920 / 560；1080p 1020 / 620；4K 520 / 320 | **今日改为单点**：入/出各 920 积分/百万 tokens（=46 元/M token）= 480p/720p「输入不含视频」一档 | 480p/720p 含输入视频；1080p 两档；4K 两档（共 5 档未体现） | [火山方舟·模型价格](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh) | `snapshots/2026-12-08/volcengine-ark-pricing.txt`（08:31 抓取；页内最近更新 2026.12.07 17:02:44） | **【相对昨日变化】** 昨日模荐为 billing_mode=tiered_expr：1080p_text 46 / 1080p_video 28 / 4K_text 26 / 4K_video 16 / 其它 unsupported 0（其中「1080p」两档数字等于官方 480p/720p，不等于官方 1080p 51/31）。今日分档表达式已移除，quota_type 1→0，pricing_kind 仍为 text（与视频不符）。官方价表未标 260128 版本号。 |

### 3.5 Wafer（1 条）· 官网：[火山方舟·模型价格](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)（Seedream 官方价以火山方舟为准）

**B 图片分辨率/像素分档（含输入图分项）**（1）

| # | 模荐模型ID | 模荐现积分 | 官网各档完整价格（人民币原价） | 单位 | 应算积分（人民币×20） | 模荐对齐了哪一档 | 缺了哪些档 | 官方来源 URL | 抓取依据 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 42 | `doubao-seedream-5-0-pro-260628` | 无 suidian 字段；model_price 0.085×140 = 11.9（推导） | **单图生成** P≤2.61M：0.30；P>2.61M：0.60；**图层拆分** P≤2.61M：0.15；P>2.61M：0.30；**输入图**：首张免费，第 2 张起 0.02 | 元/张 | 单图 6 / 12；图层拆分 3 / 6；输入 0.4 | 推导 11.9 接近「单图 P>2.61M」0.60（→ 12），差 0.1 为美元中间列截断 | 单图 P≤2.61M；图层拆分两档；输入图第 2 张起 | [火山方舟·模型价格](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh) | `snapshots/2026-12-08/volcengine-ark-pricing.txt`（08:31 抓取；页内最近更新 2026.12.07 17:02:44） | 官方价以火山方舟为准，Wafer 聚合不作一手。官方价表未标 260628 版本号。 |

## 4. 备查（不计入 42 条）

### 4.1 官方只有一档价，只是计费单位不一致（2）

| 厂商 | 模荐模型ID | 模荐现积分 | 官网价格（人民币原价） | 单位 | 应算积分 | 说明 | 官方来源 URL | 抓取依据 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 阿里巴巴 | `wanx2.1-i2v-plus` | 按次 14 | **无声 720P** 0.70 | 元/秒（输出） | 14/秒 | 官方仅此一档，无分档缺失；模荐按「次」计，官方按「秒」计 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing) | `snapshots/2026-12-08/aliyun-model-pricing.txt` |
| 阿里巴巴 | `wanx2.1-i2v-turbo` | 按次 4.8 | **无声 480P** 0.24；**无声 720P** 0.24 | 元/秒（输出） | 4.8/秒 | 两档同价，无价格分档；单位 次≠秒 | [阿里云百炼·模型调用价格](https://help.aliyun.com/zh/model-studio/model-pricing) | `snapshots/2026-12-08/aliyun-model-pricing.txt` |

### 4.2 DeepSeek 峰谷价：模荐按空闲时段，高峰未展开（8）

官方来源： [DeepSeek·模型 & 价格](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)；抓取依据：`snapshots/2026-12-08/deepseek-pricing.txt`（08:31，与昨日逐字节一致）。峰谷定义原文：北京时间周一至周五（不含中国法定节假日）9:00–12:00、14:00–18:00 为高峰；其余为空闲。空闲 = 高峰的一半。单位：元/百万 tokens。

| 模荐模型ID | 今日对账分类 | 模荐现积分(入/出) | 官网空闲 / 高峰（人民币原价） | 应算积分·空闲 | 应算积分·高峰 |
| --- | --- | --- | --- | --- | --- |
| `deepseek-flash` | 完全一致 | 入 20 / 出 80 | **空闲** 缓存未命中入 1 / 出 4 / 缓存命中 0.02；**高峰** 入 2 / 出 8 / 缓存命中 0.04 | 20 / 80 / 0.4 | 40 / 160 / 0.8 |
| `DeepSeek-V4.1-Flash` | 完全一致 | 入 20 / 出 80 | **空闲** 缓存未命中入 1 / 出 4 / 缓存命中 0.02；**高峰** 入 2 / 出 8 / 缓存命中 0.04 | 20 / 80 / 0.4 | 40 / 160 / 0.8 |
| `deepseek-v4.1-flash-1017` | 完全一致 | 入 20 / 出 80 | **空闲** 缓存未命中入 1 / 出 4 / 缓存命中 0.02；**高峰** 入 2 / 出 8 / 缓存命中 0.04 | 20 / 80 / 0.4 | 40 / 160 / 0.8 |
| `deepseek-v4-pro` | 完全一致 | 入 90 / 出 270 | **空闲** 缓存未命中入 4.5 / 出 13.5 / 缓存命中 0.15；**高峰** 入 9.0 / 出 27.0 / 缓存命中 0.30 | 90 / 270 / 3 | 180 / 540 / 6 |
| `deepseek-v4-pro-0813` | 完全一致 | 入 90 / 出 270 | **空闲** 缓存未命中入 4.5 / 出 13.5 / 缓存命中 0.15；**高峰** 入 9.0 / 出 27.0 / 缓存命中 0.30 | 90 / 270 / 3 | 180 / 540 / 6 |
| `deepseek-v4-flash` | 在架但官方已改路由 | 入 20 / 出 80 | **空闲** 缓存未命中入 1 / 出 4 / 缓存命中 0.02；**高峰** 入 2 / 出 8 / 缓存命中 0.04 | 20 / 80 / 0.4 | 40 / 160 / 0.8 |
| `DeepSeek-V4-Flash-Vision-Exp` | 在架但官方已改路由 | 入 20 / 出 80 | **空闲** 缓存未命中入 1 / 出 4 / 缓存命中 0.02；**高峰** 入 2 / 出 8 / 缓存命中 0.04 | 20 / 80 / 0.4 | 40 / 160 / 0.8 |
| `deepseek-v4-flash-0731` | 公开价目未见·待确认 | 入 20 / 出 80 | **空闲** 缓存未命中入 1 / 出 4 / 缓存命中 0.02；**高峰** 入 2 / 出 8 / 缓存命中 0.04 | 20 / 80 / 0.4 | 40 / 160 / 0.8 |

说明：`deepseek-v4-flash`、`DeepSeek-V4-Flash-Vision-Exp` 官方脚注称旧名仍可调用，由 DeepSeek-V4.1-Flash-1017 服务并按 Flash 价计费。`deepseek-v4-flash-0731` 官方脚注未列该 ID，表中 Flash 价只是「同系列价」参考，**不能据此确认官方路由**（待确认）。接口里 `deepseek-v4-flash`、`deepseek-v4-pro` 另有 `create_cache_ratio`（缓存写入），官方价目页未列缓存创建单价，待确认。

### 4.3 官方价目页未见，无法判断是否分档（10）

- 智谱 `GLM-4.5`：价目页未列（有 GLM-4.5-Air / GLM-4.5V）；模型页称「即将下线」。
- MiniMax `MiniMax-M2` / `M2.1` / `M2.1-highspeed` / `M2.5` / `M2.5-highspeed` / `M2.7` / `M2.7-highspeed`：国内定价概览现行正文未见。
- DeepSeek `deepseek-v4-flash-0731`：官方脚注未列该 ID。
- 阿里巴巴 `speech-2.8-turbo`：官方 2 元/万字符单价明确，模荐是否按字符累加接口看不到。

### 4.4 缓存价分列（官方单档、但另有缓存命中价）

智谱官方按档列「缓存命中」价（见主表备注）。阿里云百炼价目页写明「输入单价不含缓存单价」，多数千问行只标注「上下文缓存享有折扣」，未给具体缓存单价；只有 qwen3.8-omni-flash 列出缓存命中输入 0.1 元/百万Token（模荐 cache_ratio=0.125 → 2 积分 = 0.1 元，一致）。缓存不覆盖目录原价，本次不单列为优化项。

## 5. 待确认缺口

1. `wan2.6-i2v-flash`：模荐按次 7 积分（≈0.35 元）对不上官方任何一档（有声 0.3/0.5，无声 0.15/0.25 元/秒），需 Mateo 确认当初取价依据。
2. `MiniMax-M3`：模荐按「永久五折后」42/168 挂价，需确认是否有意用折后价；目录原价为 4.20/16.80 元（84/336 积分）。
3. `doubao-seedance-2-0-260128`：今日分档表达式被移除的原因未知；若要恢复分档，需同时修正昨日表达式里「1080p」档等于官方 480p/720p 的错位。
4. `qwen3.7-flash-2026-07-15`：12-07 广场详情截图中 tier_3 行未显示 Length 条件（接口表达式 tier_3 为其余情况，即 256K–1M），可顺手核对前台展示。
5. 视频类（happyhorse / wan* / MiniMax-H3）：模荐按「次」、官方按「秒」，除分档外还有计费单位口径问题。
6. 火山方舟价表未标 260128 / 260628 版本号，按名称级对齐。

## 6. 红线回执

- 未编造官方价；所有官网数字来自今日 08:31–08:32 快照并与 12-07 精核摘录对照。
- 第三方 Wafer 不作一手来源；Seedream 以火山方舟为准。
- 未登录后台、未改生产价、未发布、未产生费用、未建定时任务。未经 Mateo「可以同步」，本清单不代表已生效官网价格。
