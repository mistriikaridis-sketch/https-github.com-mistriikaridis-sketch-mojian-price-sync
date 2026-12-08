#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Precision re-audit of mojian vs vendor official CNY pricing. No invented prices."""
from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict

BASE = Path('/workspace/mojian-price-sync')
SNAP = BASE / 'snapshots/2026-12-07'
REP = BASE / 'reports'
CNY_TO_PTS = 20
USD_TO_PTS = 140  # $1=140, ¥1=$1/7

with open(SNAP / 'mojian-pricing.json') as f:
    payload = json.load(f)
models = payload['data']
pricing_version = payload.get('pricing_version')

def mojian_pts(m):
    if m['quota_type'] == 0:
        return m.get('suidian_input_per_1m'), m.get('suidian_output_per_1m')
    mp = m.get('model_price') or 0
    return mp * USD_TO_PTS, None

def eq(a, b, eps=1e-9):
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    try:
        return abs(float(a) - float(b)) <= eps
    except Exception:
        return a == b

def nearly(a, b, tol=0.15):
    if a is None or b is None:
        return False
    return abs(float(a) - float(b)) <= tol and abs(float(a) - float(b)) > 1e-9

# ---------------- Official curated from snapshots ----------------
# DeepSeek (空闲 directory base). Source: deepseek-pricing.md
DS_URL = 'https://api-docs.deepseek.com/zh-cn/quick_start/pricing/'
OFFICIAL = {}

def add(name, **kw):
    OFFICIAL[name] = kw

for n in ['deepseek-flash', 'DeepSeek-V4.1-Flash', 'deepseek-v4.1-flash-1017']:
    add(n, vendor='DeepSeek', cny_in=1.0, cny_out=4.0, unit='元/百万tokens',
        tier='空闲时段·缓存未命中输入/输出', multi_tier=True,
        tiers_note='高峰时段为2倍（输入未命中2/输出8）；缓存命中空闲0.02',
        url=DS_URL, snapshot='deepseek-pricing.md',
        kind='text', peak_in=2.0, peak_out=8.0, cache_hit_idle=0.02)

for n in ['deepseek-v4-pro', 'deepseek-v4-pro-0813']:
    add(n, vendor='DeepSeek', cny_in=4.5, cny_out=13.5, unit='元/百万tokens',
        tier='空闲时段·缓存未命中输入/输出', multi_tier=True,
        tiers_note='高峰 9.0/27.0；缓存命中空闲0.15',
        url=DS_URL, snapshot='deepseek-pricing.md', kind='text',
        peak_in=9.0, peak_out=27.0, cache_hit_idle=0.15)

# Routed with official footnote evidence
add('deepseek-v4-flash', vendor='DeepSeek', status='routed',
    route_to='DeepSeek-V4.1-Flash-1017 / deepseek-flash', cny_in=1.0, cny_out=4.0,
    unit='元/百万tokens', tier='空闲（按 Flash 计费）', url=DS_URL,
    snapshot='deepseek-pricing.md', kind='text',
    evidence='脚注(1)：旧模型名 deepseek-v4-flash、deepseek-v4-flash-vision-exp 仍可调用，但对应模型已下线，请求由 DeepSeek-V4.1-Flash-1017 提供服务，并按 Flash 价格计费。')
add('DeepSeek-V4-Flash-Vision-Exp', vendor='DeepSeek', status='routed',
    route_to='DeepSeek-V4.1-Flash-1017 / deepseek-flash', cny_in=1.0, cny_out=4.0,
    unit='元/百万tokens', tier='空闲（按 Flash 计费）', url=DS_URL,
    snapshot='deepseek-pricing.md', kind='text',
    evidence='同上脚注(1)，原文列出 deepseek-v4-flash-vision-exp。')

# deepseek-v4-flash-0731 NOT in footnote
add('deepseek-v4-flash-0731', vendor='DeepSeek', status='not_in_page',
    note='公开价目脚注未列出该 ID（仅列 deepseek-v4-flash / deepseek-v4-flash-vision-exp）。模荐价与 Flash 空闲价一致，但不能据此确认官方路由。',
    cny_in=1.0, cny_out=4.0, unit='元/百万tokens', url=DS_URL,
    snapshot='deepseek-pricing.md', kind='text')

