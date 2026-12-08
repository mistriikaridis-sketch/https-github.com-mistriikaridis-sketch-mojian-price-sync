# 建议同步清单 v2（待人审，尚未生效）

> 依据：`2026-12-07-reconciliation-v2.md` + `2026-12-07-precision-audit.md`。生成：2026-12-07 11:21 Asia/Shanghai。

> **只含「单位+档位+官方人民币」均已确认的差异。** 其余一律「不可直接改价」。


## A. 可建议改价（单位与档位已对齐）

| 模型 | 厂商 | 模荐现积分(in/out) | 建议积分(in/out) | 官方人民币原价 | 单位/档位 | 换算 | 来源 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| deepseek-v4-flash1 | 〈缺失〉→建议 DeepSeek | 20/20 | 20/80 | 1.0/4.0 | 元/百万tokens · 空闲时段 | 人民币×20 | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | 补 vendor_name；completion_ratio 现为1，Flash 应为4；第一版差额误写0.0，实为输出−60 |

### 可粘贴更新块（仅建议，待 Mateo 点头）

```
# PENDING HUMAN REVIEW — NOT LIVE
deepseek-v4-flash1	vendor=DeepSeek	set_pts_in=20	set_pts_out=80	official_cny=1.0/4.0	unit=元/百万tokens	tier=空闲	fix=https://api-docs.deepseek.com/zh-cn/quick_start/pricing/	note=fix_vendor;fix_completion_ratio_to_4
```


## B. 不可直接改价（单位/档位未对齐，或仅四舍五入，或待确认）


### B1. 第一版误放进「可改价」、本版撤回

| 模型 | 撤回原因 | 观察（非建议价） |
| --- | --- | --- |
| wan2.6-i2v | 官方元/秒多分档；模荐单点 | 现价≈有声1080P每秒，不是720P |
| wan2.6-i2v-flash | 同上；且0.35元对不上任何档 | — |
| wan2.5-i2v-preview | 同上 | 现价≈有声1080P每秒，不是480P |
| wan2.2-i2v-plus | 同上；0.7元可解释为1080P/秒或480P×5秒 | 禁止压成2.8 |
| wan2.2-i2v-flash | 同上 | 现价≈无声1080P每秒 |
| doubao-seedance-2-0-260128 | 主单位元/M token；5秒价仅为估算；pricing_kind=text 疑误 | 280≈14元，不等于示例档 |

### B2. 仅展示四舍五入（不要当涨跌价改）

- **CogVideoX-2**：模荐 9.94/— vs 应 10/— — 应 10.0/None（CNY 0.5/None×20）；模荐 9.94/None；model_price=0.071 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **CogVideoX-3**：模荐 20/— vs 应 20/— — 应 20.0/None（CNY 1.0/None×20）；模荐 19.9999996/None；model_price=0.14285714 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **CogView-4**：模荐 1.2/— vs 应 1.2/— — 应 1.2/None（CNY 0.06/None×20）；模荐 1.2000001999999999/None；model_price=0.00857143 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **GLM-Image**：模荐 2/— vs 应 2/— — 应 2.0/None（CNY 0.1/None×20）；模荐 1.9999994/None；model_price=0.01428571 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **Vidu2-Image**：模荐 25.06/— vs 应 25/— — 应 25.0/None（CNY 1.25/None×20）；模荐 25.06/None；model_price=0.179 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **Vidu2-Reference**：模荐 49.98/— vs 应 50/— — 应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **Vidu2-Start-End**：模荐 25.06/— vs 应 25/— — 应 25.0/None（CNY 1.25/None×20）；模荐 25.06/None；model_price=0.179 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **ViduQ1-Image**：模荐 49.98/— vs 应 50/— — 应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **ViduQ1-Start-End**：模荐 49.98/— vs 应 50/— — 应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **ViduQ1-Text**：模荐 49.98/— vs 应 50/— — 应 50.0/None（CNY 2.5/None×20）；模荐 49.98/None；model_price=0.357 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **qwen-image-2.0**：模荐 4.004/— vs 应 4/— — 应 4.0/None（CNY 0.2/None×20）；模荐 4.0040000000000004/None；model_price=0.0286 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **qwen-image-2.0-pro**：模荐 9.996/— vs 应 10/— — 应 10.0/None（CNY 0.5/None×20）；模荐 9.996/None；model_price=0.0714 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **qwen-image-2.1-pro**：模荐 5/— vs 应 5/— — 应 5.0/None（CNY 0.25/None×20）；模荐 5.000000600000001/None；model_price=0.03571429 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **qwen-image-2.1-turbo**：模荐 2/— vs 应 2/— — 应 2.0/None（CNY 0.1/None×20）；模荐 1.9999994/None；model_price=0.01428571 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **qwen-image-3.0**：模荐 3.6/— vs 应 3.6/— — 应 3.5999999999999996/None（CNY 0.18/None×20）；模荐 3.6000006/None；model_price=0.02571429 completion_ratio=0；差额可归因于美元中间列/浮点截断
- **qwen-image-3.0-pro**：模荐 5/— vs 应 5/— — 应 5.0/None（CNY 0.25/None×20）；模荐 5.000000600000001/None；model_price=0.03571429 completion_ratio=0；差额可归因于美元中间列/浮点截断

