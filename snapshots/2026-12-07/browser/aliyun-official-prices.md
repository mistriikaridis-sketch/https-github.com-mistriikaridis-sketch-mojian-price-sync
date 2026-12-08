# 阿里云百炼官方模型价格摘录（人民币原价）

## 抓取元数据

- **抓取时间（Asia/Shanghai）**：2026-12-07 15:36:24 CST
- **最终 URL**：https://help.aliyun.com/zh/model-studio/model-pricing
- **页标题**：阿里云百炼模型价格-大模型服务平台百炼(Model Studio)-阿里云帮助中心
- **地域**：华北2（北京）。页内各价表上方的地域页签共 116 组，抓取时全部已处于「华北2（北京）」选中态（`selected-tab-item`），未改选其他地域。
- **页内更新时间**：2026-12-07 12:49:54（文首「更新时间」原文）
- **一手来源**：上述帮助中心「模型调用价格」页。未改用产品总览页 https://www.aliyun.com/product/bailian/pricing。
- **操作边界**：只读公开文档；未登录、未注册、未点击付费/控制台/下单。用户电脑当时处于离线状态，页面经本环境网络打开，并非用户本机浏览器会话。
- **页首口径（原文摘要）**：
  - 「本文仅展示模型调用原价，请前往百炼控制台查看活动优惠，实际折扣以账单为准。」
  - 上下文缓存：缓存命中的输入 Token 及创建显式缓存的 Token 采用与标准输入不同的计费单价（文中举例：显式缓存创建按标准输入单价的 125% 计费、命中按 10% 计费），「本文价格表中的输入单价不含缓存单价」。缓存细则另见「上下文缓存」文档。
  - 阶梯计费规则：单价取决于**单次请求的输入 Token 总量**；该请求的**所有 Token 均按对应阶梯的单价结算**。K=1,000，M=1,000,000。
  - Batch：文中多处写明「若模型支持Batch调用，其输入和输出Token单价均按实时推理价格的50%计费」。下表仅在模型行标注了「Batch调用半价」时转述该标注，不另自行换算半价。
  - 限时折扣：若表格写成「原价X元（限时N折）」，此处照录原价与折扣标注，不自行算出折后价。
- **锚点链接**：页面**没有按单个 Model ID 的可复制锚点**。价格均在同一张「模型调用价格」文档内。以下为**章节标题**上的 `id`，可拼成定位 URL：`https://help.aliyun.com/zh/model-studio/model-pricing#<id>`。与本次清单相关的章节锚点：

| 章节（页内标题） | 锚点 URL |
| --- | --- |
| 阶梯计费规则 | https://help.aliyun.com/zh/model-studio/model-pricing#阶梯计费规则 |
| 文本生成-千问 | https://help.aliyun.com/zh/model-studio/model-pricing#文本生成-千问 |
| 千问Max | https://help.aliyun.com/zh/model-studio/model-pricing#千问max |
| 千问Plus | https://help.aliyun.com/zh/model-studio/model-pricing#千问plus |
| 千问Flash | https://help.aliyun.com/zh/model-studio/model-pricing#千问flash |
| 千问Long | https://help.aliyun.com/zh/model-studio/model-pricing#千问long |
| 千问Omni | https://help.aliyun.com/zh/model-studio/model-pricing#千问omni |
| 千问VL | https://help.aliyun.com/zh/model-studio/model-pricing#千问vl |
| 千问OCR | https://help.aliyun.com/zh/model-studio/model-pricing#千问ocr |
| 千问Coder | https://help.aliyun.com/zh/model-studio/model-pricing#千问coder |
| 千问翻译模型 | https://help.aliyun.com/zh/model-studio/model-pricing#千问翻译模型 |
| 千问数据挖掘模型 | https://help.aliyun.com/zh/model-studio/model-pricing#千问数据挖掘模型 |
| 通义晓蜜对话分析模型 | https://help.aliyun.com/zh/model-studio/model-pricing#通义晓蜜对话分析模型 |
| 文本生成-千问-开源版 | https://help.aliyun.com/zh/model-studio/model-pricing#文本生成-千问-开源版 |
| Qwen3.8 | https://help.aliyun.com/zh/model-studio/model-pricing#qwen3-8 |
| Qwen3.6 | https://help.aliyun.com/zh/model-studio/model-pricing#qwen3-6 |
| Qwen3.5 | https://help.aliyun.com/zh/model-studio/model-pricing#qwen3-5 |
| 千问图像生成与编辑 | https://help.aliyun.com/zh/model-studio/model-pricing#千问图像生成与编辑 |
| 千问图像生成与编辑2.0系列 | https://help.aliyun.com/zh/model-studio/model-pricing#千问图像生成与编辑2-0系列 |
| 语音合成 / MiniMax | https://help.aliyun.com/zh/model-studio/model-pricing#语音合成 、 https://help.aliyun.com/zh/model-studio/model-pricing#minimax-2 |
| 视频生成 | https://help.aliyun.com/zh/model-studio/model-pricing#视频生成 |
| HappyHorse-文生视频 | https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-文生视频 |
| HappyHorse-图生视频-基于首帧 | https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-图生视频-基于首帧 |
| HappyHorse-参考生视频 | https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-参考生视频 |
| HappyHorse-视频编辑 | https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-视频编辑 |
| 万相3.0-视频生成 | https://help.aliyun.com/zh/model-studio/model-pricing#万相3-0-视频生成 |
| 万相-图生视频-基于首帧 | https://help.aliyun.com/zh/model-studio/model-pricing#万相-图生视频-基于首帧 |
| 文本向量 | https://help.aliyun.com/zh/model-studio/model-pricing#文本向量 |
| 文本排序模型 | https://help.aliyun.com/zh/model-studio/model-pricing#文本排序模型 |

