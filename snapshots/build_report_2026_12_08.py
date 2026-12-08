# -*- coding: utf-8 -*-
import json, html, re, runpy, io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path('/workspace/mojian-price-sync/snapshots/classify_2026_12_08.py')
BASE = g['BASE']; mj = g['mj']; URL = g['URL']; short = g['short']; fmt = g['fmt']; mj_pts = g['mj_pts']
EXACT, ROUND, HOLD, PENDING, UNSEEN, REROUTE, NEW = g['EXACT'], g['ROUND'], g['HOLD'], g['PENDING'], g['UNSEEN'], g['REROUTE'], g['NEW']
TOPVER = g['TOPVER']
E = html.escape
def vend(n): return mj[n].get('vendor_name') or '〈缺失〉'
VORDER = ['阿里巴巴', '智谱', 'MiniMax', 'DeepSeek', '字节跳动', 'Wafer']
def vkey(n):
    v = vend(n)
    return (VORDER.index(v) if v in VORDER else 9, n.lower())

C_DIFF, C_HOLD, C_PEND, C_UNSEEN, C_RER, C_ROUND, C_EXACT = 0, len(HOLD), len(PENDING), len(UNSEEN), len(REROUTE), len(ROUND), len(EXACT)
C_PEND_ALL = C_PEND + C_UNSEEN
C_REF = C_ROUND + C_EXACT
TOTAL = len(mj)
assert C_DIFF + C_HOLD + C_PEND_ALL + C_RER + C_REF == TOTAL

def src(v):
    u = URL[v]
    return f'<div class="src sub"><a href="{u}">{E(short(u))}</a></div>'
def name_cell(n, v=None, extra=''):
    v = v or vend(n)
    return f'<td class="model-name">{E(n)}<div class="sub">{E(v)}</div>{extra}</td>'
def exp_pts(ci, co, n=None):
    def one(c):
        try: return fmt(round(float(c) * 20, 4))
        except: return '—'
    a, b = one(ci), one(co)
    if n == 'speech-2.8-hd': a = '7000'
    return f'{a} / {b}'

hold_rows = []
for n in sorted(HOLD, key=vkey):
    off, unit, tiers, note, exp = HOLD[n]
    flag = '<div class="sub"><strong>相对昨日：模荐计费结构变化</strong></div>' if n == 'doubao-seedance-2-0-260128' else ''
    hold_rows.append(f'<tr>{name_cell(n, extra=flag)}<td class="num">{E(mj_pts(n))}</td><td>{E(off)}<div class="sub">{E(unit)} · {E(tiers)}</div></td><td class="num">{E(exp)}</td><td><div>{E(note)}</div>{src(vend(n))}</td></tr>')
pend_rows = []
for n, (v, off, unit, note) in PENDING.items():
    pend_rows.append(f'<tr>{name_cell(n, v)}<td class="num">{E(mj_pts(n))}</td><td>{E(off)}<div class="sub">{E(unit)}</div></td><td class="num">— / —</td><td><div>{E(note)}</div>{src(v)}</td></tr>')
unseen_rows = []
for n, (v, note) in sorted(UNSEEN.items(), key=lambda kv: vkey(kv[0])):
    unseen_rows.append(f'<tr>{name_cell(n, v)}<td class="num">{E(mj_pts(n))}</td><td><div>{E(note)}</div></td><td>{src(v)}</td></tr>')
rer_rows = []
for n, note in REROUTE.items():
    rer_rows.append(f'<tr>{name_cell(n)}<td class="num">{E(mj_pts(n))}</td><td><div>{E(note)}</div></td><td>{src("DeepSeek")}</td></tr>')
new_rows = []
for n, v, off, exp, u, tag in NEW:
    new_rows.append(f'<tr><td class="model-name">{E(n)}<div class="sub">{E(v)}</div></td><td>{E(off)}</td><td class="num">{E(exp)}</td><td><div class="sub">{E(tag)}</div><div class="src sub"><a href="{u}">{E(short(u))}</a></div></td></tr>')
round_rows = []
for n, (ci, co, unit, tier, e, plaza) in sorted(ROUND.items(), key=lambda kv: vkey(kv[0])):
    m = mj[n]
    api = fmt(m.get('suidian_unit_price'))
    round_rows.append(f'<tr>{name_cell(n)}<td class="num">{E(api)} / —</td><td>{E(ci)} / {E(co)}<div class="sub">{E(unit)} · {E(tier)}</div></td><td class="num">{E(e)} / —</td><td><div>接口积分 {E(api)}；模型广场展示 {E(plaza)}（美元中间列 model_price={m.get("model_price")}×140）。不要当涨跌价改。</div>{src(vend(n))}</td></tr>')