### B3. 单位或档位未对齐（官方多档/按秒，模荐单点）

- **MiniMax-H3**（MiniMax）：模荐 16/— — 官方分 2K/768P 等多档+输入素材费；模荐单点。数字接近 2K 档。
- **MiniMax-Hailuo-2.3**（MiniMax）：模荐 70/— — 模荐单点70积分=3.5元，仅对齐 1080P 6s 一档
- **MiniMax-M3**（MiniMax）：模荐 42/168 — 数字对齐所引档「历史accordion · ≤512k 永久五折后」：2.1/8.4→42.0/168.0；但官方另有档位未在模荐展开。>512k 五折后 4.20/16.80；优先档×1.5
- **doubao-seedream-5-0-pro-260628**（Wafer）：模荐 11.9/— — 模荐 11.9 vs 应 12（0.60×20）。差 0.1 来自 model_price=0.085 截断（0.60/7≈0.085714→×140=12）。且官方多像素/场景档，模荐单点。
- **doubao-seedance-2-0-260128**（字节跳动）：模荐 280/— — 官方按 token 计费；5秒示例价仅估算。模荐单点280积分≈14元，未精确落在任一5秒示例档；pricing_kind=text 疑误
- **GLM-4.5-Air**（智谱）：模荐 16/120 — 数字对齐所引档「输入[0,32K)·输出≥0.2K（历史accordion）」：0.8/6→16.0/120；但官方另有档位未在模荐展开。另有同输入输出[0,0.2K) 出2；输入[32K,128K) 1.2/8
- **GLM-4.5V**（智谱）：模荐 40/120 — 数字对齐所引档「输入[0,32K)」：2/6→40/120；但官方另有档位未在模荐展开。[32K,64K) 4/12
- **GLM-4.6V**（智谱）：模荐 20/60 — 数字对齐所引档「输入[0,32K)」：1/3→20/60；但官方另有档位未在模荐展开。[32K,128K) 2/6
- **GLM-4.6V-FlashX**（智谱）：模荐 3/30 — 数字对齐所引档「输入[0,32K)」：0.15/1.5→3.0/30.0；但官方另有档位未在模荐展开。[32K,128K) 0.3/3
- **GLM-4.7**（智谱）：模荐 40/160 — 数字对齐所引档「输入[0,32K)·输出[0,0.2K)」：2/8→40/160；但官方另有档位未在模荐展开。同输入出≥0.2K 为 3/14；输入[32K,200K) 4/16
- **GLM-5**（智谱）：模荐 80/360 — 数字对齐所引档「输入[0,32K)」：4/18→80/360；但官方另有档位未在模荐展开。≥32K 为 6/22
- **GLM-5-Turbo**（智谱）：模荐 100/440 — 数字对齐所引档「输入[0,32K)」：5/22→100/440；但官方另有档位未在模荐展开。≥32K 为 7/26
- **GLM-5.1**（智谱）：模荐 120/480 — 数字对齐所引档「输入[0,32K)」：6/24→120/480；但官方另有档位未在模荐展开。≥32K 为 8/28
- **GLM-5V-Turbo**（智谱）：模荐 100/440 — 数字对齐所引档「输入[0,32K)」：5/22→100/440；但官方另有档位未在模荐展开。≥32K 为 7/26
- **happyhorse-1.0-video-edit**（阿里巴巴）：模荐 18/— — 输入和输出均按视频秒数计费
- **happyhorse-1.1-i2v**（阿里巴巴）：模荐 9/— — 输出按成功生成视频秒数；分分辨率
- **happyhorse-1.1-r2v**（阿里巴巴）：模荐 9/— — 输出按成功生成视频秒数；分分辨率
- **happyhorse-1.1-t2v**（阿里巴巴）：模荐 9/— — 输出按成功生成视频秒数；分分辨率
- **qwen-plus**（阿里巴巴）：模荐 16/40 — 数字对齐所引档「0<Token≤128K · 输出列取非思维链价2」：0.8/2→16.0/40；但官方另有档位未在模荐展开。同档思维链+回答为8；更高阶梯 128K-256K 输入2.4/出20/思维链24；256K-1M 4.8/48/64
- **qwen3.5-plus**（阿里巴巴）：模荐 16/96 — 数字对齐所引档「0<Token≤128K」：0.8/4.8→16.0/96.0；但官方另有档位未在模荐展开。另有 128K-256K 2/12；256K-1M 4/24
- **wan2.2-i2v-flash**（阿里巴巴）：模荐 9.66/— — 输入不计费，输出按成功生成的视频秒数计费
- **wan2.2-i2v-plus**（阿里巴巴）：模荐 14/— — 输入不计费，输出按成功生成的视频秒数计费
- **wan2.5-i2v-preview**（阿里巴巴）：模荐 20.02/— — 输入不计费，输出按成功生成的视频秒数计费
- **wan2.6-i2v**（阿里巴巴）：模荐 20.02/— — 输入不计费，输出按成功生成的视频秒数计费
- **wan2.6-i2v-flash**（阿里巴巴）：模荐 7/— — 输入不计费，输出按成功生成的视频秒数计费；分有声/无声与分辨率
- **wan3.0-video**（阿里巴巴）：模荐 6/— — 输入视频和输出视频均按视频秒数计费；计费时长=输入+输出
- **wan3.0-video-prime**（阿里巴巴）：模荐 9/— — 输入视频和输出视频均按视频秒数计费；计费时长=输入+输出
- **wanx2.1-i2v-plus**（阿里巴巴）：模荐 14/— — 输入不计费，输出按成功生成的视频秒数计费
- **wanx2.1-i2v-turbo**（阿里巴巴）：模荐 4.76/— — 输入不计费，输出按成功生成的视频秒数计费