- **截图目录**：`/workspace/mojian-price-sync/snapshots/2026-12-07/browser/aliyun/`

## 查找结果总览

本次清单中的模型 **全部在该页读到**（名称按页内 Model ID / 模型名称原文，未做猜测映射）。未发现「未读到」项。

页内官方 ID 与清单不完全相同但已对上的写法：

- `speech-2.8-turbo` 在页内写作 **`MiniMax/speech-2.8-turbo`**（语音合成 · MiniMax 表「模型名称」列）。

---

## 一、文本 / 多模态等

单位若无另外说明，均为 **元 / 每百万 Token**。免费额度按页内原文转载，不是原价的一部分。

### qwen-plus（章节：千问Plus）

- **截图**：`02-qwen-plus-qwen3.5-plus-tiers.png`，`02b-qwen-plus-qwen3.5-plus-viewport-headers.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问plus
- **计费规则（章节原文）**：按输入Token和输出Token计费。影响计费的因素：若模型支持Batch调用，其输入和输出Token单价均按实时推理价格的50%计费。
- **表头原文**：模型 ID（Model ID）；单次请求的输入Token范围；输入单价（每百万Token）；输出单价（每百万Token）分为「非思考模式」「思考模式（思维链+回答）」；免费额度。
- **行内标注**：当前能力等同于 qwen-plus-2025-12-01；**Batch调用半价**。（该行未写「上下文缓存享有折扣」。）
- **全部阶梯与「思维链+回答」列**：

| 单次请求的输入Token范围 | 输入单价（每百万Token） | 输出·非思考模式 | 输出·思考模式（思维链+回答） | 免费额度 |
| --- | --- | --- | --- | --- |
| 0<Token≤128K | 0.8元 | 2元 | 8元 | 无 |
| 128K<Token≤256K | 2.4元 | 20元 | 24元 | （同上，跨行合并为「无」） |
| 256K<Token≤1M | 4.8元 | 48元 | 64元 | （同上） |

同表还有 `qwen-plus-latest`、`qwen-plus-2025-12-01`（阶梯价与上表相同）以及更早的无阶梯快照行（如 `qwen-plus-2025-07-14` / `qwen-plus-2025-04-28`：无阶梯计价，输入 0.8元、非思考 2元、思维链+回答 8元）。清单主 ID 以别名行 `qwen-plus` 为准。

### qwen3.5-plus（章节：千问Plus，同表）

- **截图 / 锚点**：同上
- **行内标注**：当前能力等同于 qwen3.5-plus-2026-02-15。（该行未写 Batch 或缓存标注。）
- **全部阶梯与「思维链+回答」列**：

| 单次请求的输入Token范围 | 输入单价（每百万Token） | 输出·非思考模式 | 输出·思考模式（思维链+回答） | 免费额度 |
| --- | --- | --- | --- | --- |
| 0<Token≤128K | 0.8元 | 4.8元 | 4.8元 | 无 |
| 128K<Token≤256K | 2元 | 12元 | 12元 | （同上） |
| 256K<Token≤1M | 4元 | 24元 | 24元 | （同上） |

### qwen-flash（章节：千问Flash）

- **截图**：`07-qwen-flash-family-qwen3.7-flash-qwen3.5-flash.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问flash
- **计费规则（章节原文）**：按输入Token和输出Token计费。若模型支持Batch调用，输入和输出均按实时推理价格的50%计费；若支持上下文缓存，仅输入Token享有折扣。两者不能同时生效。
- **表头原文**：模式；单次请求的输入Token数；输入单价（每百万Token）；输出单价（每百万Token）列下标注「思维链+回答」（本表为**单一输出列**，不再分非思考/思考两列）。
- **行内标注**：当前能力等同于 qwen-flash-2025-07-28；**Batch调用半价**；**上下文缓存享有折扣**。模式：**非思考和思考模式**。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤128K | 0.15元 | 1.5元 | 无 |
| 128K<Token≤256K | 0.6元 | 6元 | （同上） |
| 256K<Token≤1M | 1.2元 | 12元 | （同上） |

