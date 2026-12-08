# 模荐价格监控（mojian-price-sync）

模荐经纬（[price_list](https://modelrec.net/price_list)，结构化数据 [api/pricing](https://modelrec.net/api/pricing)）与厂商官方价目页的**对账 / 监控**资料与脚本。

产出是**建议同步清单**，交给 Mateo 人审；**不是自动改价**。未经人审「可以同步」，任何建议都标「待人审、尚未生效」，不得写成已生效的官网价格。

## 目录结构

```
.
├── README.md                          本文件
├── WORKFLOW.md                        完整工作流（开工 → 抓取 → 分类 → 日报 → 阶梯排查 → 人审）
├── RUNBOOK.md                         工作规范（职责、做法、红线）——每次开工先读
├── SOURCE-REGISTRY.md                 厂商官方价目页登记、Wafer 说明、未上架厂商
├── .cursor/skills/mojian-price-monitor/SKILL.md
│                                      价格监控 skill（与 WORKFLOW 口径一致）
├── templates/
│   └── daily-report.html              日式极简 HTML 日报模板（占位符 {{...}}）
├── scripts/
│   └── precision_audit_v2.py          2026-12-07 精核脚本
├── snapshots/
│   ├── YYYY-MM-DD/                    当日快照：模荐接口 JSON、官方页 HTML/.txt 摘录、FETCH-META.txt
│   └── *.py / *.sh                    抓取、HTML 转文本、diff、分类、生成日报的辅助脚本
├── reports/
│   ├── YYYY-MM-DD-daily-report.html   HTML 日报
│   ├── YYYY-MM-DD-reconciliation.md   完整对账
│   ├── YYYY-MM-DD-suggested-sync.md   建议同步清单
│   └── YYYY-MM-DD-tiered-pricing-optimize.md  阶梯 / 分档排查清单
└── tmp-tier/                          临时文件（.gitignore 忽略）
```

> 快照中的官方页原始 HTML（`snapshots/**/*.html`）和浏览器截图（`*.png`）体积较大，默认不入库；文本摘录（`.txt` / `.md`）、JSON、`official/` 子目录保留。

## 换算口径（固定，不用实时汇率）

- ¥1 = 20 积分；$1 = 140 积分（固定 1:7）。
- 积分优先：**官方人民币原价 × 20**；只有官方美元时，积分 = 美元 × 140，隐含人民币 = 美元 × 7。
- 分别核对积分列与展示用 Official $ 列；展示美元已四舍五入，**不能反推官方价**。
- 折扣 / 活动价只标注，不覆盖目录原价。
- 峰谷、阶梯、缓存、按张 / 秒 / 次计费必须分项写清，不能压成一个数。
- 计价规则原文见 [price_list](https://modelrec.net/price_list) 页底【计价与汇率说明】（`/pricing` 模型广场没有这段）。

## 官方价目一手来源

| 厂商 | 官方价目页 |
| --- | --- |
| 阿里巴巴 | https://help.aliyun.com/zh/model-studio/model-pricing （默认华北 2 北京） |
| 智谱 | https://docs.bigmodel.cn/cn/guide/start/pricing |
| MiniMax | https://platform.minimax.cn/docs/pricing/overview （只用国内站） |
| DeepSeek | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ （目录对齐空闲时段，高峰另注） |
| 字节跳动 / Seedream | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh |

Wafer 名下 Seedream 以火山方舟为官方价；第三方聚合只能作对照。详见 `SOURCE-REGISTRY.md`。

## 分类

1. **建议改价（差异）**：单位、档位、官方人民币都已确认，且数字不同。
2. **完全一致**：积分 = 官方人民币 × 20。
3. **仅展示四舍五入**：只有可写清的展示舍入差。
4. **单位或档位未对齐**：官方多档 / 按秒 / 按分辨率，模荐单点。
5. **待确认**：找不到一手来源或对应关系不清。
6. **公开价目未见 / 在架但官方已改路由**：公开页未见不等于已下线。
7. **官方已上新、模荐未上架**。

## 日报产物

| 产物 | 路径 |
| --- | --- |
| HTML 日报（日式极简，第一屏是「建议改价」） | `reports/YYYY-MM-DD-daily-report.html` |
| 完整对账 | `reports/YYYY-MM-DD-reconciliation.md` |
| 建议同步清单 | `reports/YYYY-MM-DD-suggested-sync.md` |
| 阶梯 / 分档排查（按需） | `reports/YYYY-MM-DD-tiered-pricing-optimize.md` |

HTML 日报模块：建议改价 → 不可直接改价 → 待确认 → 已改路由 → 官方已上新 → 备查。

## 如何跑

1. **开工**：读 `RUNBOOK.md` 与 `SOURCE-REGISTRY.md`。
2. **抓取**：拉取 https://modelrec.net/api/pricing 到 `snapshots/YYYY-MM-DD/mojian-pricing.json`；抓取各官方价目页并保存摘录（参考 `snapshots/fetch-2026-12-08.sh`、`snapshots/h2t.py`，路径按日期写死，复用时改日期）。
3. **对账**：按上面分类逐条核对，并与昨日快照 diff（参考 `snapshots/classify_2026_12_08.py`、`snapshots/build_report_2026_12_08.py`、`scripts/precision_audit_v2.py`）。
4. **出日报**：用 `templates/daily-report.html` 生成 HTML 日报，同时写完整对账和建议同步清单。
5. **交付**：HTML 日报 + 短摘要；建议改价 0 条也照常交付。

日常日报由 **Grok Bot routine** 触发，每天（含周末）约上海时间上午 8:30（最早可到 8:00）。本仓库不自建定时任务。

完整步骤见 `WORKFLOW.md`。

## 人审

- 人审回复「可以同步」之前，所有建议都是「待人审、尚未生效」。
- 人审通过后只交**可粘贴的更新清单**，并且只含「建议改价」一类。
- 本仓库不做改价操作。

## 红线

- 不编造官方价；找不到一手来源就标「待确认」。
- 第三方聚合（含 Wafer、OpenRouter 等）只能作对照，不能当唯一依据。
- 不用实时汇率。
- 折扣 / 活动价单独标注，不直接覆盖目录原价。
- 峰谷、阶梯、缓存、按张 / 秒 / 次分项写清。
- 不登录后台改价、不发布公告、不产生费用。
- 未经 Mateo 人审「可以同步」，不把建议写成已生效的官网价格。
- 未上架厂商未经 Mateo 点名不扩对照范围；不擅自建定时任务。
