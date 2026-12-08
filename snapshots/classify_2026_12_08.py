# -*- coding: utf-8 -*-
import json, html, re
from collections import Counter, OrderedDict

BASE = '/workspace/mojian-price-sync'
mj = {m['model_name']: m for m in json.load(open(f'{BASE}/snapshots/2026-12-08/mojian-pricing.json'))['data']}
mj_prev = {m['model_name']: m for m in json.load(open(f'{BASE}/snapshots/2026-12-07/mojian-pricing-1630.json'))['data']}
TOPVER = json.load(open(f'{BASE}/snapshots/2026-12-08/mojian-pricing.json'))['pricing_version']

URL = {
 '阿里巴巴': 'https://help.aliyun.com/zh/model-studio/model-pricing',
 '智谱': 'https://docs.bigmodel.cn/cn/guide/start/pricing',
 'MiniMax': 'https://platform.minimax.cn/docs/pricing/overview',
 'DeepSeek': 'https://api-docs.deepseek.com/zh-cn/quick_start/pricing/',
 '字节跳动': 'https://docs.volcengine.com/docs/ark/model-pricing?lang=zh',
 'Wafer': 'https://docs.volcengine.com/docs/ark/model-pricing?lang=zh',
}
def short(u): return re.sub(r'^https://(www\.)?', '', u)

def fmt(x):
    if x is None: return '—'
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9: return str(int(round(x)))
        s = ('%.4f' % x).rstrip('0').rstrip('.')
        return s
    return str(x)

def mj_pts(n):
    m = mj[n]
    if m.get('quota_type') == 0:
        return f"{fmt(m.get('suidian_input_per_1m'))} / {fmt(m.get('suidian_output_per_1m'))}"
    u = m.get('suidian_unit_price')
    if u is None:
        return f"{fmt(round(m.get('model_price', 0) * 140, 4))} / —（由 model_price×140 推导）"
    return f"{fmt(u)} / —"

