import re
a=[l.rstrip() for l in open('/tmp/ali-07s.txt',encoding='utf-8')]
b=[l.rstrip() for l in open('/tmp/ali-08s.txt',encoding='utf-8')]
def clean(L): return [re.sub(r'\s+',' ',l).strip() for l in L if l.strip() and l.strip()!='|']
a=clean(a); b=clean(b)
for name,L in (('07',a),('08',b)):
    idx=[i for i,l in enumerate(L) if l=='qwen4-max']
    print(name,'qwen4-max occurrences',len(idx), idx[:10])
i=[i for i,l in enumerate(b) if l=='qwen4-max'][3]
print('--- 08 context around 4th qwen4-max ---')
print('\n'.join(b[i-30:i+25]))
