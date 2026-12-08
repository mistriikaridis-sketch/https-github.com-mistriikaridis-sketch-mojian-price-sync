# 字节跳动 + Wafer（Seedream）对账（官方价目页核对）

- 范围：模荐在架字节跳动 5 个 + Wafer 1 个（`doubao-seedream-5-0-pro-260628`）；pricing_version `a42d372ccf0b5dd13ecf71203521f9d2`
- 官方一手来源：[火山方舟「模型价格」](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)（与 `docs/82379/1544106` 同文）
- Seedream 能力页：https://docs.volcengine.com/docs/ark/seedream-5-0-pro?lang=zh（能力说明；价以模型价格页为准）
- Wafer 不作一手来源
- 抓取依据：今日浏览器摘录 2026-12-07 11:18–11:24 Asia/Shanghai（页内更新 2026.12.05 23:28:14）；本次 curl 复核 16:29 Asia/Shanghai
- 换算：人民币原价 × 20 = 积分；固定 ¥1=20 / $1=140
- 口径：低优/批量/缓存存储/价格示例（元/秒）只备注，不覆盖目录原价；不把建议写成已生效价格
- 模荐两页：Official $ 与定价表积分看 price_list；Seedance/Seedream 在定价表进了文本且 $0，广场分别为「动态计费」与 11.9 积分/请求——对账以接口字段 + 官方单位为准

## 汇总

| 分类 | 数量 | 说明 |
| --- | ---: | --- |
| 建议改价 | 0 | 无「单一目录价、单位档位已对齐、只差一个数」 |
| 完全一致 | 4 | 四个 Seed-2.1-pro 变体对齐常规在线推理 6/30 |
| 单位或档位未对齐 | 2 | Seedance 多档 token 价；Seedream 多像素/场景档 |
| 仅展示四舍五入 | 0 | — |

## 建议改价

无。

## 完全一致（4）

官方 Doubao-Seed-2.1-pro 常规：6.00 / 30.00 元/M token → 120 / 600 积分。价表未标注 260628 / 260915 / 0915 等版本号；四个模荐 ID 均按该官方名称对齐。缓存命中 1.20 → 24，与 `cache_ratio=0.2` 一致。低优/批量半价不改目录。

- `doubao-seed-2-1-pro-260915`：120 / 600
- `doubao-seed-2.1-pro-0915`：120 / 600
- `doubao-seed-2.1-pro`：120 / 600
- `doubao-seed-2-1-pro-260628`：120 / 600

## 单位或档位未对齐（2）

### `doubao-seedance-2-0-260128`（字节跳动）

- 模荐：`quota_type=1`，`billing_mode=tiered_expr`，`model_price=2`（无 `suidian_unit`）；`pricing_kind=text`（疑与视频不符）。定价表 $0；广场「动态计费」。
- `billing_expr` 档位（数值与官方「元/M token」同量级）：1080p 无视频入=46、有视频入=28；4K 无视频=26、有视频=16；其它分辨率 unsupported=0。
- 官方 Seedance-2.0（元/M token）：480p/720p 46/28；**1080p 51/31**；4K 26/16。
- 对照：4K 两档与官方一致；模荐「1080p」两档数字等于官方 **480p/720p**，**不等于**官方 1080p（51/31）；且未展开 480p/720p。不能压成单一积分改价。
- 官方示例中的元/个、元/秒仅为估算，不是计价单位。

### `doubao-seedream-5-0-pro-260628`（Wafer）

- 官方 Doubao-Seedream-5.0-pro：元/张；输入首张免费、第 2 张起 0.02；单图输出 P≤2.61M=0.30、P>2.61M=0.60；图层拆分 0.15/0.30。
- 模荐：`model_price=0.085`，接口无 `suidian_unit_price`；0.085×140=11.9（仅推导）；广场 11.9/请求。接近高档 0.60×20=12，差 0.1 来自美元中间列截断，且官方多档/多场景，**不建议改成一个数**。
- 定价表误进文本且 $0，对账以广场/接口按次推导 + 官方元/张为准。

## 官方已上新、模荐未上架（火山价目可见）

- Doubao-Seed-Evolving：6 / 30 元/M token → 120 / 600
- Doubao-Seed-2.1-lite：0.80 / 2.70 → 16 / 54（另有音频与多形态）
- Doubao-Seed-2.1-turbo：3.00 / 15.00 → 60 / 300
- Doubao-Seedance-2.5 / 2.5-flash：按分辨率的元/M token 多档
- Doubao-Seedance-2.0-fast / 2.0-mini
- Doubao-Seedream-5.5：输入 0.05；输出 0.13 / 0.23 / 0.52 元/张

## 与 v2 的分类变更

- 四个 Seed-2.1-pro：仍为完全一致（本次以浏览器摘录重证，不再依赖 JS 壳/1544106 纯文本底稿的不确定性表述）。
- Seedance：仍为单位或档位未对齐；补充「模荐 1080p 档数字对不上官方 1080p」的重核说明。
- Seedream：仍为单位或档位未对齐（多档优先于「仅四舍五入」）；11.9 vs 12 只作附注。

摘录：`snapshots/2026-12-07/official/volcengine-official-prices.md`；完整浏览器稿：`snapshots/2026-12-07/browser/volcengine-official-prices.md`