# ---------- 分类（沿用 2026-12-07 下午分厂商精核定稿口径） ----------
EXACT = OrderedDict()
EXACT.update({
 'qwen-max': ('2.4', '9.6', '元/百万Token', '华北2北京·无阶梯'),
 'qwen-long': ('0.5', '2', '元/百万Token', '华北2北京·目录原价'),
 'qwen-doc-turbo': ('0.6', '1', '元/百万Token', '华北2北京·目录原价'),
 'qwen-mt-plus': ('1.8', '5.4', '元/百万Token', '华北2北京·目录原价'),
 'qwen-mt-flash': ('0.7', '1.95', '元/百万Token', '华北2北京·目录原价'),
 'qwen-mt-lite': ('0.6', '1.6', '元/百万Token', '华北2北京·目录原价'),
 'qwen-vl-ocr': ('0.3', '0.5', '元/百万Token', '华北2北京·目录原价'),
 'qwen3.5-ocr': ('0.5', '2', '元/百万Token', '华北2北京·目录原价'),
 'qwen3.6-27b': ('3', '18', '元/百万Token', '华北2北京·目录原价·页内只列 0–256K 一档'),
 'qwen3.6-35b-a3b': ('1.8', '10.8', '元/百万Token', '华北2北京·目录原价·页内只列 0–256K 一档'),
 'qwen3.7-max': ('12', '36', '元/百万Token', '华北2北京·目录原价·0–1M 一档'),
 'qwen3.7-text-embedding': ('0.5', '—', '元/百万Token', '华北2北京·输出不计费'),
 'qwen3.7-text-embedding-flash': ('0.125', '—', '元/百万Token', '华北2北京·输出不计费'),
 'qwen3.7-text-rerank': ('0.5', '—', '元/百万Token', '文本输入·输出不计费'),
 'qwen3.8-2.4t-a95b': ('240/20', '', '', ''),
})
EXACT['qwen3.8-2.4t-a95b'] = ('12', '36', '元/百万Token', '华北2北京·目录原价·0–1M 一档')
EXACT.update({
 'qwen3.8-27b': ('3', '12', '元/百万Token', '华北2北京·目录原价'),
 'qwen3.8-flash': ('0.8', '2.7', '元/百万Token', '华北2北京·目录原价'),
 'qwen3.8-max': ('12', '36', '元/百万Token', '华北2北京·目录原价'),
 'qwen3.8-omni-flash': ('0.8', '2.7', '元/百万Token', '中国内地档·另有缓存命中输入 0.1，不改目录原价'),
 'tongyi-xiaomi-analysis-flash': ('0.2', '0.4', '元/百万Token', '华北2北京·目录原价'),
 'tongyi-xiaomi-analysis-pro': ('1.0', '2.7', '元/百万Token', '华北2北京·目录原价'),
 # 智谱 15
 'GLM-5.3': ('8', '28', '元/百万Tokens', '单档·缓存命中 2'),
 'GLM-5.3-Flash': ('0.8', '2.8', '元/百万Tokens', '单档·缓存命中 0.23'),
 'GLM-5.3-FlashX': ('2', '7', '元/百万Tokens', '单档·缓存命中 0.57'),
 'GLM-5.2': ('8', '28', '元/百万Tokens', '单档·缓存命中 2'),
 'GLM-4.7-FlashX': ('0.5', '3', '元/百万Tokens', '200K·缓存命中 0.1'),
 'GLM-4-Plus': ('5', '5', '元/百万Tokens', '128K·缓存命中 2.5'),
 'CodeGeeX-4': ('0.1', '—', '元/百万Tokens', '单档'),
 'Embedding-3': ('0.5', '—', '元/百万Tokens', '单档·Batch 0.25 不覆盖目录价'),
 'GLM-Image': ('0.1', '—', '元/次', '多分辨率'),
 'CogVideoX-3': ('1', '—', '元/次', '多分辨率'),
 'CogView-4': ('0.06', '—', '元/次', '多分辨率·Batch 0.03 不覆盖目录价'),
 'ViduQ1-Text': ('2.5', '—', '元/次', '1080p'),
 'ViduQ1-Image': ('2.5', '—', '元/次', '1080p 图生视频'),
 'ViduQ1-Start-End': ('2.5', '—', '元/次', '1080p'),
 'Vidu2-Reference': ('2.5', '—', '元/次', '720p'),
 # MiniMax 4
 'MiniMax-M3.1-Flash': ('1', '4', '元/百万 tokens', '现行·缓存读取 0.10'),
 'image-01': ('0.025', '—', '元/张', '现行'),
 'image-01-live': ('0.025', '—', '元/张', '现行'),
 'speech-2.8-hd': ('3.5', '—', '元/万字符', '现行 TTS·模荐按「百万字符」刻度：3.5×100=350 元/百万字符→7000 积分'),
 # DeepSeek 5
 'deepseek-flash': ('1', '4', '元/百万tokens', '空闲时段·缓存未命中输入/输出；高峰 2/8；缓存命中空闲 0.02'),
 'DeepSeek-V4.1-Flash': ('1', '4', '元/百万tokens', '空闲时段·缓存未命中输入/输出；高峰 2/8；缓存命中空闲 0.02'),
 'deepseek-v4.1-flash-1017': ('1', '4', '元/百万tokens', '空闲时段·缓存未命中输入/输出；高峰 2/8；缓存命中空闲 0.02'),
 'deepseek-v4-pro': ('4.5', '13.5', '元/百万tokens', '空闲时段·缓存未命中输入/输出；高峰 9.0/27.0；缓存命中空闲 0.15'),
 'deepseek-v4-pro-0813': ('4.5', '13.5', '元/百万tokens', '空闲时段·缓存未命中输入/输出；高峰 9.0/27.0；缓存命中空闲 0.15'),
 # 字节 4
 'doubao-seed-2-1-pro-260628': ('6', '30', '元/M token', '常规在线推理·价表未标注版本号'),
 'doubao-seed-2-1-pro-260915': ('6', '30', '元/M token', '常规在线推理·价表未标注版本号'),
 'doubao-seed-2.1-pro': ('6', '30', '元/M token', '常规在线推理·价表未标注版本号'),
 'doubao-seed-2.1-pro-0915': ('6', '30', '元/M token', '常规在线推理·价表未标注版本号'),
})