### B4. 待确认 / 公开价目未见

- **GLM-4.5**（智谱）：现行 zhipu-pricing.md 未列出 GLM-4.5（有 GLM-4.5-Air / GLM-4.5V）。不得写成已确认下线。
- **MiniMax-M2**（MiniMax）：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- **MiniMax-M2.1**（MiniMax）：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- **MiniMax-M2.1-highspeed**（MiniMax）：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- **MiniMax-M2.5**（MiniMax）：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- **MiniMax-M2.5-highspeed**（MiniMax）：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- **MiniMax-M2.7**（MiniMax）：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- **MiniMax-M2.7-highspeed**（MiniMax）：国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。
- **deepseek-v4-flash-0731**（DeepSeek）：公开价目脚注未列出该 ID（仅列 deepseek-v4-flash / deepseek-v4-flash-vision-exp）。模荐价与 Flash 空闲价一致，但不能据此确认官方路由。
- **speech-2.8-turbo**（阿里巴巴）：官方单位已明确为每万字符2元。模荐 qt=1 单点≈40积分=2元，与「每万字符」数字一致，但公开接口无法确认实际是否按字符数累加计费。

### B5. 已改路由（有原文）：保留别名但标注路由，不改价数字

- **DeepSeek-V4-Flash-Vision-Exp**：价已与 Flash 空闲对齐；同上脚注(1)，原文列出 deepseek-v4-flash-vision-exp。
- **deepseek-v4-flash**：价已与 Flash 空闲对齐；脚注(1)：旧模型名 deepseek-v4-flash、deepseek-v4-flash-vision-exp 仍可调用，但对应模型已下线，请求由 DeepSeek-V4.1-Flash-1017 提供服务，并按 Flash 价格计费。

## C. 数据质量（非改价）

| 项 | 建议 |
| --- | --- |
| deepseek-v4-flash1 | 补 vendor；修正输出积分/completion_ratio；或与 flash 条目去重 |
| doubao-seedance-2-0-260128 | pricing_kind 现为 text，应改为视频类；价按官方 token/分辨率分项，不要单点280 |
| 阿里视频 wan*/happyhorse*/wan3.0* | 产品需先定：模荐单点代表「每秒某默认档」还是「固定秒数包」；定前不改价 |
| speech-2.8-turbo | 确认 qt=1 是否按万字符累加；与 MiniMax speech-2.8-hd 的百万字符刻度展示方式统一 |

## D. 明确不做的事

- 不把四舍五入差（如 11.9→12、9.94→10）当成必须改价

- 不把「公开价目未见」写成「已下线」

- 不登录后台、不改生产、不发公告
