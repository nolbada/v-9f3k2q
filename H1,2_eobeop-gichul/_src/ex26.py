import pdfplumber,glob,re
CIR='①②③④⑤'
def ext(pat,pi=4,xmax=420):
    f=glob.glob('/mnt/user-data/uploads/'+pat+'*')[0]
    with pdfplumber.open(f) as pdf:
        pg=pdf.pages[pi]
        ws=[w for w in pg.extract_words(keep_blank_chars=False,use_text_flow=False) if w['x1']<xmax+5 and w['x0']<xmax and 150<w['top']]
        # end: top of "30." word
        end=min([w['top'] for w in ws if w['text'].startswith('30.')]+[9999])
        ws=[w for w in ws if w['top']<end-1]
        segs=[]
        for l in pg.lines: 
            if abs(l['top']-l['bottom'])<1.5: segs.append((l['x0'],l['x1'],l['top']))
        for r in pg.rects:
            if r['height']<2 and r['width']>8: segs.append((r['x0'],r['x1'],r['top']))
        def ul(w):
            for x0,x1,t in segs:
                if -2.5<=t-w['bottom']<=6 and min(x1,w['x1'])-max(x0,w['x0'])>0.4*(w['x1']-w['x0']): return True
            return False
        # lines
        ws.sort(key=lambda w:w['top'])
        lines=[];cur=[]
        for w in ws:
            if cur and w['top']-cur[0]['top']>5: lines.append(sorted(cur,key=lambda x:x['x0']));cur=[]
            cur.append(w)
        if cur: lines.append(sorted(cur,key=lambda x:x['x0']))
        out=[]
        for l in lines:
            parts=[];prev=False
            l2=[]
            for w in l:
                if l2 and re.match(r'^[①②③④⑤]$',l2[-1]['text']): 
                    p=l2.pop();w=dict(w);w['text']=p['text']+w['text'];w['x0']=min(w['x0'],p['x0'])
                    w['circ']=True
                l2.append(w)
            for w in l2:
                u=ul(w)
                t=w['text']
                if re.match(r'^[①②③④⑤]',t) and len(t)>1:
                    c,rest=t[0],t[1:]
                    # underline test on the rest only
                    w2=dict(w);w2['x0']=w['x1']-(w['x1']-w['x0'])*len(rest)/len(t)
                    u=ul(w2)
                    if u: parts.append(c+'<u>'+rest+'</u>');prev=False;continue
                    parts.append(t);prev=False;continue
                if u and prev: parts[-1]=parts[-1][:-4]+' '+t+'</u>'
                elif u: parts.append('<u>'+t+'</u>')
                else: parts.append(t)
                prev=u
            out.append(' '.join(parts))
        return out
if __name__=='__main__':
    import sys
    for l in ext(sys.argv[1]): print(l)