add('deepseek-v4-flash1', vendor=None, status='diff_candidate',
    cny_in=1.0, cny_out=4.0, unit='元/百万tokens', tier='空闲（若映射 Flash）',
    url=DS_URL, snapshot='deepseek-pricing.md', kind='text',
    note='vendor_name 缺失；假定映射 DeepSeek Flash 空闲价。输入对齐，输出不对齐。')

# Zhipu
ZP_URL = 'https://docs.bigmodel.cn/cn/guide/start/pricing'
ZP_SNAP = 'zhipu-pricing.md'

def zp(name, cin, cout, tier='单档', multi=False, note='', unit='元/百万Tokens', kind='text', **extra):
    add(name, vendor='智谱', cny_in=cin, cny_out=cout, unit=unit, tier=tier,
        multi_tier=multi, tiers_note=note, url=ZP_URL, snapshot=ZP_SNAP, kind=kind, **extra)

zp('GLM-5.2', 8, 28)
zp('GLM-5.3', 8, 28)
zp('GLM-5.3-Flash', 0.8, 2.8)
zp('GLM-5.3-FlashX', 2, 7)
zp('GLM-5.1', 6, 24, tier='输入[0,32K)', multi=True, note='≥32K 为 8/28')
zp('GLM-5-Turbo', 5, 22, tier='输入[0,32K)', multi=True, note='≥32K 为 7/26')
zp('GLM-5', 4, 18, tier='输入[0,32K)', multi=True, note='≥32K 为 6/22')
zp('GLM-5V-Turbo', 5, 22, tier='输入[0,32K)', multi=True, note='≥32K 为 7/26', kind='image_recognize')
zp('GLM-4.5-Air', 0.8, 6, tier='输入[0,32K)·输出≥0.2K（历史accordion）', multi=True,
   note='另有同输入输出[0,0.2K) 出2；输入[32K,128K) 1.2/8')
zp('GLM-4.5V', 2, 6, tier='输入[0,32K)', multi=True, note='[32K,64K) 4/12', kind='image_recognize')
zp('GLM-4.6V', 1, 3, tier='输入[0,32K)', multi=True, note='[32K,128K) 2/6', kind='image_recognize')
zp('GLM-4.6V-FlashX', 0.15, 1.5, tier='输入[0,32K)', multi=True, note='[32K,128K) 0.3/3', kind='image_recognize')
zp('GLM-4.7', 2, 8, tier='输入[0,32K)·输出[0,0.2K)', multi=True,
   note='同输入出≥0.2K 为 3/14；输入[32K,200K) 4/16')
zp('GLM-4.7-FlashX', 0.5, 3, tier='200K')
zp('GLM-4-Plus', 5, 5, tier='128K（历史accordion）')
zp('GLM-Image', 0.1, None, unit='元/次', tier='多分辨率', kind='image_generate')
zp('CogVideoX-3', 1.0, None, unit='元/次', tier='多分辨率', kind='video_generate')
zp('CogVideoX-2', 0.5, None, unit='元/次', tier='多分辨率（历史accordion）', kind='video_generate')
zp('CogView-4', 0.06, None, unit='元/次', tier='多分辨率（历史accordion）', kind='image_generate')
zp('ViduQ1-Text', 2.5, None, unit='元/次', tier='1080p（历史accordion）', kind='video_generate')
zp('ViduQ1-Image', 2.5, None, unit='元/次', tier='1080p 图生视频（历史accordion）', kind='image_generate')
zp('ViduQ1-Start-End', 2.5, None, unit='元/次', tier='1080p（历史accordion）', kind='video_generate')
zp('Vidu2-Image', 1.25, None, unit='元/次', tier='720p（历史accordion）', kind='video_generate')
zp('Vidu2-Start-End', 1.25, None, unit='元/次', tier='720p（历史accordion）', kind='video_generate')
zp('Vidu2-Reference', 2.5, None, unit='元/次', tier='720p（历史accordion）', kind='video_generate')
zp('Embedding-3', 0.5, None, unit='元/百万Tokens', tier='单档')
zp('CodeGeeX-4', 0.1, None, unit='元/百万Tokens', tier='单档')
add('GLM-4.5', vendor='智谱', status='not_in_page',
    note='现行 zhipu-pricing.md 未列出 GLM-4.5（有 GLM-4.5-Air / GLM-4.5V）。不得写成已确认下线。',
    url=ZP_URL, snapshot=ZP_SNAP, kind='text')

# MiniMax
MM_URL = 'https://platform.minimax.cn/docs/pricing/overview'
MM_SNAP = 'minimax-pricing.md'
add('MiniMax-M3.1-Flash', vendor='MiniMax', cny_in=1.0, cny_out=4.0, unit='元/百万 tokens',
    tier='现行', url=MM_URL, snapshot=MM_SNAP, kind='text')