### qwen-max（章节：千问Max，「更多模型」第二张表）

- **截图**：`06-qwen-max.png`（家族主表见 `05-qwen-max-family-qwen3.8-max-qwen3.7-max.png`）
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问max
- **计费规则（章节原文）**：按输入Token和输出Token计费。Batch 为实时价 50%；上下文缓存仅输入享有折扣；两者不能同时生效。
- **表头**：模式；单次请求的输入Token数；输入单价（每百万Token）；输出单价（每百万Token）（本表该行无「思维链+回答」分列，输出为单列）。
- 该行**未**标注 Batch / 缓存。

| 模式 | 单次请求的输入Token数 | 输入单价 | 输出单价 | 免费额度 |
| --- | --- | --- | --- | --- |
| 仅非思考模式 | 无阶梯计价 | 2.4元 | 9.6元 | 无 |

### qwen-long（章节：千问Long）

- **截图**：`08-qwen-long.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问long
- **计费规则**：按输入Token和输出Token计费。支持 Batch 时按实时价 50%。
- **地域页签**：该节仅见「华北2（北京）」。
- **行内标注**：**Batch调用半价**。无阶梯分列。

| 输入单价（每百万Token） | 输出单价（每百万Token） | 免费额度 |
| --- | --- | --- |
| 0.5元 | 2元 | 无 |

### qwen-doc-turbo（章节：千问数据挖掘模型）

- **截图**：`13-qwen-doc-turbo.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问数据挖掘模型
- **计费规则**：按输入Token和输出Token计费。地域页签仅「华北2（北京）」。无阶梯。该行无 Batch/缓存标注。

| 输入单价（每百万Token） | 输出单价（每百万Token） | 免费额度 |
| --- | --- | --- |
| 0.6元 | 1元 | 无 |

### qwen-mt-flash / qwen-mt-lite / qwen-mt-plus（章节：千问翻译模型）

- **截图**：`12-qwen-mt-plus-flash-lite.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问翻译模型
- **计费规则**：按输入Token和输出Token计费。无阶梯。无 Batch/缓存标注。

| Model ID | 输入单价（每百万Token） | 输出单价（每百万Token） | 免费额度 |
| --- | --- | --- | --- |
| qwen-mt-plus | 1.8元 | 5.4元 | 100万Token |
| qwen-mt-flash | 0.7元 | 1.95元 | 100万Token |
| qwen-mt-lite | 0.6元 | 1.6元 | 100万Token |

### qwen-vl-ocr / qwen3.5-ocr（章节：千问OCR）

- **截图**：`10-qwen3.5-ocr-qwen-vl-ocr.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问ocr
- **计费规则**：按输入Token和输出Token计费。支持 Batch 时按实时价 50%。无阶梯。

| Model ID | 行内标注 | 输入单价（每百万Token） | 输出单价（每百万Token） | 免费额度 |
| --- | --- | --- | --- | --- |
| qwen3.5-ocr | （无 Batch/缓存标注） | 0.5元 | 2元 | 100万Token |
| qwen-vl-ocr | 当前能力等同于 qwen-vl-ocr-2025-11-20；**Batch调用半价** | 0.3元 | 0.5元 | 100万Token |

### qwen3-coder-flash（章节：千问Coder）

- **截图**：`11-qwen3-coder-flash.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问coder
- **计费规则**：按输入Token和输出Token计费。若支持上下文缓存，仅输入Token享有折扣。章节说明「以下模型所有地域均无免费额度。」该行未标注缓存。
- **行内标注**：当前能力等同于 qwen3-coder-flash-2025-07-28。

| 单次请求的输入Token数 | 输入单价（每百万Token） | 输出单价（每百万Token） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤32K | 1元 | 4元 | 无 |
| 32K<Token≤128K | 1.5元 | 6元 | （同上） |
| 128K<Token≤256K | 2.5元 | 10元 | （同上） |
| 256K<Token≤1M | 5元 | 25元 | （同上） |

### qwen3-vl-plus（章节：千问VL）

- **截图**：`09-qwen3-vl-plus.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问vl
- **计费规则**：按输入Token和输出Token计费。支持 Batch 时按实时价 50%。
- **行内标注**：**Batch调用半价**；**上下文缓存享有折扣**。模式：**非思考和思考模式**。输出为单一「思维链+回答」列。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤32K | 1元 | 10元 | 100万Token |
| 32K<Token≤128K | 1.5元 | 15元 | （同上） |
| 128K<Token≤256K | 3元 | 30元 | （同上） |

### qwen3.5-122b-a10b / qwen3.5-27b / qwen3.5-35b-a3b / qwen3.5-397b-a17b（章节：文本生成-千问-开源版 · Qwen3.5）

