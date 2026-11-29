import re,json,zipfile,sys
def extract(path):
    z=zipfile.ZipFile(path)
    h=z.read('Contents/header.xml').decode('utf8')
    ul=set()
    for m in re.finditer(r'<hh:charPr id="(\d+)"[^>]*>(.*?)</hh:charPr>',h,flags=re.S):
        if re.search(r'<hh:underline type="BOTTOM"',m.group(2)): ul.add(m.group(1))
    paras=[]
    for n in sorted(z.namelist()):
        if not re.match(r'Contents/section\d+\.xml',n): continue
        x=z.read(n).decode('utf8')
        for p in re.findall(r'<hp:p\b.*?</hp:p>',x,flags=re.S):
            out=''
            for m in re.finditer(r'<hp:run charPrIDRef="(\d+)">(.*?)</hp:run>',p,flags=re.S):
                t=''.join(re.findall(r'<hp:t[^>]*>(.*?)</hp:t>',m.group(2),flags=re.S))
                t=re.sub(r'<[^>]+>','',t).replace('­','')
                if m.group(1) in ul and t.strip(): t='<u>'+t+'</u>'
                out+=t
            out=re.sub(r'\s+',' ',out).strip()
            if out: paras.append(out)
    return paras
if __name__=='__main__':
    import glob
    for k,pat in (('g1a','645cf207*'),('g1b','c6fe7ac1*'),('g2a','ea7a47d5*')):
        f=glob.glob('/mnt/user-data/uploads/'+pat)[0]
        P=extract(f);json.dump(P,open(k+'.json','w'),ensure_ascii=False)
        idx=[i for i,x in enumerate(P) if re.fullmatch(r'20\d\d_\d+월_고\d_\S+_\d+',x)]
        print(k,len(P),len(idx))
