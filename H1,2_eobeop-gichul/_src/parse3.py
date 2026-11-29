import re,json,glob,sys
sys.path.insert(0,'.')
from ex import extract
CIR='①②③④⑤'
def split_vocab(s):
    out=[]
    for part in re.split(r'\s*[⋅⦁•·]\s*',s):
        part=part.strip()
        if not part: continue
        m=re.search(r'\(?[가-힣]',part)
        if not m: continue
        i=m.start()
        # keep leading '(' with meaning
        out.append((part[:i].strip(),part[i:].strip()))
    return out
def parse(P):
    idx=[i for i,x in enumerate(P) if re.fullmatch(r'20\d\d_\d+월_고\d_\S+_\d+',x)]+[len(P)]
    items=[];bad=[]
    for a,b in zip(idx[:-1],idx[1:]):
        tag=P[a];seg=P[a+1:b]
        it=dict(tag=tag,instr='',ans=None,tr='',expl='',voc=[],text='',notes=[],choices=[])
        textcands=[]
        for s in seg:
            s0=s
            if s.startswith('[해석]'): it['tr']=s[4:].strip();continue
            if s.startswith('[해설]'): it['expl']=s[4:].strip();continue
            if s.startswith('[어휘'): continue
            if s[0] in '⋅⦁•' : it['voc']+=split_vocab(s);continue
            if s.startswith('*') : it['notes'].append(s);continue
            if re.fullmatch(r'\(A\)\s*\(B\)\s*\(C\)',s): continue
            m=re.fullmatch(r'([①②③④⑤])\s*(.*)',s)
            if m and (m.group(2)=='' ) and it['ans'] is None and not it['instr']==''  and False: pass
            if re.fullmatch(r'[①②③④⑤]',s): it['ans']=CIR.index(s)+1;continue
            m=re.match(r'([①②③④⑤])\s*(\S.*)$',s)
            if m and '<u>' not in s and not re.search(r'\w+\s+\w+\s+\w+\s+\w+\s+\w+\s+\w+\s',s):
                it['choices'].append((CIR.index(m.group(1))+1,m.group(2)));continue
            if re.search(r'(어법|고르시오|것은\?)',s) and len(s)<120 and not it['instr']:
                s2=re.sub(r'어법$','',s).strip()
                m=re.search(r'\s*([①②③④⑤])$',s2)
                if m: it['ans']=CIR.index(m.group(1))+1;s2=s2[:m.start()].strip()
                it['instr']=re.sub(r'어법$','',s2).strip();continue
            textcands.append(s)
        # passage = longest candidate with english
        eng=[t for t in textcands if len(re.findall(r'[A-Za-z]',t))>60]
        if eng: it['text']=max(eng,key=len)
        else: bad.append((tag,'no text'))
        it['kind']='abc' if re.search(r'\(A\)\s*\[',it['text']) else 'ul'
        items.append(it)
    return items,bad
def reconstruct(it):
    """abc: choices (num, concatenated string) -> (A,B,C) tuples using the bracket options"""
    opts=[]
    for L in 'ABC':
        m=re.search(r'\(%s\)\s*\[([^\]]+)\]'%L,it['text'])
        opts.append([x.strip() for x in m.group(1).split('/')] if m else [])
    res=[]
    def forms(o): return {o,o.split()[0]} if o else {o}
    for n,s in it['choices']:
        if '……' in s:
            parts=[p.strip() for p in s.split('……')]
            sols=[tuple(parts)] if len(parts)==3 else []
            if sols:
                sols=[tuple(next((o for o in opts[i] if o.split()[0]==parts[i] or o==parts[i]),parts[i]) for i in range(3))]
            res.append((n,sols));continue
        sj=s.replace(' ','')
        sols=[(a,b,c) for a in opts[0] for b in opts[1] for c in opts[2] if (a+b+c).replace(' ','')==sj]
        if len(sols)!=1:
            sols=[]
            for a in opts[0]:
                for b in opts[1]:
                    for c in opts[2]:
                        if any((fa+fb+fc).replace(' ','')==sj for fa in forms(a) for fb in forms(b) for fc in forms(c)) and (a,b,c) not in sols: sols.append((a,b,c))
        res.append((n,sols))
    return opts,res
if __name__=='__main__':
    allitems={}
    for k,pat in (('g1a','645cf207*'),('g1b','c6fe7ac1*'),('g2a','ea7a47d5*'),('g1_24','25754334*'),('g1_25','e42e3a16*')):
        P=extract(glob.glob('/mnt/user-data/uploads/'+pat)[0])
        items,bad=parse(P)
        probs=[]
        for it in items:
            if it['kind']=='abc':
                opts,res=reconstruct(it)
                ok=len(res)==5 and all(len(s)==1 for n,s in res)
                it['ch']=[s[0] for n,s in res] if ok else None
                if not ok: probs.append((it['tag'],'choices',[ (n,len(s)) for n,s in res]))
            if it['ans'] is None: probs.append((it['tag'],'noans'))
            if not it['tr']: probs.append((it['tag'],'notr'))
            if not it['voc']: probs.append((it['tag'],'novoc'))
            if it['kind']=='ul' and len(re.findall('<u>',it['text']))!=5: probs.append((it['tag'],'ul',len(re.findall('<u>',it['text']))))
        allitems[k]=items
        print(k,len(items),'bad',bad,'probs',probs)
    json.dump(allitems,open('items3.json','w'),ensure_ascii=False)
