# 模荐价格监控工作流

> 本文件与仓库内 skill `.cursor/skills/mojian-price-monitor/SKILL.md` 口径一致，是它的展开版。
> 冲突时以 `RUNBOOK.md`、`SOURCE-REGISTRY.md` 和 skill 正文为准。
> 产出性质：**对账 + 建议清单，待人审，尚未生效。**

## 0. 一句话定位

把**模荐经纬当前上架模型的积分价 / 展示 Official $**，和**厂商官方公布的人民币原价**逐条对照，按固定换算分好类，产出日报和建议同步清单，交 Mateo 人审。只做对账，不改生产价。

## 1. 开工

1. 读 `RUNBOOK.md`（职责、做法、红线）。
2. 读 `SOURCE-REGISTRY.md`（各厂商官方价目页、Wafer 说明、未上架厂商名单、必须拆开的情况）。
3. 确认对账范围：以**模荐当前上架模型**为准。默认只对照阿里巴巴、智谱、MiniMax、DeepSeek、字节跳动；Wafer 名下 Seedream 以火山方舟为官方价。接口 `vendors` 里的其他厂商（OpenAI、Anthropic 等）未经 Mateo 点名不扩范围。
4. 确认当日日期（Asia/Shanghai），准备 `snapshots/YYYY-MM-DD/`。

## 2. 数据来源

### 2.1 模荐侧

| 用途 | URL | 说明 |
| --- | --- | --- |
| 结构化价格数据 | https://modelrec.net/api/pricing | 公开接口；含 `data`（模型列表）、`pricing_version`、`model_count`、`vendors` |
| 价目表页面 | https://modelrec.net/price_list | 【计价与汇率说明】在本页**页底** |
| 模型广场 | https://modelrec.net/pricing | **没有**计价说明，不要拿它当规则来源 |

模荐接口常用字段：

- `quota_type = 0`：按 token 计费，积分在 `suidian_input_per_1m` / `suidian_output_per_1m`。
- `quota_type = 1`：按次 / 张 / 秒计费，积分在 `suidian_unit_price`（`model_price` / `official_unit_price_usd` 为美元口径）。
- `billing_mode`、阶梯表达式等字段：已配置分档的模型会在这里体现（例：`qwen3.7-flash-2026-07-15` 为 `tiered_expr`）。

### 2.2 厂商官方价目页（一手来源）

| 厂商 | 官方价目页 | 注意 |
| --- | --- | --- |
| 阿里巴巴 | https://help.aliyun.com/zh/model-studio/model-pricing | 阿里云百炼「模型调用价格」；默认华北 2 北京；注意阶梯、Batch、缓存 |
| 智谱 | https://docs.bigmodel.cn/cn/guide/start/pricing | 开放平台文档「API 定价」；部分按输入长度分档；Vidu / CogVideo 按次或按秒 |
| MiniMax | https://platform.minimax.cn/docs/pricing/overview | **只用国内站**，不用海外美元页 https://platform.minimax.io/docs/pricing/overview |
| DeepSeek | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | 有高峰 / 空闲两套价；目录对齐空闲时段，高峰另注 |
| 字节跳动 / Seedream | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh | 火山方舟「模型价格」；Seedance / Seedream 分档多 |

第三方聚合（Wafer、OpenRouter 等）**只能作对照，不能当唯一依据**。

### 2.3 记录要素

每个官方价都要记下：**币种、单位、档位条件、抓取时间（Asia/Shanghai）、页面 URL**，并在 `snapshots/YYYY-MM-DD/FETCH-META.txt` 里写清抓取窗口、HTTP 状态、与昨日是否一致。

## 3. 抓取