exact_rows = []
for n in sorted(EXACT, key=vkey):
    ci, co, unit, tier = EXACT[n]
    exact_rows.append(f'<tr>{name_cell(n)}<td class="num">{E(mj_pts(n))}</td><td>{E(ci)} / {E(co)}<div class="sub">{E(unit)} · {E(tier)}</div></td><td class="num">{E(exp_pts(ci, co, n))}</td><td>{src(vend(n))}</td></tr>')

T5 = '<table><thead><tr><th>模型</th><th class="num">模荐现积分</th><th>官方人民币 · 单位</th><th class="num">应为积分</th><th>说明</th></tr></thead><tbody>'
T4P = '<table><thead><tr><th>模型</th><th class="num">模荐现积分</th><th>说明</th><th>来源</th></tr></thead><tbody>'
T4N = '<table><thead><tr><th>模型</th><th>官方人民币 · 单位</th><th class="num">应算积分</th><th>备注 · 来源</th></tr></thead><tbody>'

tpl = open(f'{BASE}/templates/daily-report.html', encoding='utf-8').read()
style = tpl[tpl.find('<style>'):tpl.find('</style>') + len('</style>')]

delta = '''
<section id="delta">
  <h2>相对昨日（2026-12-07）</h2>
  <p class="lead">对照昨日 16:30 模荐接口快照与昨日下午分厂商精核（定稿口径）。</p>
  <table><thead><tr><th>侧</th><th>变化</th><th>影响</th></tr></thead><tbody>
  <tr><td>模荐</td><td>上架 113 → 112：<span class="model-name">deepseek-v4-flash1</span>（vendor 为空）已不在接口中</td><td>昨日唯一「建议改价」项随之消失。今日建议改价 0 条。</td></tr>
  <tr><td>模荐</td><td><span class="model-name">doubao-seedance-2-0-260128</span>：分档表达式（1080p 46/28；4K 26/16）被移除，改为按 token 单点，输入/输出各 920 积分/百万 tokens（=46 元/M token）</td><td>仍为「单位或档位未对齐」：官方 Seedance-2.0 按分辨率 × 是否含输入视频分 6 档（46/28、51/31、26/16）。920 只对上 480p/720p 不含输入视频一档。</td></tr>
  <tr><td>官方 · 阿里云百炼</td><td>新增「HappyWan-视频生成」章节（happywan、happywan-prime，按秒、分分辨率）；新加坡地域表补一行 qwen4-max「全球」10/30；qwen-image-3.0、qwen3.8-omni-flash 补地域行；wan3.0-video 单元格补写「元/秒」</td><td>在架模型的官方数字没有变化。HappyWan 列入「官方上新」。</td></tr>
  <tr><td>官方 · 火山方舟</td><td>页内最近更新 2026.12.05 23:28:14 → 2026.12.07 17:02:44；只有排版与小数位格式变化（如 3.2 → 3.20）</td><td>价格数字不变。</td></tr>
  <tr><td>官方 · 智谱 / MiniMax / DeepSeek</td><td>正文与昨日一致</td><td>无变化。</td></tr>
  </tbody></table>
</section>
'''

