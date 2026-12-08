# 建议同步清单（待人审，尚未生效）

> 仅含**差异**项与必须处理的数据质量/下线路由项。人审通过前不得写成已生效官网价。
> 生成时间：2026-12-07 11:00–11:04 Asia/Shanghai；依据对账报告 `reports/2026-12-07-reconciliation.md`。

## A. 建议改价 / 改计量单位（差异）

| 模型 | 厂商 | 模荐现积分(in/out) | 建议积分(in/out) | 官方人民币原价 | 单位/档位 | 换算 | 来源 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wan2.6-i2v | 阿里巴巴 | 20.02/None | 12.0/None | 0.6/None | 元/秒 | 人民币×20 | https://help.aliyun.com/zh/model-studio/model-pricing | 有声720P；模荐现价20.02积分≈1.001元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档 |
| wan2.6-i2v-flash | 阿里巴巴 | 7.0/None | 6.0/None | 0.3/None | 元/秒 | 人民币×20 | https://help.aliyun.com/zh/model-studio/model-pricing | 有声720P；模荐现价7.0积分≈0.35元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档 |
| doubao-seedance-2-0-260128 | 字节跳动 | 280/None | None/None | 多档:480p:2.31;720p:4.97;1080p:12.39;4K:25.27 | 元/个(5秒) 或 元/秒 | 需先定默认档再×20 | https://www.volcengine.com/docs/82379/1544106 | 官方名 Doubao-Seedance-2.0；按5秒估算单价。模荐现价无法压成单一档。模荐 model_price=2→280积分≈14.0元，未精确落在官方5秒档（480p2.31/720p4.97/1080p12.39/4K25.27 |
| wan2.2-i2v-plus | 阿里巴巴 | 14.0/None | 2.8/None | 0.14/None | 元/秒 | 人民币×20 | https://help.aliyun.com/zh/model-studio/model-pricing | 无声480P；模荐现价14.0积分≈0.7元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档 |
| deepseek-v4-flash1 | <MISSING> | 20/20 | 20.0/80.0 | 1.0/4.0 | — | 人民币×20 | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | vendor_name 缺失；输出积分20≠官方空闲输出80；疑似 completion_ratio 配错为1。模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4 |
| wan2.2-i2v-flash | 阿里巴巴 | 9.66/None | 2.0/None | 0.1/None | 元/秒 | 人民币×20 | https://help.aliyun.com/zh/model-studio/model-pricing | 无声480P；模荐现价9.66积分≈0.483元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档 |
| wan2.5-i2v-preview | 阿里巴巴 | 20.02/None | 6.0/None | 0.3/None | 元/秒 | 人民币×20 | https://help.aliyun.com/zh/model-studio/model-pricing | 有声480P；模荐现价20.02积分≈1.001元/单位，与官方每秒价不一致，可能误用了“每秒×固定秒数”或错误分辨率档 |

## B. 建议下线或改名路由（在架但官方已改）

| 模型 | 厂商 | 建议动作 | 依据 |
| --- | --- | --- | --- |
| MiniMax-M2.7-highspeed | MiniMax | 确认是否下线；现行文本主力为 MiniMax-M4 / M3.1-Flash | 国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview |
| GLM-4.5 | 智谱 | 在智谱模型概览确认状态；价目表未列则考虑下线或改挂近代模型 | 现行 pricing.md 文本表未列出 GLM-4.5（可能已归档/下线，需浏览器在模型概览确认）；https://docs.bigmodel.cn/cn/guide/start/pricing |
| MiniMax-M2.5-highspeed | MiniMax | 确认是否下线；现行文本主力为 MiniMax-M4 / M3.1-Flash | 国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview |
| MiniMax-M2.1 | MiniMax | 确认是否下线；现行文本主力为 MiniMax-M4 / M3.1-Flash | 国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview |
| MiniMax-M2.1-highspeed | MiniMax | 确认是否下线；现行文本主力为 MiniMax-M4 / M3.1-Flash | 国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview |
| deepseek-v4-flash | DeepSeek | 保留别名但标注路由到新模型 | 模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/；https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ |
| DeepSeek-V4-Flash-Vision-Exp | DeepSeek | 保留别名但标注路由到新模型 | 模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/；https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ |
| MiniMax-M2.5 | MiniMax | 确认是否下线；现行文本主力为 MiniMax-M4 / M3.1-Flash | 国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview |
| MiniMax-M2.7 | MiniMax | 确认是否下线；现行文本主力为 MiniMax-M4 / M3.1-Flash | 国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview |
| deepseek-v4-flash-0731 | DeepSeek | 保留别名但标注路由到新模型 | 模型版本 DeepSeek-V4.1-Flash-1017；旧名 deepseek-v4-flash / deepseek-v4-flash-vision-exp 路由到此并按 Flash 价;别名/；https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ |
| MiniMax-M2 | MiniMax | 确认是否下线；现行文本主力为 MiniMax-M4 / M3.1-Flash | 国内定价概览现行语言模型仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现，疑已下线或改名。；https://platform.minimax.cn/docs/pricing/overview |

## C. 数据质量

| 项 | 建议 |
| --- | --- |
| deepseek-v4-flash1 | 补 vendor_name=DeepSeek；输出积分改为与 flash 一致 80；或直接下线该重复脏数据 |
| doubao-seedance-2-0-260128 | pricing_kind 现为 text，应改为 video；价按分辨率/秒分项，不要单点 280 积分 |
| 阿里视频若干（wan2.2/2.5/2.6） | 与官方「元/秒」不一致，核对其实现计费是按秒还是按固定时长包 |

## D. 可粘贴更新块（仅建议，待 Mateo 点头）

```
# PENDING HUMAN REVIEW — NOT LIVE
wan2.6-i2v	vendor=阿里巴巴	set_pts_in=12.0	set_pts_out=None	official_cny=0.6/None	unit=元/秒	source=https://help.aliyun.com/zh/model-studio/model-pricing
wan2.6-i2v-flash	vendor=阿里巴巴	set_pts_in=6.0	set_pts_out=None	official_cny=0.3/None	unit=元/秒	source=https://help.aliyun.com/zh/model-studio/model-pricing
doubao-seedance-2-0-260128	vendor=字节跳动	set_pts_in=None	set_pts_out=None	official_cny=None/None	unit=元/个(5秒) 或 元/秒	source=https://www.volcengine.com/docs/82379/1544106
wan2.2-i2v-plus	vendor=阿里巴巴	set_pts_in=2.8	set_pts_out=None	official_cny=0.14/None	unit=元/秒	source=https://help.aliyun.com/zh/model-studio/model-pricing
deepseek-v4-flash1	vendor=<MISSING>	set_pts_in=20.0	set_pts_out=80.0	official_cny=1.0/4.0	unit=None	source=https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
wan2.2-i2v-flash	vendor=阿里巴巴	set_pts_in=2.0	set_pts_out=None	official_cny=0.1/None	unit=元/秒	source=https://help.aliyun.com/zh/model-studio/model-pricing
wan2.5-i2v-preview	vendor=阿里巴巴	set_pts_in=6.0	set_pts_out=None	official_cny=0.3/None	unit=元/秒	source=https://help.aliyun.com/zh/model-studio/model-pricing
```