- **截图**：`17-qwen3.5-oss-397b-122b-27b-35b.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#qwen3-5
- **计费规则**：按输入Token和输出Token计费。章节说明「以下模型所有地域均无免费额度。」
- **表头**：单次请求的输入Token范围；输入单价（每百万Token）；输出单价（每百万Token）分为「非思考模式」「思考模式（思维链+回答）」。各行无 Batch/缓存标注。

| Model ID | 单次请求的输入Token范围 | 输入 | 输出·非思考模式 | 输出·思考模式（思维链+回答） | 免费额度 |
| --- | --- | --- | --- | --- | --- |
| qwen3.5-397b-a17b | 0<Token≤128K | 1.2元 | 7.2元 | 7.2元 | 无 |
| qwen3.5-397b-a17b | 128K<Token≤256K | 3元 | 18元 | 18元 | （同上） |
| qwen3.5-122b-a10b | 0<Token≤128K | 0.8元 | 6.4元 | 6.4元 | 无 |
| qwen3.5-122b-a10b | 128K<Token≤256K | 2元 | 16元 | 16元 | （同上） |
| qwen3.5-27b | 0<Token≤128K | 0.6元 | 4.8元 | 4.8元 | 无 |
| qwen3.5-27b | 128K<Token≤256K | 1.8元 | 14.4元 | 14.4元 | （同上） |
| qwen3.5-35b-a3b | 0<Token≤128K | 0.4元 | 3.2元 | 3.2元 | 无 |
| qwen3.5-35b-a3b | 128K<Token≤256K | 1.6元 | 12.8元 | 12.8元 | （同上） |

### qwen3.5-flash（章节：千问Flash）

- **截图**：`07-qwen-flash-family-qwen3.7-flash-qwen3.5-flash.png`
- **行内标注**：当前能力等同于 qwen3.5-flash-2026-02-23；**Batch调用半价**；**上下文缓存享有折扣**。模式：非思考和思考模式。输出为单一「思维链+回答」列。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤128K | 0.2元 | 2元 | 无 |
| 128K<Token≤256K | 0.8元 | 8元 | （同上） |
| 256K<Token≤1M | 1.2元 | 12元 | （同上） |

### qwen3.6-27b / qwen3.6-35b-a3b（章节：Qwen3.6）

- **截图**：`16-qwen3.6-35b-a3b-qwen3.6-27b.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#qwen3-6
- **计费规则**：按输入Token和输出Token计费。章节说明「以下模型所有地域均无免费额度。」输出分「非思考模式」「思考模式（思维链+回答）」两列。各行无 Batch/缓存标注。页内这两行都只列出一档 `0<Token≤256K`，未见更高阶梯。

| Model ID | 单次请求的输入Token范围 | 输入 | 输出·非思考模式 | 输出·思考模式（思维链+回答） | 免费额度 |
| --- | --- | --- | --- | --- | --- |
| qwen3.6-35b-a3b | 0<Token≤256K | 1.8元 | 10.8元 | 10.8元 | 无 |
| qwen3.6-27b | 0<Token≤256K | 3元 | 18元 | 18元 | 无 |

### qwen3.6-flash（章节：千问Flash）

- **截图**：`07-qwen-flash-family-qwen3.7-flash-qwen3.5-flash.png`
- **行内标注**：当前能力等同于 qwen3.6-flash-2026-04-16；**Batch调用半价**；**上下文缓存享有折扣**。模式：非思考和思考模式。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤256K | 1.2元 | 7.2元 | 无 |
| 256K<Token≤1M | 4.8元 | 28.8元 | （同上） |

### qwen3.6-plus（章节：千问Plus）

- **截图**：`02-qwen-plus-qwen3.5-plus-tiers.png`
- **行内标注**：当前能力等同于 qwen3.6-plus-2026-04-02。（未写 Batch/缓存。）输出分非思考 / 思考模式（思维链+回答）两列。

| 单次请求的输入Token范围 | 输入 | 输出·非思考模式 | 输出·思考模式（思维链+回答） | 免费额度 |
| --- | --- | --- | --- | --- |
| 0<Token≤256K | 2元 | 12元 | 12元 | 无 |
| 256K<Token≤1M | 8元 | 48元 | 48元 | （同上） |

### qwen3.7-flash / qwen3.7-flash-2026-07-15（章节：千问Flash）

- **截图**：`07-qwen-flash-family-qwen3.7-flash-qwen3.5-flash.png`
- `qwen3.7-flash` 行内标注：当前能力等同于 **qwen3.7-flash-2026-07-15**；**Batch调用半价**；**上下文缓存享有折扣**。
- `qwen3.7-flash-2026-07-15` 行未再写 Batch/缓存标注。两行模式均为**非思考和思考模式**，价档相同。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤32K | 0.2元 | 0.8元 | 无 |
| 32K<Token≤256K | 0.6元 | 2.4元 | （同上） |
| 256K<Token≤1M | 1.2元 | 4.8元 | （同上） |

### qwen3.7-max（章节：千问Max）