add('MiniMax-M3', vendor='MiniMax', cny_in=2.1, cny_out=8.4, unit='元/百万 tokens',
    tier='历史accordion · ≤512k 永久五折后', multi_tier=True,
    tiers_note='>512k 五折后 4.20/16.80；优先档×1.5', url=MM_URL, snapshot=MM_SNAP, kind='text')
add('MiniMax-H3', vendor='MiniMax', cny_in=0.8, cny_out=None, unit='元/秒(输出视频)',
    tier='2K 输出', multi_tier=True,
    tiers_note='官方分档：2K ¥0.80/秒；768P ¥0.50/秒；另有输入视频同价、超出5张图 ¥0.20/张',
    all_tiers={'2K': 0.80, '768P': 0.50}, url=MM_URL, snapshot=MM_SNAP, kind='video_generate')
add('MiniMax-Hailuo-2.3', vendor='MiniMax', cny_in=None, cny_out=None, unit='元/视频',
    tier='历史accordion 多档', multi_tier=True, status='unit_mismatch',
    all_tiers={'文/图生 768P 6s': 2.00, '768P 10s': 4.00, '1080P 6s': 3.50},
    tiers_note='模荐单点70积分=3.5元，仅对齐 1080P 6s 一档',
    url=MM_URL, snapshot=MM_SNAP, kind='video_generate')
add('image-01', vendor='MiniMax', cny_in=0.025, cny_out=None, unit='元/张',
    tier='历史accordion', url=MM_URL, snapshot=MM_SNAP, kind='image_generate')
add('image-01-live', vendor='MiniMax', cny_in=0.025, cny_out=None, unit='元/张',
    tier='历史accordion', url=MM_URL, snapshot=MM_SNAP, kind='image_generate')
add('speech-2.8-hd', vendor='MiniMax', cny_in=3.5, cny_out=None, unit='元/万字符',
    tier='现行 TTS', url=MM_URL, snapshot=MM_SNAP, kind='speech_synthesis',
    display_scale_note='模荐 qt=0 以「百万字符」刻度展示：3.5元/万字符 = 350元/百万字符 → 7000积分/百万字符')

for n in ['MiniMax-M2', 'MiniMax-M2.1', 'MiniMax-M2.1-highspeed', 'MiniMax-M2.5',
          'MiniMax-M2.5-highspeed', 'MiniMax-M2.7', 'MiniMax-M2.7-highspeed']:
    add(n, vendor='MiniMax', status='not_in_page',
        note='国内定价概览现行文本仅 MiniMax-M4、MiniMax-M3.1-Flash；历史accordion仅见 M3。M2.x/highspeed 未出现。公开价目未见 ≠ 已确认下线。llms.txt 仍有 M2.7 本地部署文档。',
        url=MM_URL, snapshot=MM_SNAP, kind='text')

# Volcengine
VOLC_URL = 'https://www.volcengine.com/docs/82379/1544106'
VOLC_SNAP = 'volcengine-1544106.txt'
for n in ['doubao-seed-2.1-pro', 'doubao-seed-2-1-pro-260628', 'doubao-seed-2-1-pro-260915', 'doubao-seed-2.1-pro-0915']:
    add(n, vendor='字节跳动', cny_in=6.0, cny_out=30.0, unit='元/M token',
        tier='输入长度 [0, 1024]（页表所见档）', url=VOLC_URL, snapshot=VOLC_SNAP, kind='text',
        note='主 URL docs.volcengine.com/.../ark/model-pricing 为 JS 壳，本次用 82379/1544106；页内更新 2026-12-05')

add('doubao-seedream-5-0-pro-260628', vendor='Wafer', cny_in=0.60, cny_out=None, unit='元/张(输出)',
    tier='单图生成 P>2.61M', multi_tier=True,
    tiers_note='官方 Doubao-Seedream-5.0-pro：P≤2.61M 输出0.30；P>2.61M 输出0.60；首张输入免费，第2张起输入0.02；图层拆分另档',
    url=VOLC_URL, snapshot=VOLC_SNAP, kind='image_generate',
    note='以火山方舟为一手来源，不把 Wafer 当厂商官网')

