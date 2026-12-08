---
name: mojian-price-monitor
description: 做模荐经纬与厂商官方价对账、日报或阶梯分档排查时使用：抓取接口与官方价目、按固定换算分类、产出待人审 HTML/Markdown，不改生产价。
---

# 模荐价格监控与对账

用于日常监控、全量对账、分厂商精核、阶梯/分档排查。产出建议清单，不自动改生产价。

## 开工必读

1. 读工作区 `RUNBOOK.md` 与 `SOURCE-REGISTRY.md`（默认路径 `/workspace/mojian-price-sync/`）。
2. 以当前上架模型为准：接口 `https://modelrec.net/api/pricing`，价目页 `https://modelrec.net/price_list`（【计价与汇率说明】在 price_list 页底，不在 `/pricing` 模型广场）。
3. 按 `SOURCE-REGISTRY.md` 打开各厂商官方人民币价目页；记录币种、单位、档位、抓取时间（Asia/Shanghai）、页面 URL。

## 换算口径（固定，不用实时汇率）

- ¥1 = 20 积分；$1 = 140 积分（固定 1:7）。
- 积分优先：官方人民币原价 × 20；若只有官方美元：积分 = 美元 × 140，隐含人民币 = 美元 × 7。
- 分别核对积分列与展示用 Official $；展示美元已四舍五入，禁止反推官方价；禁止用「3,571 Token/积分」反推。
- 折扣/活动价只标注，不覆盖目录原价。峰谷、阶梯、缓存、按张/秒/次必须分项写清，不能压成一个数。

## 在售厂商与一手来源

默认只对照：阿里巴巴、智谱、MiniMax、DeepSeek、字节跳动；Wafer 名下 Seedream 以火山方舟为官方价。未上架厂商未经点名不扩范围。第三方聚合只能作对照，不能当唯一依据。

| 厂商 | 官方价目 |
| --- | --- |
| 阿里巴巴 | https://help.aliyun.com/zh/model-studio/model-pricing （默认华北 2 北京；注意阶梯、Batch、缓存） |
| 智谱 | https://docs.bigmodel.cn/cn/guide/start/pricing |
| MiniMax | https://platform.minimax.cn/docs/pricing/overview （只用国内站，不用海外美元页） |
| DeepSeek | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ （目录对齐空闲时段，高峰另注） |
| 字节 / Seedream | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh |

## 分类（先对齐单位和档位，再比数字）

1. **建议改价（差异）**：单位、档位、官方人民币都已确认，且数字不同 → 才可进可粘贴更新清单。
2. **完全一致**：积分 = 官方人民币 × 20。
3. **仅展示四舍五入**：积分精确一致或只有可写清的展示舍入差；不要当涨跌价改。
4. **单位或档位未对齐**：官方多档/按秒/按分辨率，模荐单点 → 禁止给单一建议积分。
5. **待确认**：找不到一手来源或对应关系不清 → 禁止猜映射。
6. **公开价目未见 / 在架但官方已改路由**：公开页未见不得写成已确认下线。
7. **官方已上新、模荐未上架**：只列已对照厂商中与在架产品线对应的主力新模型。

## 日常监控步骤

1. 拉取模荐接口 JSON，按日期写入 `snapshots/YYYY-MM-DD/`。
2. 抓取各官方价目页；保存摘录。
3. 按分类对账；相对昨日快照做 diff。
4. 写入 `reports/`：日式极简 HTML 日报、完整对账 Markdown、建议同步清单。
5. 标明「待人审、尚未生效」。即使建议改价 0 条也照常交付。
6. 把 HTML 日报 + 短摘要发给负责人。

## 阶梯 / 分档排查

从「单位或档位未对齐」拆开长度阶梯、分辨率、按秒/视频、峰谷、缓存；每条写官网各档、应算积分、对齐档、缺档、完整 URL、抓取依据。

## 人审与红线

未经「可以同步」不得写成已生效价格。不登录后台改价、不发布、不产生费用。不编造官方价。
