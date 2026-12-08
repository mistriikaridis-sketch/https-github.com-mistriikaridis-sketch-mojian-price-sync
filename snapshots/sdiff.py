import re, difflib
def clean(p):
    L=[l.rstrip() for l in open(p,encoding='utf-8')]
    out=[]
    for l in L:
        s=re.sub(r'\s+',' ',l).strip().strip('|').strip().replace('\u200b','')
        if not s: continue
        s=re.sub(r'[（(](非音频|音频)[)）]', r'(\1)', s)
        def nd(m):
            try: return format(float(m.group(0)),'g')
            except: return m.group(0)
        s=re.sub(r'\d+\.\d+',nd,s)
        out.append(s)
    return out
for v,(p7,p8) in {'volc':('/tmp/volc-07s.txt','/tmp/volc-08s.txt'),'ali':('/tmp/ali-07s.txt','/tmp/ali-08s.txt'),'zp':('/tmp/zp-07s.txt','/tmp/zp-08s.txt'),'mm':('/tmp/mm-07s.txt','/tmp/mm-08s.txt')}.items():
    a=clean(p7); b=clean(p8)
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print('#########',v, len(a), len(b))
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        print(f'-- {tag} 07[{i1}:{i2}] 08[{j1}:{j2}]')
        if i2-i1<40: print('   < '+' / '.join(a[i1:i2])[:1500])
        if j2-j1<60: print('   > '+' / '.join(b[j1:j2])[:2500])