ROUND = OrderedDict({
 'qwen-image-2.0': ('0.2', '—', '元/张', '华北2北京·仅输出', '4', '4.004'),
 'qwen-image-2.0-pro': ('0.5', '—', '元/张', '华北2北京·仅输出', '10', '9.996'),
 'qwen-image-2.1-pro': ('0.25', '—', '元/张', '华北2北京·仅输出', '5', '5.0000006'),
 'qwen-image-2.1-turbo': ('0.1', '—', '元/张', '华北2北京·仅输出', '2', '1.9999994'),
 'CogVideoX-2': ('0.5', '—', '元/次', '多分辨率', '10', '9.94'),
 'Vidu2-Image': ('1.25', '—', '元/次', '720p', '25', '25.06'),
 'Vidu2-Start-End': ('1.25', '—', '元/次', '720p', '25', '25.06'),
})

HOLD = OrderedDict()
def hold(n, off, unit, tiers, note, exp='— / —'):
    HOLD[n] = (off, unit, tiers, note, exp)
# 阿里 文本多档 15
hold('qwen-plus', '0.8 / 2', '元/百万Token', '0<Token≤128K·输出取非思维链价 2', '另有同档思维链+回答 8；128K–256K 2.4/20/24；256K–1M 4.8/48/64', '16 / 40')
hold('qwen3.5-plus', '0.8 / 4.8', '元/百万Token', '0<Token≤128K', '另有 128K–256K 2/12；256K–1M 4/24', '16 / 96')
hold('qwen-flash', '0.15 / 1.5', '元/百万Token', '0<Token≤128K', '另有 128K–256K 0.6/6；256K–1M 1.2/12', '3 / 30')
hold('qwen3-coder-flash', '1 / 4', '元/百万Token', '0<Token≤32K', '另有 32K–128K 1.5/6；128K–256K 2.5/10；256K–1M 5/25', '20 / 80')
hold('qwen3-vl-plus', '1 / 10', '元/百万Token', '0<Token≤32K', '另有 32K–128K 1.5/15；128K–256K 3/30', '20 / 200')
hold('qwen3.5-397b-a17b', '1.2 / 7.2', '元/百万Token', '0<Token≤128K', '另有 128K–256K 3/18', '24 / 144')
hold('qwen3.5-122b-a10b', '0.8 / 6.4', '元/百万Token', '0<Token≤128K', '另有 128K–256K 2/16', '16 / 128')
hold('qwen3.5-27b', '0.6 / 4.8', '元/百万Token', '0<Token≤128K', '另有 128K–256K 1.8/14.4', '12 / 96')
hold('qwen3.5-35b-a3b', '0.4 / 3.2', '元/百万Token', '0<Token≤128K', '另有 128K–256K 1.6/12.8', '8 / 64')
hold('qwen3.5-flash', '0.2 / 2', '元/百万Token', '0<Token≤128K', '另有 128K–256K 0.8/8；256K–1M 1.2/12', '4 / 40')
hold('qwen3.6-flash', '1.2 / 7.2', '元/百万Token', '0<Token≤256K', '另有 256K–1M 4.8/28.8', '24 / 144')
hold('qwen3.6-plus', '2 / 12', '元/百万Token', '0<Token≤256K', '另有 256K–1M 8/48', '40 / 240')
hold('qwen3.7-flash', '0.2 / 0.8', '元/百万Token', '0<Token≤32K', '另有 32K–256K 0.6/2.4；256K–1M 1.2/4.8', '4 / 16')
hold('qwen3.7-flash-2026-07-15', '0.2 / 0.8', '元/百万Token', '0<Token≤32K', '另有 32K–256K 0.6/2.4；256K–1M 1.2/4.8', '4 / 16')
hold('qwen3.7-plus', '2 / 8', '元/百万Token', '0<Token≤256K·目录原价', '另有 256K–1M 原价 6/24。官方别名行标「限时8折」，对账用原价', '40 / 160')
# 阿里 图片分项 2
hold('qwen-image-3.0', '输出 0.18（1k/2k 同价）', '元/张', '输出 1k / 2k', '另有输入 0.02 元/张，模荐未单列', '3.6 / —')
hold('qwen-image-3.0-pro', '输出 0.25（1k）', '元/张', '输出 1k', '另有 2k 输出 0.5 元/张、输入 0.02 元/张', '5 / —')
# 阿里 视频 13
hold('happyhorse-1.1-t2v', '480P 0.45；720P 0.9；1080P 1.2', '元/秒', '分分辨率', '输出按成功生成视频秒数；模荐 9 积分接近 480P（0.45×20）')
hold('happyhorse-1.1-i2v', '480P 0.45；720P 0.9；1080P 1.2', '元/秒', '分分辨率', '输出按成功生成视频秒数；模荐 9 积分接近 480P')
hold('happyhorse-1.1-r2v', '480P 0.45；720P 0.9；1080P 1.2', '元/秒', '分分辨率', '输出按成功生成视频秒数；模荐 9 积分接近 480P')
hold('happyhorse-1.0-video-edit', '720P 0.9；1080P 1.6', '元/秒', '分分辨率', '输入和输出均按视频秒数计费；模荐 18 积分接近 720P')
hold('wan3.0-video-prime', '480P 0.45；720P 0.9；1080P 1.8', '元/秒', '分分辨率', '输入+输出均按时长；模荐 9 积分接近 480P')
hold('wan3.0-video', '480P 0.3；720P 0.6；1080P 1.2', '元/秒', '分分辨率', '输入+输出均按时长；今日该行单元格已补写「元/秒」（昨日未写单位）；模荐 6 积分接近 480P')
hold('wan2.6-i2v', '有声 720P 0.6；1080P 1.0', '元/秒', '有声·分分辨率', '模荐 20 积分≈1.0 元，接近有声 1080P')
hold('wan2.6-i2v-flash', '有声 720P 0.3 / 1080P 0.5；无声 720P 0.15 / 1080P 0.25', '元/秒', '有声/无声·分分辨率', '模荐 7 积分≈0.35 元，对不上任何一档')
hold('wan2.5-i2v-preview', '有声 480P 0.3；720P 0.6；1080P 1.0', '元/秒', '有声·分分辨率', '模荐 20 积分≈1.0 元，接近有声 1080P')
hold('wan2.2-i2v-flash', '无声 480P 0.10；720P 0.20；1080P 0.48', '元/秒', '无声·分分辨率', '模荐 9.7 积分≈0.485 元，接近无声 1080P')
hold('wan2.2-i2v-plus', '无声 480P 0.14；1080P 0.70（未见 720P）', '元/秒', '无声·分分辨率', '模荐 14 积分对齐无声 1080P 每秒价，仍是按秒多档')
hold('wanx2.1-i2v-plus', '无声 720P 0.70', '元/秒', '无声 720P', '模荐 14 积分数字对齐每秒价，但官方单位是元/秒')
hold('wanx2.1-i2v-turbo', '无声 480P/720P 均 0.24', '元/秒', '无声', '模荐 4.8 积分≈0.24 元，单位仍是元/秒')
# 智谱 9
hold('GLM-5.1', '6 / 24', '元/百万Tokens', '输入 [0, 32K)', '另有 ≥32K 8/28', '120 / 480')
hold('GLM-5-Turbo', '5 / 22', '元/百万Tokens', '输入 [0, 32K)', '另有 ≥32K 7/26', '100 / 440')
hold('GLM-5', '4 / 18', '元/百万Tokens', '输入 [0, 32K)', '另有 ≥32K 6/22', '80 / 360')
hold('GLM-4.7', '2 / 8', '元/百万Tokens', '输入 [0, 32K)·输出 [0, 0.2K)', '另有同输入输出 ≥0.2K 3/14；输入 [32K, 200K) 4/16', '40 / 160')
hold('GLM-4.5-Air', '0.8 / 6', '元/百万Tokens', '输入 [0, 32K)·输出 ≥0.2K', '另有同输入输出 [0, 0.2K) 0.8/2；输入 [32K, 128K) 1.2/8', '16 / 120')
hold('GLM-5V-Turbo', '5 / 22', '元/百万Tokens', '输入 [0, 32K)', '另有 ≥32K 7/26', '100 / 440')
hold('GLM-4.6V', '1 / 3', '元/百万Tokens', '输入 [0, 32K)', '另有 [32K, 128K) 2/6', '20 / 60')
hold('GLM-4.6V-FlashX', '0.15 / 1.5', '元/百万Tokens', '输入 [0, 32K)', '另有 [32K, 128K) 0.3/3', '3 / 30')
hold('GLM-4.5V', '2 / 6', '元/百万Tokens', '输入 [0, 32K)', '另有 [32K, 64K) 4/12', '40 / 120')
# MiniMax 3
hold('MiniMax-M3', '2.1 / 8.4', '元/百万 tokens', '历史模型·≤512k·永久五折后', '同表另有原价 4.20/16.80、>512k 折后 4.20/16.80、优先档 ×1.5；折扣与多档并存', '42 / 168')
hold('MiniMax-H3', '2K 0.80；768P 0.50', '元/秒(输出视频)', '分分辨率', '另有输入视频同价、超出 5 张图 0.20 元/张；模荐 16 积分接近 2K 每秒价')
hold('MiniMax-Hailuo-2.3', '768P 6s 2.00；768P 10s 4.00；1080P 6s 3.50', '元/视频', '分分辨率·时长', '模荐 70 积分=3.5 元，仅对齐 1080P 6s 一档')
# 字节 + Wafer 2
hold('doubao-seedance-2-0-260128', '480p/720p 46 / 28；1080p 51 / 31；4K 26 / 16', '元/M token', '分分辨率 × 输入不含/包含视频',
     '【相对昨日变化】模荐由分档表达式（1080p 无视频入 46 / 有视频入 28；4K 26 / 16）改为按 token 单点：输入/输出各 920 积分/百万 tokens（=46 元/M token，Official $ 6.571429）。920 只等于官方 480p/720p「输入不含视频」一档；1080p、4K、含输入视频各档均未体现。分档被压成单点，仍不可直接改价。pricing_kind 仍为 text（与视频不符）')