- **截图**：`05-qwen-max-family-qwen3.8-max-qwen3.7-max.png`
- **行内标注**：当前能力等同于 qwen3.7-max-2026-05-20；**Batch调用半价**；**上下文缓存享有折扣**。模式：**非思考和思考模式**。输出为单一「思维链+回答」列。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤1M | 12元 | 36元 | 无 |

### qwen3.7-plus（章节：千问Plus）

- **截图**：`02-qwen-plus-qwen3.5-plus-tiers.png`、`02b-qwen-plus-qwen3.5-plus-viewport-headers.png`
- **行内标注**：当前能力等同于 qwen3.7-plus-2026-05-26；**Batch调用半价**；**上下文缓存享有折扣**。
- 页内该行写成「原价…（限时8折）」，下面按原文照录原价及折扣标注。

| 单次请求的输入Token范围 | 输入单价 | 输出·非思考模式 | 输出·思考模式（思维链+回答） | 免费额度 |
| --- | --- | --- | --- | --- |
| 0<Token≤256K | 原价2元（限时8折） | 原价8元（限时8折） | 原价8元（限时8折） | 100万Token |
| 256K<Token≤1M | 原价6元（限时8折） | 原价24元（限时8折） | 原价24元（限时8折） | （同上） |

同表快照行 `qwen3.7-plus-2026-05-26` 写出的是未加「限时8折」字样的 2/8/8 与 6/24/24 元，免费额度「无」。

### qwen3.7-text-embedding / qwen3.7-text-embedding-flash（章节：文本向量）

- **截图**：`26-qwen3.7-text-embedding.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#文本向量
- **计费规则**：按输入Token计费，**输出不计费**。支持 Batch 时输入和输出单价均按实时推理价格的 50% 计费。
- 两行均标注 **Batch调用半价**。无阶梯。

| Model ID | 输入单价（每百万Token） | 输出 | 免费额度 |
| --- | --- | --- | --- |
| qwen3.7-text-embedding | 0.5元 | 不计费（章节规则） | 100万Token |
| qwen3.7-text-embedding-flash | 0.125元 | 不计费（章节规则） | 100万Token |

### qwen3.7-text-rerank（章节：排序模型 · 文本排序模型）

- **截图**：`27-qwen3.7-text-rerank.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#文本排序模型
- **计费规则**：按输入Token计费，输出不计费。无 Batch 标注。

| 输入单价（每百万Token）原文 | 免费额度 |
| --- | --- |
| 文本输入：0.5元 | 100万Token |

### qwen3.8-2.4t-a95b / qwen3.8-27b（章节：文本生成-千问-开源版 · Qwen3.8）

- **截图**：`15-qwen3.8-2.4t-a95b-qwen3.8-27b.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#qwen3-8
- **计费规则**：按输入Token和输出Token计费。两行均标注 **上下文缓存享有折扣**。模式：非思考和思考模式。输出为单一「思维链+回答」列。

| Model ID | 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- | --- |
| qwen3.8-2.4t-a95b | 0<Token≤1M | 12元 | 36元 | 100万Token |
| qwen3.8-27b | 0<Token≤1M | 3元 | 12元 | 100万Token |

### qwen3.8-flash（章节：千问Flash）

- **截图**：`07-qwen-flash-family-qwen3.7-flash-qwen3.5-flash.png`
- **行内标注**：**上下文缓存享有折扣**（未见 Batch 标注）。模式：非思考和思考模式。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤1M | 0.8元 | 2.7元 | 100万Token |

### qwen3.8-max（章节：千问Max）

- **截图**：`05-qwen-max-family-qwen3.8-max-qwen3.7-max.png`
- **行内标注**：**Batch调用半价**；**上下文缓存享有折扣**。模式：非思考和思考模式。

| 单次请求的输入Token数 | 输入单价 | 输出单价（思维链+回答） | 免费额度 |
| --- | --- | --- | --- |
| 0<Token≤1M | 12元 | 36元 | 100万Token |

### qwen3.8-omni-flash（章节：千问Omni）

- **截图**：`18-qwen3.8-omni-flash.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问omni
- **计费规则（章节原文）**：按输入Token和输出Token计费。不同模态的Token计算规则请参见「计费与限流」。
- 该模型在 Omni 第一节表，列结构与后面的 Qwen3.5-Omni 多模态分列不同，原文如下（华北2（北京）页签下）：

| Model ID | 服务部署范围 | 输入单价（每百万Token） | 缓存命中输入单价（每百万Token） | 输出单价（每百万Token） | 免费额度 |
| --- | --- | --- | --- | --- | --- |
| qwen3.8-omni-flash | 中国内地 | 0.8元 | 0.1元 | 2.7元 | 100万Token |

同页另有 realtime 变体 `qwen3.8-omni-flash-realtime`（千问Omni-Realtime 节，单价：元/百万 Token，输入文本/图片/视频 1.5、输入音频 6、输出文本 4.5、输出音频 12），**不是**清单中的 `qwen3.8-omni-flash` 本身。

