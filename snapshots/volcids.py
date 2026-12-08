import re
def clean(p):
    L=[l.rstrip() for l in open(p,encoding='utf-8')]
    return [re.sub(r'\s+',' ',l).strip() for l in L if l.strip() and l.strip()!='|']
a=clean('/tmp/volc-07s.txt'); b=clean('/tmp/volc-08s.txt')
idre=re.compile(r'^(doubao|Doubao|seed|Seed)',re.I)
for name,L in (('07',a),('08',b)):
    ids=[]
    for l in L:
        if idre.match(l) and len(l)<60:
            if l not in ids: ids.append(l)
    print(name, len(ids))
    print(' | '.join(ids))