add('doubao-seedance-2-0-260128', vendor='字节跳动', status='unit_mismatch',
    unit='元/M token（示例另给 5 秒估算 元/个）',
    token_prices={'480p/720p 输入不含视频': 46.00, '1080p': 51.00, '4K': 26.00,
                  '480p/720p 输入含视频': 28.00, '1080p 含视频': 31.00, '4K 含视频': 16.00},
    example_5s_no_input={'480p': 2.31, '720p': 4.97, '1080p': 12.39, '4K': 25.27},
    tiers_note='官方按 token 计费；5秒示例价仅估算。模荐单点280积分≈14元，未精确落在任一5秒示例档；pricing_kind=text 疑误',
    url=VOLC_URL, snapshot=VOLC_SNAP, kind='video_generate')

# Aliyun
ALI_URL = 'https://help.aliyun.com/zh/model-studio/model-pricing'
ALI_SNAP = 'aliyun-model-pricing.txt'

def ali_text(name, cin, cout, tier='华北2北京·目录原价', multi=False, note='', kind='text', **extra):
    add(name, vendor='阿里巴巴', cny_in=cin, cny_out=cout, unit='元/百万Token',
        tier=tier, multi_tier=multi, tiers_note=note, url=ALI_URL, snapshot=ALI_SNAP, kind=kind, **extra)

# From extracted + txt verification (Beijing)
ali_text('qwen3.8-max', 12, 36)
ali_text('qwen3.7-max', 12, 36)
ali_text('qwen3.8-2.4t-a95b', 12, 36)
ali_text('qwen-max', 2.4, 9.6, tier='华北2北京·无阶梯')
ali_text('qwen3.7-plus', 2, 8, note='页注限时8折，对账用原价2/8，折扣不覆盖目录原价')
ali_text('qwen3.6-plus', 2, 12)
ali_text('qwen3.5-plus', 0.8, 4.8, tier='0<Token≤128K', multi=True,
         note='另有 128K-256K 2/12；256K-1M 4/24')
ali_text('qwen-plus', 0.8, 2, tier='0<Token≤128K · 输出列取非思维链价2', multi=True,
         note='同档思维链+回答为8；更高阶梯 128K-256K 输入2.4/出20/思维链24；256K-1M 4.8/48/64')
ali_text('qwen3.8-flash', 0.8, 2.7)
ali_text('qwen3.8-omni-flash', 0.8, 2.7, note='中国内地档；另有缓存命中输入0.1')
ali_text('qwen3.7-flash', 0.2, 0.8)
ali_text('qwen3.7-flash-2026-07-15', 0.2, 0.8)
ali_text('qwen3.6-flash', 1.2, 7.2)
ali_text('qwen3.5-flash', 0.2, 2)
ali_text('qwen-flash', 0.15, 1.5)
ali_text('qwen-long', 0.5, 2)
ali_text('qwen3-vl-plus', 1, 10)
ali_text('qwen3.5-ocr', 0.5, 2, kind='image_recognize')
ali_text('qwen-vl-ocr', 0.3, 0.5, kind='image_recognize')
ali_text('qwen3-coder-flash', 1, 4)
ali_text('qwen-mt-plus', 1.8, 5.4)
ali_text('qwen-mt-flash', 0.7, 1.95)
ali_text('qwen-mt-lite', 0.6, 1.6)
ali_text('qwen-doc-turbo', 0.6, 1)
ali_text('tongyi-xiaomi-analysis-flash', 0.2, 0.4)
ali_text('tongyi-xiaomi-analysis-pro', 1.0, 2.7)
ali_text('qwen3.8-27b', 3, 12)
ali_text('qwen3.6-35b-a3b', 1.8, 10.8)
ali_text('qwen3.6-27b', 3, 18)
ali_text('qwen3.5-397b-a17b', 1.2, 7.2)
ali_text('qwen3.5-122b-a10b', 0.8, 6.4)
ali_text('qwen3.5-27b', 0.6, 4.8)
ali_text('qwen3.5-35b-a3b', 0.4, 3.2)
add('qwen3.7-text-embedding', vendor='阿里巴巴', cny_in=0.5, cny_out=None, unit='元/百万Token',
    tier='华北2北京', url=ALI_URL, snapshot=ALI_SNAP, kind='text')
add('qwen3.7-text-embedding-flash', vendor='阿里巴巴', cny_in=0.125, cny_out=None, unit='元/百万Token',
    tier='华北2北京', url=ALI_URL, snapshot=ALI_SNAP, kind='text')