### tongyi-xiaomi-analysis-flash / tongyi-xiaomi-analysis-pro（章节：通义晓蜜对话分析模型）

- **截图**：`14-tongyi-xiaomi-analysis.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#通义晓蜜对话分析模型
- **计费规则**：按输入Token和输出Token计费。支持 Batch 时按实时价 50%；支持上下文缓存时仅输入享有折扣；两者不能同时生效。地域页签仅「华北2（北京）」。
- 两行均标注 **上下文缓存享有折扣**（未见 Batch 标注）。无阶梯。

| Model ID | 输入单价（每百万Token） | 输出单价（每百万Token） | 免费额度 |
| --- | --- | --- | --- |
| tongyi-xiaomi-analysis-flash | 0.2元 | 0.4元 | 100万Token |
| tongyi-xiaomi-analysis-pro | 1.0元 | 2.7元 | 100万Token |

---

## 二、图片

章节总规则（「图像生成」）：按输入图像和成功生成的图像张数计费。未说明输入图像价格的模型，输入不计费，仅输出计费。请求失败不产生任何费用，也不消耗免费额度。

### qwen-image-3.0 / qwen-image-3.0-pro（章节：千问图像生成与编辑）

- **截图**：`03-qwen-image-3.0-pro-and-3.0.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问图像生成与编辑
- 计费说明：「按输入输出的图像张数计费」。
- 表头：输出图像分辨率；输入单价；输出单价；免费额度。
- **1k / 2k 的输入单价在表内为合并单元格**，截图可见 2k 行与 1k 行共用「0.02元/张」，不是空缺。

| Model ID | 输出图像分辨率 | 输入单价 | 输出单价 | 免费额度 |
| --- | --- | --- | --- | --- |
| qwen-image-3.0-pro | 1k | 0.02元/张 | 0.25元/张 | 输入输出共10张 |
| qwen-image-3.0-pro | 2k | 0.02元/张（与 1k 合并单元格） | 0.5元/张 | （同上） |
| qwen-image-3.0 | 1k | 0.02元/张 | 0.18元/张 | 输入输出共10张 |
| qwen-image-3.0 | 2k | 0.02元/张（与 1k 合并单元格） | 0.18元/张 | （同上） |

### qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-2.1-pro / qwen-image-2.1-turbo（章节：千问图像生成与编辑2.0系列）

- **截图**：`19-qwen-image-2.0-2.1-series.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#千问图像生成与编辑2-0系列
- 章节原文：「qwen-image-2.0 系列按张计费，支持文生图与图生图/图像编辑，各地域单价如下。」
- **该表只有「输出单价」列，没有输入单价列**（按图像生成总规则：未说明输入图像价格则输入不计费）。表内也未再分分辨率档。

| Model ID | 输出单价 | 免费额度 |
| --- | --- | --- |
| qwen-image-2.1-pro | 0.25元/张 | 10张 |
| qwen-image-2.1-turbo | 0.1元/张 | 10张 |
| qwen-image-2.0-pro | 0.5元/张 | 无 |
| qwen-image-2.0 | 0.2元/张 | 无 |

---

## 三、视频

除特别注明外，计费规则原文为：输入不计费，输出按成功生成的视频秒数计费；请求失败不产生费用，也不消耗免费额度。HappyHorse-视频编辑、万相3.0-视频生成则为「输入视频和输出视频均按视频秒数计费」。

### happyhorse-1.1-t2v（HappyHorse-文生视频）

- **截图**：`20-happyhorse-1.1-t2v.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-文生视频
- 章节原文补充：不同输出视频分辨率（480P/720P/1080P）单价不同。未见有声/无声分档。
- 输出单价：480P **0.45元/秒**；720P **0.9元/秒**；1080P **1.2元/秒**。免费额度 10秒。

### happyhorse-1.1-i2v（HappyHorse-图生视频-基于首帧）

- **截图**：`21-happyhorse-1.1-i2v.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-图生视频-基于首帧
- 未见有声/无声分档。
- 输出单价：480P **0.45元/秒**；720P **0.9元/秒**；1080P **1.2元/秒**。免费额度 10秒。
- （同表 `happyhorse-1.0-i2v` 非本次清单主 ID：720P 0.9元/秒，1080P 1.6元/秒，免费额度无。已用放大截图核对 1080P 为 **1.6** 而非 1.5。）

### happyhorse-1.1-r2v（HappyHorse-参考生视频）

- **截图**：`22-happyhorse-1.1-r2v.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-参考生视频
- 未见有声/无声分档。
- 输出单价：480P **0.45元/秒**；720P **0.9元/秒**；1080P **1.2元/秒**。免费额度 10秒。

### happyhorse-1.0-video-edit（HappyHorse-视频编辑）