1. 拉取模荐接口 JSON → `snapshots/YYYY-MM-DD/mojian-pricing.json`。记录 `pricing_version` 和上架模型数。
2. 抓取上表各官方价目页 → `snapshots/YYYY-MM-DD/<vendor>-pricing.html`，用 `snapshots/h2t.py` 转成 `.txt` 摘录（去脚本、表格按行保留）。
3. 可参考 `snapshots/fetch-2026-12-08.sh`（curl 一次性抓取模荐接口 + 5 家官方页；复制后把日期目录改成当天）。
4. 官方页若是 JS 壳、curl 正文不全（火山方舟曾出现），换文档备用地址或用浏览器打开核对，并在 `FETCH-META.txt` 注明。
5. 不登录任何厂商后台或模荐后台；只读公开页面。

## 4. 换算口径（固定，不用实时汇率）

- ¥1 = 20 积分；$1 = 140 积分（固定 1:7）。
- **积分优先**：官方人民币原价 × 20。
- 只有官方美元时：积分 = 美元 × 140；隐含人民币 = 美元 × 7。
- **分别核对**模荐「积分列」和展示用「Official $」列。展示美元已四舍五入，**禁止反推官方价**；也禁止用「3,571 Token/积分」反推。
- 折扣 / 活动价只标注，不覆盖目录原价（例：qwen3.7-plus 限时 8 折、MiniMax-M3 永久五折）。
- 峰谷价、阶梯价、缓存价、按张 / 秒 / 次计费**必须分项写清**，不能压成一个数。

## 5. 分类

**顺序：先对齐单位和档位，再比数字。**

| # | 分类 | 判定 | 处理 |
| --- | --- | --- | --- |
| 1 | **建议改价（差异）** | 单位、档位、官方人民币都已确认，且数字不同 | 唯一可进「可粘贴更新清单」的类 |
| 2 | **完全一致** | 积分 = 官方人民币 × 20 | 放备查，抽查即可 |
| 3 | **仅展示四舍五入** | 积分精确一致，或只有可写清的展示舍入差 | 放备查；不要当涨跌价改 |
| 4 | **单位或档位未对齐** | 官方多档 / 按秒 / 按分辨率，模荐单点 | 归「不可直接改价」，禁止给单一建议积分 |
| 5 | **待确认** | 找不到一手来源，或对应关系 / 计费口径不清 | 禁止猜映射 |
| 6 | **公开价目未见 / 在架但官方已改路由** | 公开页找不到，或官方声明旧名已路由到新模型 | 公开页未见**不得写成已确认下线**；改路由的建议保留别名并标注路由 |
| 7 | **官方已上新、模荐未上架** | 已对照厂商的官方页有、模荐没有 | 只列与在架产品线对应的主力新模型 |

日报模块对应：

- 「不可直接改价」= 第 4 类。
- 「待确认」= 第 5 类 + 公开价目未见。
- 「备查」= 第 3 类 + 第 2 类。

## 6. 相对昨日 diff

- 模荐接口：对比上架模型增减、`pricing_version`、各模型积分 / 计费方式变化（例：2026-12-08 `deepseek-v4-flash1` 从接口消失，上架 113 → 112；`doubao-seedance-2-0-260128` 由分档改为单点 920/920）。
- 官方页：对比 `.txt` 摘录（参考 `snapshots/diffpages.sh`、`snapshots/sdiff.py`），找出官方新增章节或改价（例：阿里云百炼新增「HappyWan-视频生成」）。
- 分类变化写进完整对账报告「相对昨日变化」一节。

## 7. 日报产物

写入 `reports/`，按日期命名：

| 产物 | 命名 | 内容 |
| --- | --- | --- |
| HTML 日报 | `reports/YYYY-MM-DD-daily-report.html` | 由 `templates/daily-report.html` 填充；日式极简、间距较松；一打开先看「建议改价」 |
| 完整对账 | `reports/YYYY-MM-DD-reconciliation.md` | 全部分类明细、相对昨日变化、抓取完整度、红线回执 |
| 建议同步清单 | `reports/YYYY-MM-DD-suggested-sync.md` | A 可建议改价 / B 不可直接改价 / C 明确不做的事 |