hold('doubao-seedream-5-0-pro-260628', '单图 P≤2.61M 0.30；P>2.61M 0.60；图层拆分 0.15 / 0.30', '元/张(输出)', '分像素·场景',
     '输入首张免费、第 2 张起 0.02。模荐接口无 suidian_unit_price，model_price=0.085→×140=11.9，接近高档 0.60×20=12；多档优先，不单列改价。官方价以火山方舟为准，Wafer 不作一手')

PENDING = OrderedDict({
 'speech-2.8-turbo': ('阿里巴巴', '2', '元/万字符', '官方单价已明确（百炼页写作 MiniMax/speech-2.8-turbo）；模荐 40 积分=2 元，数字一致，但公开接口看不到模荐是否按字符累加。复刻音色另收一次性 9.9 元，模荐未见'),
})
UNSEEN = OrderedDict({
 'deepseek-v4-flash-0731': ('DeepSeek', '公开价目脚注只列 deepseek-v4-flash / deepseek-v4-flash-vision-exp，未列该 ID。模荐 20/80 与 Flash 空闲价一致，但不能据此确认官方路由'),
 'MiniMax-M2': ('MiniMax', '国内定价概览现行正文未见该 ID（≠已确认下线）'),
 'MiniMax-M2.1': ('MiniMax', '国内定价概览现行正文未见该 ID（≠已确认下线）'),
 'MiniMax-M2.1-highspeed': ('MiniMax', '国内定价概览现行正文未见该 ID（≠已确认下线）'),
 'MiniMax-M2.5': ('MiniMax', '国内定价概览现行正文未见该 ID（≠已确认下线）'),
 'MiniMax-M2.5-highspeed': ('MiniMax', '国内定价概览现行正文未见该 ID（≠已确认下线）'),
 'MiniMax-M2.7': ('MiniMax', '国内定价概览现行正文未见该 ID（≠已确认下线）'),
 'MiniMax-M2.7-highspeed': ('MiniMax', '国内定价概览现行正文未见该 ID（≠已确认下线）'),
 'GLM-4.5': ('智谱', '价目页未列 GLM-4.5（有 GLM-4.5-Air / GLM-4.5V）；模型页原文「即将下线」，未写自动改路由。不得写成已下线'),
})
REROUTE = OrderedDict({
 'deepseek-v4-flash': '脚注(1)：旧模型名 deepseek-v4-flash、deepseek-v4-flash-vision-exp 仍可调用，但对应模型已下线，请求由 DeepSeek-V4.1-Flash-1017 提供服务，并按 Flash 价格计费。模荐 20/80 与 Flash 空闲价一致',
 'DeepSeek-V4-Flash-Vision-Exp': '同上脚注(1)，原文列出 deepseek-v4-flash-vision-exp。模荐 20/80 与 Flash 空闲价一致',
})