- **截图**：`23-happyhorse-1.0-video-edit.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#happyhorse-视频编辑
- **计费规则原文**：输入视频和输出视频均按视频秒数计费。请求失败不产生费用，也不占用免费额度。
- **列表头为「输入和输出单价」**（不是仅输出）。未见有声/无声分档，未见 480P 档。
- 720P **0.9元/秒**；1080P **1.6元/秒**。免费额度 10秒。

### wan3.0-video / wan3.0-video-prime（万相3.0-视频生成）

- **截图**：`04-wan3.0-video-and-prime.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#万相3-0-视频生成
- **计费规则原文**：输入视频和输出视频均按视频秒数计费。计费公式：计费时长 = 输入视频时长 + 输出视频时长。输入按实际输入秒数，输出按成功生成秒数。章节说明「以下模型所有地域均无免费额度。」
- 另有说明：资源紧张时，wan3.0-video-prime 的个别任务可能降级为 wan3.0-video 完成推理，系统将按 wan3.0-video 的单价计费；实际提供服务的模型以 API 响应 usage 中的 served_model 字段为准。
- **列表头为「输入和输出单价」**。页内未见有声/无声分档。

| Model ID | 输出视频分辨率 | 输入和输出单价（单元格原文） | 免费额度 |
| --- | --- | --- | --- |
| wan3.0-video-prime | 480P | 0.45元/秒 | 无 |
| wan3.0-video-prime | 720P | 0.9元/秒 | （同上） |
| wan3.0-video-prime | 1080P | 1.8元/秒 | （同上） |
| wan3.0-video | 480P | **0.3**（单元格内未写出「元/秒」） | 无 |
| wan3.0-video | 720P | **0.6**（单元格内未写出「元/秒」） | （同上） |
| wan3.0-video | 1080P | **1.2**（单元格内未写出「元/秒」） | （同上） |

说明：`wan3.0-video` 这三格在截图和 DOM 文本中确实只有数字，没有「元/秒」字样；同表 prime 行写的是「0.45元/秒」等。此处不补写单位。

### wan2.6-i2v / wan2.6-i2v-flash / wan2.5-i2v-preview / wan2.2-i2v-flash / wan2.2-i2v-plus / wanx2.1-i2v-plus / wanx2.1-i2v-turbo（万相-图生视频-基于首帧）

- **截图**：`24-wan-wanx-i2v-series.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#万相-图生视频-基于首帧
- **计费规则原文**：输入不计费，输出按成功生成的视频秒数计费。不同输出视频分辨率和视频类型（有声/无声）单价不同。章节说明「以下模型所有地域均无免费额度。」
- 下表「有声/无声」按页内该行**实际写出的「输出视频类型」**摘录。未写出的档位标为「页内未列出」，不猜测对称价。

| Model ID | 输出视频类型（原文） | 分辨率 | 输出单价 | 免费额度 |
| --- | --- | --- | --- | --- |
| wan2.6-i2v-flash | 有声视频（audio=true） | 720P | 0.3元/秒 | 无 |
| wan2.6-i2v-flash | 有声视频（audio=true） | 1080P | 0.5元/秒 | （同上） |
| wan2.6-i2v-flash | 无声视频（audio=false） | 720P | 0.15元/秒 | （同上） |
| wan2.6-i2v-flash | 无声视频（audio=false） | 1080P | 0.25元/秒 | （同上） |
| wan2.6-i2v | 有声视频（页内仅此类型，无 audio= 标注，也无无声档） | 720P | 0.6元/秒 | 无 |
| wan2.6-i2v | 有声视频 | 1080P | 1元/秒 | （同上） |
| wan2.5-i2v-preview | 有声视频（仅此类型，无无声档） | 480P | 0.3元/秒 | 无 |
| wan2.5-i2v-preview | 有声视频 | 720P | 0.6元/秒 | （同上） |
| wan2.5-i2v-preview | 有声视频 | 1080P | 1元/秒 | （同上） |
| wan2.2-i2v-flash | 无声视频（仅此类型，无有声档） | 480P | 0.10元/秒 | 无 |
| wan2.2-i2v-flash | 无声视频 | 720P | 0.20元/秒 | （同上） |
| wan2.2-i2v-flash | 无声视频 | 1080P | 0.48元/秒 | （同上） |
| wan2.2-i2v-plus | 无声视频（仅此类型，无有声档；未见 720P 档） | 480P | 0.14元/秒 | 无 |
| wan2.2-i2v-plus | 无声视频 | 1080P | 0.70元/秒 | （同上） |
| wanx2.1-i2v-turbo | 无声视频（仅此类型，无有声档） | 480P | 0.24元/秒 | 无 |
| wanx2.1-i2v-turbo | 无声视频 | 720P | 0.24元/秒 | （同上） |
| wanx2.1-i2v-plus | 无声视频（仅此类型，无有声档；仅见 720P） | 720P | 0.70元/秒 | 无 |

---

## 四、语音

### MiniMax/speech-2.8-turbo（清单名 speech-2.8-turbo；章节：语音合成 · MiniMax）

- **截图**：`25-minimax-speech-2.8-turbo.png`
- **锚点**：https://help.aliyun.com/zh/model-studio/model-pricing#minimax-2 （章节「语音合成」为 `#语音合成`）
- **计费单位原文（必须照录）**：
  - 语音合成大节前的字符计算说明：「本节中按字符数计费的模型（输入单价按“**每万字符**”计）」；并规定汉字（含简繁/日文汉字/韩文汉字）计为 2 个字符，其他字符计为 1 个字符；SSML 标签本身不计入。
  - MiniMax 小节计费规则原文：「**按输入文本的字符数计费，输出不计费。**」
  - 「**复刻音色收取一次性费用，费用在首次使用该音色进行语音合成的时候，与语音合成的费用一同出账。**」
