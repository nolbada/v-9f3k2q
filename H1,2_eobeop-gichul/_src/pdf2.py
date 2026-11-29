import pdfplumber,re,glob,json
CIR='①②③④⑤'
def lines_of(words,tol=2.5):
    words=sorted(words,key=lambda w:(round(w['top']/tol),w['x0']))
    rows=[];
    for w in sorted(words,key=lambda w:(w['top'],w['x0'])):
        if rows and abs(rows[-1][0]-w['top'])<tol: rows[-1][1].append(w)
        else: rows.append([w['top'],[w]])
    return [(t,sorted(ws,key=lambda w:w['x0'])) for t,ws in rows]
def mark_underlines(pg,words):
    hl=[l for l in pg.lines if abs(l['top']-l['bottom'])<1 and 3<l['x1']-l['x0']<300 and l['x0']>50 and l['x1']<390]
    for w in words: w['u']=False
    for l in hl:
        for w in words:
            if w['x0']<385 and -2.5<=l['top']-w['bottom']<=4.5:
                ov=min(w['x1'],l['x1'])-max(w['x0'],l['x0'])
                if ov>0.25*(w['x1']-w['x0']): w['u']=True
def wtext(w):
    t=w['text']
    if w.get('u'):
        m=re.match(r'^([①②③④⑤]?)(.*)$',t)
        return m.group(1)+('<u>'+m.group(2)+'</u>' if m.group(2) else '')
    return t
def join_u(txt): return re.sub(r'</u> <u>',' ',txt)
def parse_pdf(path,right_x=388):
    items=[]
    with pdfplumber.open(path) as pdf:
        pages=[]
        for pg in pdf.pages:
            ws=pg.extract_words(keep_blank_chars=False,use_text_flow=False)
            mark_underlines(pg,ws)
            pages.append(ws)
    # flatten blocks across pages: list of (page, tagword) 
    blocks=[]
    for pi,ws in enumerate(pages):
        tags=[w for w in ws if re.fullmatch(r'20\d\d_\d+월_고\d_\S+_\d+',w['text']) and w['x0']<385]
        tags.sort(key=lambda w:w['top'])
        for k,tg in enumerate(tags):
            top=tg['top']-1;bot=tags[k+1]['top']-1 if k+1<len(tags) else 800
            blocks.append((pi,tg['text'],top,bot))
    return pages,blocks
if __name__=='__main__':
    f=glob.glob('/mnt/user-data/uploads/071f9aa2*.pdf')[0]
    pages,blocks=parse_pdf(f)
    print(len(blocks),[b[1] for b in blocks])