body = f'''
<header>
  <p class="kicker">MOJIAN · PRICE RECONCILIATION</p>
  <h1>模荐经纬 · 价格对账日报</h1>
  <p class="meta">日期 2026-12-08（Asia/Shanghai） · 待人审、尚未生效 · 沿用 2026-12-07 下午定稿严格分类</p>
  <p class="today">今天需要人审改价 <em>0 条</em>。今日无建议改价。</p>
  <nav class="nav">
    <a href="#change">建议改价 {C_DIFF}</a>
    <a href="#delta">相对昨日</a>
    <a href="#hold">不可直接改价 {C_HOLD}</a>
    <a href="#pending">待确认 {C_PEND_ALL}</a>
    <a href="#reroute">已改路由 {C_RER}</a>
    <a href="#new">官方上新 {len(NEW)}</a>
    <a href="#ref">备查 {C_REF}</a>
  </nav>
</header>

<section class="use" id="guide">
  <h2 style="margin-top:0;">怎么用</h2>
  <ol>
    <li>先看「建议改价」。只有单位、档位和官方人民币都已对齐、数字还不同的，才会出现在这里。点头「可以同步」后，再出可粘贴更新块。</li>
    <li>「不可直接改价」是官方多档或按秒、模荐却是单点，先不要改数字。</li>
    <li>「待确认 / 公开价目未见」还缺一手依据；公开页找不到，不等于已经下线。</li>
    <li>「备查」里的完全一致和四舍五入只需抽查。四舍五入不要当涨跌价改。</li>
  </ol>
</section>

<section class="block-warn" id="change">
  <p class="tagline">NEEDS REVIEW</p>
  <h2 style="margin-top:0;border:0;padding-bottom:0;">建议改价（{C_DIFF}）</h2>
  <p class="lead">今日无建议改价。昨日唯一一项 <span class="model-name">deepseek-v4-flash1</span>（输出 20 → 80）所在条目今日已不在模荐接口中，不再列入。其余在架模型中，没有「单位、档位、官方人民币都已对齐，只差数字」的项。</p>
</section>
{delta}
<section id="hold">
  <h2>不可直接改价（{C_HOLD}）</h2>
  <p class="lead">官方价是多档、按秒或按分辨率，模荐是单点积分。要对齐计费单位后再谈改价。「应为积分」只写模荐所对齐的那一档，不代表建议改价。</p>
  {T5}{''.join(hold_rows)}</tbody></table>
</section>

<section id="pending">
  <h2>待确认（{C_PEND_ALL}）</h2>
  <p class="lead">还缺一手官方价，或公开价目页上找不到。后者不得写成已确认下线。</p>
  <h3>计费口径不清（{C_PEND}）</h3>
  {T5}{''.join(pend_rows)}</tbody></table>
  <h3>公开价目未见（{C_UNSEEN}）</h3>
  {T4P}{''.join(unseen_rows)}</tbody></table>
</section>

<section id="reroute">
  <h2>已改路由（{C_RER}）</h2>
  <p class="lead">官方声明旧名仍可调用，但已路由到新模型。建议保留别名并标注路由，不必改价。</p>
  {T4P}{''.join(rer_rows)}</tbody></table>
</section>

<section id="new">
  <h2>官方已上新、模荐未上架（{len(NEW)}）</h2>
  <p class="lead">只列已对照厂商中、与在架产品线对应的主力新模型。是否上架由 Mateo 决定。</p>
  {T4N}{''.join(new_rows)}</tbody></table>
</section>

<section id="ref">
  <h2>备查</h2>
  <p class="lead">换算口径固定：¥1 = 20 积分， $1 = 140 积分。积分按官方人民币原价 × 20。展示用 Official $ 不反推。DeepSeek 目录对齐空闲时段价，高峰为 2 倍，另注不覆盖。</p>
  <details>
    <summary>仅展示四舍五入（{C_ROUND}）· 积分与应算值有微小舍入差，不要当涨跌价改</summary>
    {T5}{''.join(round_rows)}</tbody></table>
  </details>
  <details>
    <summary>完全一致（{C_EXACT}）· 积分等于官方人民币原价 × 20</summary>
    {T5}{''.join(exact_rows)}</tbody></table>
  </details>
</section>

<footer>
  <p>抓取 2026-12-08 08:31–08:32 Asia/Shanghai · pricing_version <span class="mono">{E(TOPVER)}</span>（与昨日相同） · 上架 {TOTAL} 个模型（昨日 113）。</p>
  <p>主要来源：<a href="{URL['阿里巴巴']}">阿里云百炼</a> · <a href="{URL['智谱']}">智谱</a> · <a href="{URL['MiniMax']}">MiniMax 国内</a> · <a href="{URL['DeepSeek']}">DeepSeek</a> · <a href="{URL['字节跳动']}">火山方舟模型价格</a>（页内最近更新 2026.12.07 17:02:44）。Wafer 名下 Seedream 以火山方舟为官方价。</p>
  <p>性质：对账日报，待人审、尚未生效。未登录后台、未改生产价、未发布。</p>
</footer>
'''
doc = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>模荐经纬 · 价格对账日报 · 2026-12-08</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;600&family=Noto+Serif+SC:wght@400;500;600&display=swap" rel="stylesheet" />
{style}
</head>
<body>
<main class="wrap">
{body}
</main>
</body>
</html>
'''
open(f'{BASE}/reports/2026-12-08-daily-report.html', 'w', encoding='utf-8').write(doc)
print('html written', len(doc))

L = []
L.append('# 模荐经纬价格对账报告（严格分类 · 2026-12-08）\n')
L.append('> **性质**：对账 + 建议清单，**待人审，尚未生效**。未登录后台、未改生产价、未发布。\n')
L.append(f'> 抓取：2026-12-08 08:31–08:32 Asia/Shanghai；模荐接口 pricing_version `{TOPVER}`（与昨日相同）；上架 {TOTAL} 个模型（昨日 113）。分类口径沿用 2026-12-07 下午分厂商精核定稿。\n')
L.append('\n## 1. 摘要\n')
L.append('| 严格分类 | 今日 | 昨日（下午定稿） |\n| --- | ---: | ---: |')
L.append(f'| 建议改价（差异） | {C_DIFF} | 1 |')
L.append(f'| 完全一致 | {C_EXACT} | 49 |')
L.append(f'| 仅展示四舍五入 | {C_ROUND} | 7 |')
L.append(f'| 单位或档位未对齐 | {C_HOLD} | 44 |')
L.append(f'| 待确认（计费口径不清） | {C_PEND} | 1 |')
L.append(f'| 公开价目未见·待确认 | {C_UNSEEN} | 9 |')
L.append(f'| 在架但官方已改路由 | {C_RER} | 2 |')
L.append(f'| **合计** | **{TOTAL}** | **113** |\n')
L.append('换算：¥1 = 20 积分，$1 = 140 积分（固定 1:7）。积分核对优先「官方人民币原价 × 20」。展示 Official $ 不反推。\n')
L.append('\n## 2. 相对昨日变化\n')
L.append('- **模荐**：`deepseek-v4-flash1`（vendor 为空）已不在接口中，上架 113 → 112。昨日唯一建议改价项随之消失。')
L.append('- **模荐**：`doubao-seedance-2-0-260128` 计费结构变化——昨日 `billing_mode=tiered_expr`，分档 1080p 无视频入 46 / 有视频入 28、4K 26 / 16；今日分档表达式移除，`quota_type=0`，输入/输出各 **920 积分/百万 tokens**（Official $ 6.571429；920÷20=46 元/M token）。官方 Seedance-2.0：480p/720p 46/28、1080p 51/31、4K 26/16（元/M token，输入不含/包含视频）。920 只对上 480p/720p 不含输入视频一档。仍归「单位或档位未对齐」。')
L.append('- **阿里云百炼**：新增「HappyWan-视频生成」章节（happywan、happywan-prime，华北2北京 元/秒：happywan 0.3/0.6/1.2；happywan-prime 输出 0.45/0.9/1.8、输入 0.27/0.54/1.08）。另有地域补充行（新加坡地域表补 qwen4-max「全球」10/30；qwen-image-3.0、qwen3.8-omni-flash 补地域行），wan3.0-video 单元格补写「元/秒」。在架模型官方数字无变化。')
L.append('- **火山方舟**：页内最近更新 2026.12.05 23:28:14 → 2026.12.07 17:02:44；仅排版与小数位格式变化，价格数字不变。')
L.append('- **智谱 / MiniMax 国内 / DeepSeek**：正文与昨日一致。\n')
L.append('\n## 3. 建议改价（0）\n\n今日无建议改价。\n')
L.append(f'\n## 4. 不可直接改价 · 单位或档位未对齐（{C_HOLD}）\n')
L.append('| 厂商 | 模型 | 模荐现积分 | 官方人民币 | 单位 · 档位 | 说明 |\n| --- | --- | --- | --- | --- | --- |')
for n in sorted(HOLD, key=vkey):
    off, unit, tiers, note, exp = HOLD[n]
    L.append(f'| {vend(n)} | `{n}` | {mj_pts(n)} | {off} | {unit} · {tiers} | {note} |')
L.append(f'\n## 5. 待确认（{C_PEND_ALL}）\n')
L.append(f'\n### 5.1 计费口径不清（{C_PEND}）\n')
for n, (v, off, unit, note) in PENDING.items():
    L.append(f'- `{n}`（{v}）：模荐 {mj_pts(n)}；官方 {off} {unit}。{note}。来源 {URL[v]}')
L.append(f'\n### 5.2 公开价目未见·待确认（{C_UNSEEN}）\n')
for n, (v, note) in sorted(UNSEEN.items(), key=lambda kv: vkey(kv[0])):
    L.append(f'- `{n}`（{v}）：模荐 {mj_pts(n)}。{note}。来源 {URL[v]}')
L.append(f'\n## 6. 在架但官方已改路由（{C_RER}）\n')
for n, note in REROUTE.items():
    L.append(f'- `{n}`（DeepSeek）：{note}。来源 {URL["DeepSeek"]}')
L.append(f'\n## 7. 官方已上新、模荐未上架（{len(NEW)}）\n')
L.append('| 模型 | 厂商 | 官方人民币 · 单位 | 应算积分 | 备注 | 来源 |\n| --- | --- | --- | --- | --- | --- |')
for n, v, off, exp, u, tag in NEW:
    L.append(f'| {n} | {v} | {off} | {exp} | {tag} | {u} |')
L.append(f'\n## 8. 备查\n\n### 8.1 仅展示四舍五入（{C_ROUND}）\n')
for n, (ci, co, unit, tier, e, plaza) in sorted(ROUND.items(), key=lambda kv: vkey(kv[0])):
    m = mj[n]
    L.append(f'- `{n}`（{vend(n)}）：官方 {ci} {unit} → 应 {e} 积分；接口积分 {fmt(m.get("suidian_unit_price"))}；模型广场展示 {plaza}（model_price={m.get("model_price")}×140）。不要当涨跌价改。')
L.append(f'\n### 8.2 完全一致（{C_EXACT}）\n')
for n in sorted(EXACT, key=vkey):
    ci, co, unit, tier = EXACT[n]
    L.append(f'- {vend(n)} / `{n}`：模荐 {mj_pts(n)} ↔ 官方 {ci} / {co} {unit} → {exp_pts(ci, co, n)}（{tier}）')
L.append('\n## 9. 抓取完整度\n')
L.append('| 来源 | URL | 今日快照 | 状态 |\n| --- | --- | --- | --- |')
L.append('| 模荐接口 | https://modelrec.net/api/pricing | snapshots/2026-12-08/mojian-pricing.json | 可用，112 个模型 |')
L.append(f'| 阿里云百炼 | {URL["阿里巴巴"]} | snapshots/2026-12-08/aliyun-model-pricing.html/.txt | 可用 |')
L.append(f'| 智谱 | {URL["智谱"]} | snapshots/2026-12-08/zhipu-pricing.html/.txt | 可用，正文同昨日 |')
L.append(f'| MiniMax 国内 | {URL["MiniMax"]} | snapshots/2026-12-08/minimax-cn-pricing.html/.txt | 可用，正文同昨日 |')
L.append(f'| DeepSeek | {URL["DeepSeek"]} | snapshots/2026-12-08/deepseek-pricing.html/.txt | 可用，与昨日文件逐字节一致 |')
L.append(f'| 火山方舟 | {URL["字节跳动"]} | snapshots/2026-12-08/volcengine-ark-pricing.html/.txt | 可用；页内更新 2026.12.07 17:02:44 |')
L.append('\n## 10. 红线回执\n')
L.append('- 未编造官方价；找不到或映射不定 → 待确认 / 公开价目未见。')
L.append('- 第三方 Wafer 不作一手来源；Seedream 以火山方舟为准。')
L.append('- 折扣（如 qwen3.7-plus 限时8折、MiniMax-M3 永久五折）只标注，对账用目录原价。')
L.append('- 峰谷 / 阶梯 / 缓存 / 按张秒次分项写清，不压成一个数。')
L.append('- 未经 Mateo「可以同步」，不把建议写成已生效官网价。')
open(f'{BASE}/reports/2026-12-08-reconciliation.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')

S = []
S.append('# 建议同步清单（2026-12-08 · 待人审，尚未生效）\n')
S.append('> 只含「单位 + 档位 + 官方人民币」均已确认、且数字不同的项。其余一律放「不可直接改价」。\n')
S.append('\n## A. 可建议改价\n\n**今日无建议改价（0 条）。** 无可粘贴更新块。\n')
S.append('昨日唯一一项 `deepseek-v4-flash1`（输出 20 → 80，疑 completion_ratio=1 应为 4，vendor 为空）今日已不在模荐接口中，故不再列入。如该条目在后台仍存在，请 Mateo 确认是否已下架。\n')
S.append('\n## B. 不可直接改价（不进可粘贴清单）\n')
S.append(f'- 单位或档位未对齐 {C_HOLD} 项（含 Seedance 今日由分档改单点 920/920）')
S.append(f'- 仅展示四舍五入 {C_ROUND} 项')
S.append(f'- 待确认 / 公开价目未见 {C_PEND_ALL} 项')
S.append(f'- 已改路由 {C_RER} 项（价已对齐，只建议标注路由）\n')
S.append('详见 `reports/2026-12-08-reconciliation.md`。\n')
S.append('\n## C. 明确不做的事\n\n- 不登录后台、不改生产价、不发公告、不产生费用。\n- 不把「公开价目未见」写成「已下线」。\n- 不把四舍五入差当成必须改价。\n')
open(f'{BASE}/reports/2026-12-08-suggested-sync.md', 'w', encoding='utf-8').write('\n'.join(S))
print('md written')