add('qwen3.7-text-rerank', vendor='阿里巴巴', cny_in=0.5, cny_out=None, unit='元/百万Token',
    tier='文本输入', url=ALI_URL, snapshot=ALI_SNAP, kind='text')

# Images
add('qwen-image-3.0-pro', vendor='阿里巴巴', cny_in=0.25, cny_out=None, unit='元/张(输出1k)',
    tier='输出1k；另输入0.02元/张', url=ALI_URL, snapshot=ALI_SNAP, kind='image_generate')
add('qwen-image-3.0', vendor='阿里巴巴', cny_in=0.18, cny_out=None, unit='元/张(输出1k)',
    tier='输出1k；另输入0.02元/张', url=ALI_URL, snapshot=ALI_SNAP, kind='image_generate')
add('qwen-image-2.1-pro', vendor='阿里巴巴', cny_in=0.25, cny_out=None, unit='元/张',
    tier='华北2北京', url=ALI_URL, snapshot=ALI_SNAP, kind='image_generate')
add('qwen-image-2.1-turbo', vendor='阿里巴巴', cny_in=0.1, cny_out=None, unit='元/张',
    tier='华北2北京', url=ALI_URL, snapshot=ALI_SNAP, kind='image_generate')
add('qwen-image-2.0-pro', vendor='阿里巴巴', cny_in=0.5, cny_out=None, unit='元/张',
    tier='华北2北京', url=ALI_URL, snapshot=ALI_SNAP, kind='image_generate')
add('qwen-image-2.0', vendor='阿里巴巴', cny_in=0.2, cny_out=None, unit='元/张',
    tier='华北2北京', url=ALI_URL, snapshot=ALI_SNAP, kind='image_generate')

# Speech turbo on Aliyun
add('speech-2.8-turbo', vendor='阿里巴巴', status='pending_unit',
    cny_in=2.0, cny_out=None, unit='元/万字符',
    tier='百炼页 MiniMax/speech-2.8-turbo；复刻音色另9.9元/音色（首次合成时收取）',
    url=ALI_URL, snapshot=ALI_SNAP, kind='speech_synthesis',
    note='官方单位已明确为每万字符2元。模荐 qt=1 单点≈40积分=2元，与「每万字符」数字一致，但公开接口无法确认实际是否按字符数累加计费。')

# Video: all multi-tier per-second → unit_mismatch family
ALI_VIDEO = {
    'wan2.6-i2v-flash': {
        'tiers': {'有声720P': 0.3, '有声1080P': 0.5, '无声720P': 0.15, '无声1080P': 0.25},
        'rule': '输入不计费，输出按成功生成的视频秒数计费；分有声/无声与分辨率',
    },
    'wan2.6-i2v': {
        'tiers': {'有声720P': 0.6, '有声1080P': 1.0},
        'rule': '输入不计费，输出按成功生成的视频秒数计费',
    },
    'wan2.5-i2v-preview': {
        'tiers': {'有声480P': 0.3, '有声720P': 0.6, '有声1080P': 1.0},
        'rule': '输入不计费，输出按成功生成的视频秒数计费',
    },
    'wan2.2-i2v-flash': {
        'tiers': {'无声480P': 0.10, '无声720P': 0.20, '无声1080P': 0.48},
        'rule': '输入不计费，输出按成功生成的视频秒数计费',
    },
    'wan2.2-i2v-plus': {
        'tiers': {'无声480P': 0.14, '无声1080P': 0.70},
        'rule': '输入不计费，输出按成功生成的视频秒数计费',
    },
    'wanx2.1-i2v-turbo': {
        'tiers': {'无声480P': 0.24, '无声720P': 0.24},
        'rule': '输入不计费，输出按成功生成的视频秒数计费',
    },
    'wanx2.1-i2v-plus': {
        'tiers': {'无声720P': 0.70},
        'rule': '输入不计费，输出按成功生成的视频秒数计费',
    },
    'wan3.0-video-prime': {
        'tiers': {'480P': 0.45, '720P': 0.9, '1080P': 1.8},
        'rule': '输入视频和输出视频均按视频秒数计费；计费时长=输入+输出',
    },
    'wan3.0-video': {
        'tiers': {'480P': 0.3, '720P': 0.6, '1080P': 1.2},
        'rule': '输入视频和输出视频均按视频秒数计费；计费时长=输入+输出',
    },
    'happyhorse-1.1-t2v': {
        'tiers': {'480P': 0.45, '720P': 0.9, '1080P': 1.2},
        'rule': '输出按成功生成视频秒数；分分辨率',
    },
    'happyhorse-1.1-i2v': {
        'tiers': {'480P': 0.45, '720P': 0.9, '1080P': 1.2},
        'rule': '输出按成功生成视频秒数；分分辨率',
    },
    'happyhorse-1.1-r2v': {
        'tiers': {'480P': 0.45, '720P': 0.9, '1080P': 1.2},
        'rule': '输出按成功生成视频秒数；分分辨率',
    },
    'happyhorse-1.0-video-edit': {
        'tiers': {'720P': 0.9, '1080P': 1.6},
        'rule': '输入和输出均按视频秒数计费',
    },
}
for name, meta in ALI_VIDEO.items():
    add(name, vendor='阿里巴巴', status='unit_mismatch', unit='元/秒',
        all_tiers=meta['tiers'], tiers_note=meta['rule'],
        url=ALI_URL, snapshot=ALI_SNAP, kind='video_generate', multi_tier=True)