HAN=re.compile(r'[가-힣]')
def build_item(pages,blk,right_x=388,colsplit=385):
    pi,tag,top,bot=blk
    ws=[w for w in pages[pi] if top<=w['top']<bot]
    left=[w for w in ws if w['x0']<colsplit]
    LL=lines_of(left)
    # skip tag line
    LL=[(t,l) for t,l in LL if l[0]['text']!=tag]
    it=dict(tag=tag,instr='',ans=None,tr='',expl='',voc=[],text='',notes=[],choices=[],ch=None)
    i=0;instr=[]
    # instruction: first line starts with N.
    while i<len(LL) and (not instr or HAN.search(' '.join(w['text'] for w in LL[i][1])) and not re.match(r'^[A-Za-z]',LL[i][1][0]['text'])):
        txt=' '.join(w['text'] for w in LL[i][1]); instr.append(txt); i+=1
        if '?' in txt: break
    it['instr']=re.sub(r'^\d+\.\s*','',' '.join(instr)).replace('? ','?').strip()
    pas=[];vstart=None
    while i<len(LL):
        t,l=LL[i];txt=' '.join(wtext(w) for w in l)
        if HAN.search(txt) or txt.startswith('*'): vstart=t;break
        pas.append((t,l,txt));i+=1
    # choices lines
    text_lines=[];choices=[]
    for t,l,txt in pas:
        if re.match(r'^\(A\)\s+\(B\)\s+\(C\)',txt): continue
        m=re.match(r'^([①②③④⑤])\s+(\S.*)$',txt)
        if m and len(l)<=8 and not any(w.get('u') for w in l) and len(re.findall(r'[A-Za-z]+',txt))<=8 and text_lines and re.match(r'^[①②③④⑤]\s',txt):
            choices.append((CIR.index(m.group(1))+1,m.group(2)));continue
        text_lines.append(txt)
    it['text']=join_u(' '.join(text_lines))
    it['text']=re.sub(r'(?<=[a-z])- (?=[a-z])','-',it['text'])
    it['choices']=choices
    it['kind']='abc' if re.search(r'\(A\)\s*\[',it['text']) else 'ul'
    # vocab zone
    chtops=set()
    if vstart is not None:
        for t,l in LL:
            if t>=vstart-1:
                tx=' '.join(w['text'] for w in l)
                m=re.match(r'^([①②③④⑤])\s+([A-Za-z].*)$',tx)
                if m and not HAN.search(tx) and len(l)<=7 and not it['choices']+[] == None:
                    it['choices'].append((CIR.index(m.group(1))+1,m.group(2)));chtops.add(t)
        if len(it['choices'])<5 and it['kind']!='abc': 
            pass
    if vstart is not None:
        vz=[w for w in ws if w['top']>=vstart-1 and not any(abs(w['top']-t)<3 for t in chtops)]
        VL=lines_of(vz,tol=2.0)
        rows=[]
        for t,l in VL:
            cells=[];cur=[l[0]]
            for w in l[1:]:
                if w['x0']-cur[-1]['x1']>14: cells.append(cur);cur=[w]
                else: cur.append(w)
            cells.append(cur)
            rows.append([(c[0]['x0'],' '.join(w['text'] for w in c)) for c in cells])
        wx=[x for r in rows for x,tx in r if re.match(r'^[A-Za-z*~(/]',tx)]
        cols=[]
        for x in sorted(wx):
            if not cols or x-cols[-1][-1]>8: cols.append([x])
            else: cols[-1].append(x)
        cols=[c for c in cols if len(c)>=2]
        cx=[sum(c)/len(c) for c in cols]
        if not cx:
            for r in rows:
                tx=' '.join(t_ for x,t_ in r)
                m=re.match(r'^([①②③④⑤])\s+(\S.*)$',tx)
                if m: it['choices'].append((CIR.index(m.group(1))+1,m.group(2)))
                elif re.match(r'^\(A\)\s+\(B\)',tx): pass
                else: it['notes'].append(tx)
            vz=[]
            rows=[]
        ents={k:[] for k in range(len(cx))}
        def pair(x): 
            ks=[k for k in range(len(cx)) if cx[k]<=x+6]
            return max(ks) if ks else 0
        def add(k,txt):
            for part in re.split(r'\s*/\s+|\s*/(?=[A-Za-z])',txt):
                part=part.strip()
                if not part: continue
                m=re.search(r'[가-힣]',part)
                if re.match(r'^[A-Za-z*~(]',part) and m:
                    i=m.start()
                    # keep leading "(" attached to meaning
                    if part[i-1:i]=='(' : i-=1
                    ents[k].append([part[:i].strip(),part[i:].strip()])
                elif re.match(r'^[A-Za-z*~(]',part) and not m:
                    ents[k].append([part,''])
                else:
                    if ents[k]: ents[k][-1][1]=(ents[k][-1][1]+' '+part).strip()
        for r in rows:
            for x,tx in r: add(pair(x),tx)
        for k in sorted(ents):
            for a_,b_ in ents[k]:
                it['voc'].append((a_.strip(),b_.strip()))
    # right column
    ws2=[w for w in pages[pi] if top-12<=w['top']<bot-12]
    R=[w for w in ws2 if w['x0']>=right_x and (vstart is None or w['top']<vstart-12+11)]
    RL=lines_of(R)
    rt=' '.join(' '.join(w['text'] for w in l) for t,l in RL)
    m=re.search(r'정답\]\s*([①②③④⑤])',rt)
    if m: it['ans']=CIR.index(m.group(1))+1
    m=re.search(r'\[해석\](.*?)(\[해설\]|$)',rt)
    if m: it['tr']=m.group(1).strip()
    else:
        m=re.search(r'정답\]\s*[①②③④⑤]\s*(.*)$',rt)
        if m: it['tr']=re.sub(r'^\[해석\]','',m.group(1)).strip()
    m=re.search(r'\[해설\](.*)$',rt)
    if m: it['expl']=m.group(1).strip()
    return it
