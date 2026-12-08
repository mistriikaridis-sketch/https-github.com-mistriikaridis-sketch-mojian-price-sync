# 模荐经纬价格同步：厂商官方价目页登记

核对日期：2026-12-07（Asia/Shanghai）
模荐价目表：https://modelrec.net/price_list
模荐公开接口：https://modelrec.net/api/pricing（当时 113 个模型、6 家在售厂商）

一手来源以厂商官方人民币原价为准。模荐公示汇率：¥1 = 20 积分，$1 = 140 积分（固定 1:7），积分价 = 官方美元价 × 140。不要用官网页上已四舍五入的 Official $ 列反推官方价。

## 在售厂商（按当前上架数量）

| 模荐厂商名 | 上架数 | 官方价目页（已打开核对） | 备注 |
| --- | ---: | --- | --- |
| 阿里巴巴 | 56 | https://help.aliyun.com/zh/model-studio/model-pricing | 阿里云百炼帮助中心「模型调用价格」，按量原价。产品总览页：https://www.aliyun.com/product/bailian/pricing 。注意地域（默认按华北 2 北京）、阶梯计费、Batch、缓存。 |
| 智谱 | 28 | https://docs.bigmodel.cn/cn/guide/start/pricing | 开放平台文档「API 定价」。控制台价目页：https://open.bigmodel.cn/pricing 。部分模型按输入长度分档；Vidu / CogVideo 等按次或按秒，勿与 token 价混用。 |
| MiniMax | 14 | https://platform.minimax.cn/docs/pricing/overview | 国内开放平台，人民币价。海外美元页 https://platform.minimax.io/docs/pricing/overview 不要和国内价混用。视频、图片、语音计费单位不同。 |
| DeepSeek | 8 | https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ | 官方 API 文档。有高峰/空闲两套价；旧模型名可能已路由到新模型。不要用 deepseek.com/platform 当唯一依据（展示可能滞后）。 |
| 字节跳动 | 5 | https://docs.volcengine.com/docs/ark/model-pricing?lang=zh | 火山方舟「模型价格」（更新时间见文档页）。产品介绍页不是完整价表：https://www.volcengine.com/product/doubao/ |
| Wafer | 1 | 见下方说明 | 当前仅 `doubao-seedream-5-0-pro-260628`，且官网页积分为 0。该模型官方价应以火山方舟为准，不把 Wafer 当模型厂商官网。 |

### Wafer 说明

Wafer（https://app.wafer.ai/pricing ，文档 https://docs.wafer.ai/serverless/models ）是第三方 API 聚合，不是 Seedream 的模型厂商。2026-12-07 从本机访问上述链接返回 Cloudflare 拦截，未读到页面正文；链接可保留作渠道对照，但对账 Seedream 必须以火山方舟模型价格页为准。Seedream 能力说明：https://docs.volcengine.com/docs/ark/seedream-5-0-pro?lang=zh

## 系统里有、但当前价目表未上架的厂商

接口 `vendors` 中还出现：讯飞、Mistral、零一万物、即梦、NanoGPT、OpenAI、百度、Cohere、Cloudflare、xAI、Anthropic、腾讯、Jina、Moonshot、Vidu、Google、Meta。未上架前不主动扩对照范围，除非 Mateo 点名。

## 对账时必须拆开的情况

- 官方价是人民币，模荐展示列是积分和折算美元
- 缓存命中 / 缓存创建、Batch、阶梯或峰谷价、分辨率/时长档
- 限时折扣与目录原价（模荐公示写明「偶有折扣见公告」）
- 模型更名、旧 ID 路由到新模型、厂商已下线但模荐仍在架