NEW = [
 ('GLM-5.4', '智谱', '8 / 28 元/百万Tokens', '160 / 560', URL['智谱'], '昨日已列'),
 ('GLM-5.3-FlashX-Legal', '智谱', '2 / 7 元/百万Tokens', '40 / 140', URL['智谱'], '昨日总清单已列'),
 ('MiniMax-M4', 'MiniMax', '5 / 20 元/百万 tokens（缓存 0.30）', '100 / 400', URL['MiniMax'], '昨日已列'),
 ('MiniMax-H3-Image / Highspeed', 'MiniMax', '按 token 分档（文 15 / 图入 10 或 20 / 图出 25 或 50）', '多档', URL['MiniMax'], '昨日已列'),
 ('Doubao-Seed-Evolving', '字节跳动', '6 / 30 元/M token', '120 / 600', URL['字节跳动'], '昨日已列'),
 ('Doubao-Seed-2.1-lite', '字节跳动', '0.80 / 2.70 元/M token', '16 / 54', URL['字节跳动'], '昨日已列'),
 ('Doubao-Seed-2.1-turbo', '字节跳动', '3.00 / 15.00 元/M token', '60 / 300', URL['字节跳动'], '昨日已列'),
 ('Doubao-Seedance-2.5 / 2.5-flash', '字节跳动', '按元/M token + 分辨率分档', '多档', URL['字节跳动'], '昨日已列'),
 ('Doubao-Seedream-5.5', '字节跳动', '输入 0.05；输出按像素档 0.13 / 0.23 / 0.52 元/张', '多档', URL['字节跳动'], '昨日已列'),
 ('qwen4-max', '阿里巴巴', '10 / 30 元/百万Token（华北2北京·0<Token≤1M）', '200 / 600', URL['阿里巴巴'], '千问Max 首位；昨日官方页已有、昨日日报未单列'),
 ('happywan / happywan-prime', '阿里巴巴', '华北2北京·元/秒：happywan 480P 0.3 / 720P 0.6 / 1080P 1.2（输入=输出）；happywan-prime 输出 480P 0.45 / 720P 0.9 / 1080P 1.8，输入 0.27 / 0.54 / 1.08', '多档', URL['阿里巴巴'], '【今日新增章节】HappyWan-视频生成；输入和输出均按视频秒数计费'),
]

# ---------- 校验覆盖 ----------
cats = {}
for n in EXACT: cats[n] = '完全一致'
for n in ROUND: cats[n] = '仅展示四舍五入'
for n in HOLD: cats[n] = '单位或档位未对齐'
for n in PENDING: cats[n] = '待确认'
for n in UNSEEN: cats[n] = '公开价目未见·待确认'
for n in REROUTE: cats[n] = '在架但官方已改路由'
missing = sorted(set(mj) - set(cats))
extra = sorted(set(cats) - set(mj))
print('models today', len(mj), 'classified', len(cats), 'missing', missing, 'extra', extra)
cnt = Counter(cats[n] for n in mj if n in cats)
print(cnt)
vend = lambda n: mj[n].get('vendor_name') or '〈缺失〉'
byv = Counter((vend(n), cats[n]) for n in mj if n in cats)
for k in sorted(byv): print(k, byv[k])
removed = sorted(set(mj_prev) - set(mj)); added = sorted(set(mj) - set(mj_prev))
print('removed', removed, 'added', added)

json.dump({'cats': cats, 'counts': cnt}, open(f'{BASE}/snapshots/2026-12-08/classification-2026-12-08.json', 'w'), ensure_ascii=False, indent=1)
