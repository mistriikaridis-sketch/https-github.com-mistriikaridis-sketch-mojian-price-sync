# 模荐经纬计价页：前端与公开接口摘录（浏览器通读前）

抓取：2026-12-07 16:12–16:16 Asia/Shanghai
页面 URL：https://modelrec.net/pricing （路由另有 /price_list、/pricing/、/price_list/、/pricing/$modelId/）
结构化数据：https://modelrec.net/api/pricing （pricing_version 仍为 a42d372ccf0b5dd13ecf71203521f9d2，113 模型）
站点配置：https://modelrec.net/api/status
前端文案来源：/static/js/index.e5d3239961.js 中 priceList.* 文案（与 Mateo 提供的计价说明模板一致）

页面本身是脚本渲染，WebFetch 拿不到正文。计价说明模板与 /api/status 中的汇率字段可以对上；表头、档位展示、公告区等以浏览器通读为准。

## /api/status 里与计价直接相关的字段

- system_name：模荐经纬
- custom_currency_symbol：积分
- custom_currency_exchange_rate：140（即 $1 = 140 积分）
- usd_exchange_rate：7（固定 1:7，不用实时汇率）
- payment_currency_symbol：¥
- quota_display_type：CUSTOM
- quota_per_unit：500000（即 1 美元 = 50 万 Token，对应内部锚定 $2 / 1M Token）
- display_in_currency：true
- home_model_count：113（展示文案 110+）
- home_provider_count：6
- announcements：[]（空）；announcements_enabled：true
- faq：[]
- docs_link：https://modelrec.net/docs
- price：7（含义待页面确认，勿当作第二套汇率）
- stripe_unit_price：8（支付相关，不对账使用）

由此填进页面模板（与 Mateo 原文一致）：

【计价与汇率说明】
充值：¥1 = 20 积分，$1 = 140 积分（美元按 1:7 固定汇率折算，不随波动）。
基准：内部锚定 $2/1M Token（1 美元 = 50 万 Token），推导 1 积分 = 3,571 Token 额度。
结算：模型按官方原价折算积分，积分价 = 官方原价（$/1M） × 140 结算。（会有不定期折扣，详情可关注公告）

推导核对：
- ¥1 积分 = 140 / 7 = 20
- 1 积分对应 Token 额度 = 500000 / 140 = 3571.42857…，页面写 3,571（四舍五入到个位）
- 对账仍以「官方人民币原价 × 20」或「官方美元原价 × 140」为准
- 不要用 3,571 反推官方价（会引入舍入误差，性质同展示用 Official $）
- 不定期折扣见公告；当前接口 announcements 为空，不以折扣覆盖目录原价

页面还有三条规则卡（同一套数）：充值汇率、内部基准价格、模荐经纬定价（1 积分 = {{suidian_token}} Token 额度）。

## 价目表列（按计费口径切换，文案）

筛选：供应商、类别、计费口径（「按Token」与「按张/按次」）、搜索。

Token 类：官方输入价 $/1M、输入消耗积分/1M、官方输出价 $/1M、输出消耗积分/1M。
按张：官方按张单价、积分按张单价。
按秒：官方按秒单价、积分按秒单价；另有官方输出价（按秒）、积分输出价（按秒）。
按次输入：官方输入价（按次）、积分输入价（按次）。
文本/向量输入：官方文本输入价 $/1M、积分文本输入价/1M；官方向量输入价 $/1M、积分向量输入价/1M。
按万字：官方按万字单价、积分按万字单价（与 speech-2.8-turbo 的计价单位一致：官方 2 元/万字符 → 0.28571429×140=40 积分）。

## 接口里可辅助对账、但表头不一定展开的字段

113 个模型的公开字段除原有积分/官方$外，还有：
- pricing_kind：text 71、video_generate 22、image_generate 11、image_recognize 7、speech_synthesis 2
- quota_type：0（按 Token，77 个）/ 1（按次或按张等，36 个）
- cache_ratio 36 个；create_cache_ratio 2 个（deepseek-v4-pro、deepseek-v4-flash）
- image_ratio / audio_ratio 等少量模型
- billing_mode + billing_expr 仅 2 个（后台已写阶梯，前台表列仍可能只展示基准档）：
  1. qwen3.7-flash-2026-07-15（阿里）：tiered_expr，按输入长度三档（≤32K / 32K–256K / 以上），基准档与现表 4/16 积分一致；此前归「单位或档位未对齐」，需看页面是否展示这三档。
  2. doubao-seedance-2-0-260128（字节）：tiered_expr，按 resolution 与是否有 video 分 1080p_video=28、1080p_text=46、4K_video=16、4K_text=26；model_price=2；无 official_unit / suidian_unit。对字节时必须按该表达式分项，不能压成一个数。
- doubao-seedream-5-0-pro-260628（Wafer）：quota_type=1，model_price=0.085，接口没有 suidian_unit_price（0.085×140=11.9，仅作推算，以页面展示和火山方舟官方价为准）。

分组 group_ratio：default=1、vip=1（无分组加价）。