HTML 日报模块顺序：

1. 怎么用
2. **建议改价**（第一屏）
3. 不可直接改价
4. 待确认
5. 已改路由
6. 官方已上新、模荐未上架
7. 备查（仅展示四舍五入、完全一致）

要求：

- 每份产物都标明「待人审、尚未生效」。
- **即使建议改价 0 条也照常交付**，并写明「今日无建议改价」。
- 把 HTML 日报 + 短摘要发给负责人（由主对话交付；本流程不自行外发）。

### 触发方式

日报由 **Grok Bot routine** 触发，每天（含周末）约上海时间上午 8:30（最早可到 8:00）。本仓库**不自建** cron / 定时任务。

## 8. 阶梯 / 分档排查（按需）

当负责人怀疑「模荐只取了基础档」时：

1. 从当日「单位或档位未对齐」里拆出子类：
   - 输入长度阶梯（含输出长度档）
   - 图片分辨率 / 像素分档
   - 按秒 / 按视频多档
   - 峰谷价
   - 缓存价
2. 每条写：
   - 官网各档完整价格（人民币原价 + 档位条件）
   - 应算积分（各档 × 20）
   - 模荐现积分、对齐了哪一档
   - 缺了哪些档
   - 官方来源完整 URL
   - 抓取依据（快照路径）
3. 特例单独点出：接口已配阶梯只是列表显示基础档的样板、折扣与多档并存、对齐的是非最低档等。
4. 官方只有一档价、只是计费单位不一致的，放备查，不计入排查条数。
5. 产出 `reports/YYYY-MM-DD-tiered-pricing-optimize.md`（样例：`reports/2026-12-08-tiered-pricing-optimize.md`，42 条，其中长度阶梯 25 条）。
6. 负责人点名哪几条先优化后，才按那几条出可粘贴配置；仍需人审。

## 9. 人审

1. 负责人回复「可以同步」之前，所有建议都标「待人审、尚未生效」。
2. 人审通过后，**只交可粘贴的更新清单**（仅含第 1 类「建议改价」）。
3. 实际改价由负责人或后台负责人员操作；本流程不登录后台改价。

## 10. 红线

- 不编造官方价；找不到一手来源就标「待确认」。
- 第三方聚合只能作对照，不能当唯一依据。
- 不用实时汇率。
- 折扣 / 活动价单独标注，不直接覆盖目录原价。
- 峰谷、阶梯、缓存、按张 / 秒 / 次分项写清，不能压成一个数。
- 不登录后台改价、不发布公告、不产生费用。
- 未经 Mateo 人审「可以同步」，不把建议写成已生效的官网价格。
- 不擅自建定时任务。
- 不和模荐内容团队、商业化运营战略官混岗。

## 11. 仓库内可复用脚本

| 脚本 | 用途 | 备注 |
| --- | --- | --- |
| `scripts/precision_audit_v2.py` | 2026-12-07 精核：接口与官方价对照 | 路径写死 2026-12-07，复用需改日期 |
| `snapshots/fetch-2026-12-08.sh` | 一次性抓取模荐接口 + 5 家官方页 | 路径写死 2026-12-08，复用需改日期 |
| `snapshots/h2t.py` | HTML → 文本摘录 | `python3 snapshots/h2t.py in.html out.txt` |
| `snapshots/diffpages.sh`、`snapshots/sdiff.py`、`snapshots/ctx*.py`、`snapshots/volcids.py` | 官方页摘录 diff / 上下文查找辅助 | 临时辅助脚本 |
| `snapshots/classify_2026_12_08.py`、`snapshots/build_report_2026_12_08.py` | 当日分类 + 生成 HTML 日报 / 对账 / 建议清单 | 按日期写死 |
| `tmp-tier/` | 阶梯排查临时文件 | 已在 `.gitignore` 中忽略，不入库 |
