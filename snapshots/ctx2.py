import re, json
def clean(p):
    L=[l.rstrip() for l in open(p,encoding='utf-8')]
    return [re.sub(r'\s+',' ',l).strip() for l in L if l.strip() and l.strip()!='|']
a=clean('/tmp/ali-07s.txt'); b=clean('/tmp/ali-08s.txt')
for name,L in (('07',a),('08',b)):
    idx=[i for i,l in enumerate(L) if l.lower().startswith('qwen4-max')]
    print('=====',name, idx)
    for i in idx:
        print('  @',i,' :: ',' / '.join(L[i:i+8]))
for name,L in (('07',a),('08',b)):
    idx=[i for i,l in enumerate(L) if 'happywan' in l.lower()]
    print('#####',name,'happywan',len(idx), idx[:3])
    if idx:
        i=idx[0]; print('\n'.join(L[max(0,i-8):i+40]))