# ---------------- Classify ----------------
results = []
v1_cat = {}
with open(SNAP / 'reconciliation-raw.json') as f:
    for it in json.load(f):
        v1_cat[it['model']] = it.get('category')

for m in models:
    name = m['model_name']
    vendor = m.get('vendor_name')
    mi, mo = mojian_pts(m)
    usd_in, usd_out = m.get('official_input_price_usd'), m.get('official_output_price_usd')
    off = OFFICIAL.get(name)
    row = {
        'model': name,
        'vendor': vendor,
        'quota_type': m['quota_type'],
        'pricing_kind': m.get('pricing_kind'),
        'mojian_pts_in': mi,
        'mojian_pts_out': mo,
        'mojian_usd_in': usd_in,
        'mojian_usd_out': usd_out,
        'model_price': m.get('model_price'),
        'completion_ratio': m.get('completion_ratio'),
        'v1_category': v1_cat.get(name),
    }

    if off is None:
        row.update(category='待确认', reason='官方快照中未建立映射，禁止猜测', official=None)
        results.append(row)
        continue

    status = off.get('status')
    row['official'] = off
    row['url'] = off.get('url')
    row['snapshot'] = off.get('snapshot')

    if status == 'not_in_page':
        row.update(category='公开价目未见·待确认', reason=off.get('note'))
        results.append(row)
        continue

    if status == 'routed':
        # price may still match — classify as 改路由, and also check price
        exp_i = off['cny_in'] * CNY_TO_PTS if off.get('cny_in') is not None else None
        exp_o = off['cny_out'] * CNY_TO_PTS if off.get('cny_out') is not None else None
        row['expected_pts_in'] = exp_i
        row['expected_pts_out'] = exp_o
        price_ok = eq(mi, exp_i) and eq(mo, exp_o)
        row.update(category='在架但官方已改路由', reason=off.get('evidence'),
                   price_matches_route_target=price_ok)
        results.append(row)
        continue

    if status in ('unit_mismatch', 'pending_unit'):
        # analyze resemblance to tiers
        tiers = off.get('all_tiers') or off.get('example_5s_no_input') or {}
        cny_equiv = (mi / CNY_TO_PTS) if mi is not None else None
        matches = []
        if cny_equiv is not None and tiers:
            for tname, price in tiers.items():
                if price is None:
                    continue
                # per-second match
                if abs(cny_equiv - price) <= 0.02:
                    matches.append(f'≈每秒价·{tname}({price}元/秒)')
                # N-seconds package at a tier
                if price > 0:
                    n = cny_equiv / price
                    if abs(n - round(n)) < 0.05 and 2 <= round(n) <= 30:
                        matches.append(f'≈{tname}×{round(n)}秒({price}×{round(n)}={price*round(n):.2f}元)')
        row['cny_equiv_from_pts'] = cny_equiv
        row['tier_resemblance'] = matches
        row['expected_pts_in'] = None
        row['expected_pts_out'] = None
        cat = '待确认' if status == 'pending_unit' else '单位或档位未对齐'
        row.update(category=cat, reason=off.get('tiers_note') or off.get('note'))
        results.append(row)
        continue

    # Normal numeric compare
    cin, cout = off.get('cny_in'), off.get('cny_out')
    exp_i = cin * CNY_TO_PTS if cin is not None else None
    exp_o = cout * CNY_TO_PTS if cout is not None else None

    # Special: speech-2.8-hd already in OFFICIAL without status — handle scale
    if name == 'speech-2.8-hd':
        # mojian 7000 = 350*20 where 350元/百万字符 = 3.5元/万字符
        if eq(mi, 7000) and (mo in (0, None)):
            row.update(category='完全一致', expected_pts_in=7000, expected_pts_out=0,
                       reason=off.get('display_scale_note'),
                       official_cny_in=cin, official_cny_out=cout)
        else:
            row.update(category='差异', expected_pts_in=7000, expected_pts_out=0,
                       official_cny_in=cin, official_cny_out=cout)
        results.append(row)
        continue

    # Multi-tier official with single mojian point: even if matches one tier → 单位或档位未对齐
    # Exception: if multi_tier only means peak/idle or cache (DeepSeek), treat idle as the directory tier for 完全一致/差异
    deepseek_peak_idle = name in (
        'deepseek-flash', 'DeepSeek-V4.1-Flash', 'deepseek-v4.1-flash-1017',
        'deepseek-v4-pro', 'deepseek-v4-pro-0813', 'deepseek-v4-flash1'
    )

    # MiniMax-H3: multi resolution — unit mismatch even if 2K matches
    if name == 'MiniMax-H3':
        row['cny_equiv_from_pts'] = mi / CNY_TO_PTS if mi else None
        row['tier_resemblance'] = ['≈2K每秒价0.8'] if nearly(mi, 16, 0.01) or eq(mi, 16) or nearly(mi, 16, 0.001) else []
        # 15.999999 vs 16
        if nearly(mi, 16.0, 0.001) or abs(mi - 16) < 1e-6:
            row['tier_resemblance'] = ['数字对齐 2K ¥0.80/秒 → 16积分（浮点 15.999999）']
        row.update(category='单位或档位未对齐', expected_pts_in=None, expected_pts_out=None,
                   reason='官方分 2K/768P 等多档+输入素材费；模荐单点。数字接近 2K 档。',
                   official_cny_in=0.8, official_unit='元/秒')
        results.append(row)
        continue

    # Seedream multi pixel tiers
    if name == 'doubao-seedream-5-0-pro-260628':
        exp = 0.60 * CNY_TO_PTS  # 12
        if eq(mi, exp):
            cat = '单位或档位未对齐'  # still multi-tier
            note = f'数字精确对齐 P>2.61M 输出0.60→12，但官方还有 P≤2.61M 0.30 及图层拆分档，模荐单点未展开'
        elif nearly(mi, exp, 0.15):
            cat = '仅展示四舍五入'
            note = f'应对齐 P>2.61M：0.60×20=12；模荐 {mi}（model_price={m.get("model_price")}×140），差来自美元中间列截断；且官方多像素档未展开→同时记单位档位风险'
            # User wants 仅展示四舍五入 separate; also unit issue. Prefer 仅展示四舍五入 with strong note about tiers, AND list under 不可直接改价.
            # Actually: unit not fully aligned. Put 单位或档位未对齐 with rounding note.
            cat = '单位或档位未对齐'
            note = f'模荐 {mi} vs 应 12（0.60×20）。差 0.1 来自 model_price=0.085 截断（0.60/7≈0.085714→×140=12）。且官方多像素/场景档，模荐单点。'
        else:
            cat = '差异'
            note = f'模荐 {mi} vs 应 12'
        row.update(category=cat, expected_pts_in=12, expected_pts_out=None,
                   official_cny_in=0.60, reason=note)
        results.append(row)
        continue

    # Tiered text models: if multi_tier and not deepseek peak/idle → 单位或档位未对齐 when single point,
    # but still report whether numbers match the cited tier.
    multi = off.get('multi_tier') and not deepseek_peak_idle

    # Compare numbers to cited tier
    in_exact = eq(mi, exp_i) if exp_i is not None else (mi is None)
    out_exact = eq(mo, exp_o) if exp_o is not None else True
    # allow out None vs 0 for embedding-like
    if exp_o is None and mo in (0, None):
        out_exact = True
    in_round = nearly(mi, exp_i) if exp_i is not None else False
    out_round = nearly(mo, exp_o) if exp_o is not None else False

    # Official $ check for quota_type 0: usd should be cny/7
    usd_notes = []
    if m['quota_type'] == 0 and cin is not None and usd_in is not None:
        expect_usd_in = cin / 7
        if abs(usd_in - expect_usd_in) > 1e-6:
            usd_notes.append(f'Official$ in {usd_in} vs CNY/7={expect_usd_in}')
    if m['quota_type'] == 0 and cout is not None and usd_out is not None:
        expect_usd_out = cout / 7
        if abs(usd_out - expect_usd_out) > 1e-6:
            usd_notes.append(f'Official$ out {usd_out} vs CNY/7={expect_usd_out}')

    row['expected_pts_in'] = exp_i
    row['expected_pts_out'] = exp_o
    row['official_cny_in'] = cin
    row['official_cny_out'] = cout

    if multi:
        if in_exact and out_exact:
            row.update(category='单位或档位未对齐',
                       reason=f'数字对齐所引档「{off.get("tier")}」：{cin}/{cout}→{exp_i}/{exp_o}；但官方另有档位未在模荐展开。{off.get("tiers_note") or ""}')
        elif in_round or out_round:
            row.update(category='单位或档位未对齐',
                       reason=f'所引档「{off.get("tier")}」应 {exp_i}/{exp_o}，模荐 {mi}/{mo}，差属四舍五入量级；且官方多档未展开。{off.get("tiers_note") or ""}')
        else:
            row.update(category='单位或档位未对齐',
                       reason=f'官方多档；所引档应 {exp_i}/{exp_o}，模荐 {mi}/{mo} 亦不完全对齐。{off.get("tiers_note") or ""}')
        results.append(row)
        continue

    # Single-tier (or deepseek idle as directory)
    if in_exact and out_exact:
        if usd_notes:
            row.update(category='仅展示四舍五入',
                       reason='积分与人民币×20精确一致；' + '；'.join(usd_notes))
        else:
            # Check if pts came via float path that still equals
            row.update(category='完全一致', reason=off.get('note') or '')
    elif (in_exact or in_round or eq(mi, exp_i)) and (out_exact or out_round or (exp_o is None)) and (in_round or out_round or nearly(mi, exp_i) or nearly(mo, exp_o if exp_o else 0)):
        # rounding path
        row.update(category='仅展示四舍五入',
                   reason=f'应 {exp_i}/{exp_o}（CNY {cin}/{cout}×20）；模荐 {mi}/{mo}；'
                          f'model_price={m.get("model_price")} completion_ratio={m.get("completion_ratio")}；'
                          f'差额可归因于美元中间列/浮点截断')
    elif in_exact and not out_exact:
        row.update(category='差异',
                   reason=f'输入对齐 {mi}=={exp_i}；输出模荐 {mo} ≠ 应 {exp_o}（CNY out {cout}×20）')
    else:
        row.update(category='差异',
                   reason=f'单位档位按「{off.get("tier")}」对齐后数字不同：模荐 {mi}/{mo} vs 应 {exp_i}/{exp_o}')

    # deepseek-v4-flash1 special: already has status diff_candidate handled as normal with vendor None
    if name == 'deepseek-v4-flash1':
        # force 差异 because out 20 vs 80
        row['category'] = '差异'
        row['reason'] = ('vendor_name 缺失；假定 Flash 空闲价。输入 20==20；输出 20≠80。'
                         '差额计算：20-80=-60（第一版误写差额0.0）。疑 completion_ratio=1 配错（应为4）。')

    results.append(row)