- **表头原文**：模型名称；**语音合成单价（每万字符）**；**复刻一个音色**；免费额度。
- **该行原文价格**：

| 模型名称（页内原文） | 语音合成单价（每万字符） | 复刻一个音色 | 免费额度 |
| --- | --- | --- | --- |
| MiniMax/speech-2.8-turbo | 2元 | 9.9元（在首次使用复刻出来的音色进行语音合成的时候收取） | 无 |

结论：语音合成是 **每万字符**（不是按次）；**音色复刻另计**，为一次性 9.9元，在首次使用该复刻音色做语音合成时收取。地域页签为「华北2（北京）」。

---

## 五、截图文件清单

目录：`/workspace/mojian-price-sync/snapshots/2026-12-07/browser/aliyun/`

| 文件名 | 内容 |
| --- | --- |
| 01-header-update-time-huabei2-beijing.png | 文首、更新时间、阶梯规则、华北2（北京）选中态 |
| 02-qwen-plus-qwen3.5-plus-tiers.png | 千问Plus 价表（含 qwen3.5-plus、qwen-plus 全部阶梯） |
| 02b-qwen-plus-qwen3.5-plus-viewport-headers.png | 同表视口，可见「非思考模式 / 思考模式（思维链+回答）」表头 |
| 03-qwen-image-3.0-pro-and-3.0.png | 千问图像 3.0 / 3.0-pro（1k/2k，输入合并单元格） |
| 04-wan3.0-video-and-prime.png | wan3.0-video / wan3.0-video-prime |
| 05-qwen-max-family-qwen3.8-max-qwen3.7-max.png | 千问Max 主表（qwen3.8-max、qwen3.7-max 等） |
| 06-qwen-max.png | qwen-max（更多模型表） |
| 07-qwen-flash-family-qwen3.7-flash-qwen3.5-flash.png | 千问Flash 家族（含 qwen3.8/3.7/3.6/3.5-flash、qwen-flash） |
| 08-qwen-long.png | qwen-long |
| 09-qwen3-vl-plus.png | qwen3-vl-plus 阶梯 |
| 10-qwen3.5-ocr-qwen-vl-ocr.png | qwen3.5-ocr、qwen-vl-ocr |
| 11-qwen3-coder-flash.png | qwen3-coder-flash 阶梯 |
| 12-qwen-mt-plus-flash-lite.png | qwen-mt-plus / flash / lite |
| 13-qwen-doc-turbo.png | qwen-doc-turbo |
| 14-tongyi-xiaomi-analysis.png | tongyi-xiaomi-analysis-flash / pro |
| 15-qwen3.8-2.4t-a95b-qwen3.8-27b.png | 开源版 Qwen3.8 |
| 16-qwen3.6-35b-a3b-qwen3.6-27b.png | 开源版 Qwen3.6（含思维链+回答列） |
| 17-qwen3.5-oss-397b-122b-27b-35b.png | 开源版 Qwen3.5 四模型阶梯 |
| 18-qwen3.8-omni-flash.png | qwen3.8-omni-flash（含缓存命中输入单价） |
| 19-qwen-image-2.0-2.1-series.png | qwen-image 2.0/2.1 系列按张价 |
| 20-happyhorse-1.1-t2v.png | happyhorse-1.1-t2v |
| 21-happyhorse-1.1-i2v.png | happyhorse-1.1-i2v |
| 22-happyhorse-1.1-r2v.png | happyhorse-1.1-r2v |
| 23-happyhorse-1.0-video-edit.png | happyhorse-1.0-video-edit（输入和输出单价） |
| 24-wan-wanx-i2v-series.png | wan2.6/2.5/2.2 与 wanx2.1 图生视频（有声/无声、分辨率） |
| 25-minimax-speech-2.8-turbo.png | MiniMax 语音合成（每万字符 + 复刻音色） |
| 26-qwen3.7-text-embedding.png | 文本向量（含 embedding / embedding-flash） |
| 27-qwen3.7-text-rerank.png | 文本排序（含 qwen3.7-text-rerank） |