# Stats
from collections import Counter
stats = Counter(r['category'] for r in results)
assert len(results) == 113, len(results)

# V1 false consistent scan
v1_false = []
for r in results:
    if r.get('v1_category') == '一致' and r['category'] != '完全一致':
        v1_false.append(r)

# Save raw
raw_path = SNAP / 'reconciliation-v2-raw.json'
with open(raw_path, 'w') as f:
    json.dump(results, f, ensure_ascii=False, indent=2, default=str)

print('STATS', dict(stats))
print('V1_FALSE_CONSISTENT', len(v1_false))
for r in sorted(v1_false, key=lambda x: x['model']):
    print(f"  {r['model']}: v1一致 → v2 {r['category']} | mj {r['mojian_pts_in']}/{r['mojian_pts_out']} exp {r.get('expected_pts_in')}/{r.get('expected_pts_out')}")

print('\nBY_CAT')
for cat in sorted(stats):
    print(f'\n## {cat} ({stats[cat]})')
    for r in sorted([x for x in results if x['category']==cat], key=lambda x: (x.get('vendor') or '', x['model'])):
        print(f"- {r.get('vendor')}|{r['model']}: mj={r['mojian_pts_in']}/{r['mojian_pts_out']} exp={r.get('expected_pts_in')}/{r.get('expected_pts_out')} | {(r.get('reason') or '')[:100]}")
