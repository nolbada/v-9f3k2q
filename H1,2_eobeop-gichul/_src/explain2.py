# -*- coding: utf-8 -*-
import re,sys
sys.path.insert(0,'.')
from data_e import D
ANS={1:'③',2:'④',3:'④',4:'②'}
TITLE={1:'2010년 3월 서울 21번',2:'2010년 3월 서울 22번',3:'2010년 6월 부산 21번',4:'2010년 6월 부산 22번'}
def h(s):
    s=s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    return re.sub(r'\{\{(.+?)\}\}',r'<mark>\1</mark>',s)
CSS='''
*{box-sizing:border-box}body{margin:0;background:#f4f6f8;font-family:"Noto Sans CJK KR","Malgun Gothic",sans-serif;font-size:17px;line-height:1.75;color:#222}
.w{max-width:860px;margin:0 auto;padding:14px 14px 80px}
nav{position:sticky;top:0;background:#fff;border-bottom:1px solid #dde;z-index:9;padding:8px 10px;display:flex;gap:8px;flex-wrap:wrap}
nav a{padding:6px 14px;border-radius:20px;background:#eef2ff;color:#2b3a8c;text-decoration:none;font-weight:700;font-size:15px}
mark{background:#fff0a0;padding:0 2px;border-radius:2px}
.hd{margin-top:34px;background:#1f2d5c;color:#fff;border-radius:14px;padding:16px 20px}
.hd h2{margin:0;font-size:20px}.hd .ans{display:inline-block;margin-top:6px;background:#ffd84d;color:#222;font-weight:800;padding:2px 14px;border-radius:14px}
.pt{margin:12px 0;padding:12px 16px;background:#fff;border-left:6px solid #3b5bdb;border-radius:8px;font-weight:700}
h3{margin:26px 0 8px;font-size:18px;color:#1f2d5c;border-bottom:2px solid #c9d3f5;padding-bottom:4px}
.st{background:#fff;border-radius:12px;padding:14px 18px;margin:12px 0;box-shadow:0 1px 3px #0001}
.st .t{font-weight:800;color:#3b5bdb}.st .rule{margin:4px 0 10px}
.ab{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:620px){.ab{grid-template-columns:1fr}}
.ex{border-radius:10px;padding:10px 14px;background:linear-gradient(135deg,#f3f6ff,#e7edff);border:1px solid #cfd8ff}
.ex .l{font-weight:800;color:#3b5bdb}.ex .e{font-family:Gelasio,Georgia,serif;font-size:17px}.ex .k{color:#555;font-size:15px}
.st details{margin-top:10px}.st summary{cursor:pointer;font-weight:700;color:#b36b00;padding:6px 0}.st details .ex{margin-top:6px;background:linear-gradient(135deg,#fff8e6,#ffefc2);border-color:#f0d58a}.tr{margin-top:8px;color:#555;font-size:15px}
.cd{border-radius:12px;padding:10px 16px;margin:8px 0;border:1px solid;position:relative}
.cd.ok{background:linear-gradient(135deg,#eafbe9,#c9f2cb);border-color:#8fd694}
.cd.bad{background:linear-gradient(135deg,#fff0f0,#ffd5d5);border-color:#f0a0a0}
.cd.nm{background:#fff;border-color:#dde}
.cd .bg{position:absolute;right:12px;top:8px;font-size:13px;font-weight:800;padding:1px 10px;border-radius:10px;color:#fff}
.cd.ok .bg{background:#2e9d3a}.cd.bad .bg{background:#d64545}
.cd .w1{font-family:Gelasio,Georgia,serif;font-weight:700;font-size:18px}.cd .ko{color:#777;font-size:15px;margin-left:6px}
.cd .rs{margin-top:4px;padding-left:10px;border-left:3px solid #0003;font-size:16px}
.lab{font-weight:800;margin:14px 0 2px}
.mo{background:#fff;border-radius:12px;padding:12px 18px;margin:10px 0;border-top:4px solid #f0a020}
.mo .t{font-weight:800}.mo .x{margin-top:6px;padding:6px 12px;background:#fff8e6;border-radius:8px}
.mo .x .e{font-family:Gelasio,Georgia,serif}.mo .x .k{color:#555;font-size:15px}
.pr{background:#fff;border-radius:12px;padding:14px 18px;margin:12px 0;border-top:4px solid #2e9d3a}
.pr .e{font-family:Gelasio,Georgia,serif;font-size:18px;font-weight:700}.pr .k{color:#555}
.pr ul{margin:8px 0;padding-left:20px}
.q{background:#f6f8fa;border:1px dashed #9aa;border-radius:8px;padding:8px 12px;margin-top:8px;font-family:Gelasio,Georgia,serif}
.qa{margin-top:6px;padding:8px 12px;border-radius:8px;background:linear-gradient(135deg,#eafbe9,#c9f2cb)}
'''
def fill(en,ko):
    m=re.search(r'\{\{(.+?)\}\}',ko)
    if not m: return h(en)
    return h(re.sub(r'\[[^\]]*\]','{{'+m.group(1)+'}}',en,count=1))
def strat(S):
    o='<h3>풀이 전략</h3>'
    for i,(t,r,ea,eak,eb,ebk,tr) in enumerate(S,1):
        pa,pb=re.split(r'\s{2}B\. ',tr);pa=re.sub(r'^A\. ','',pa)
        o+=f'<div class="st"><div class="t">전략 {i}. {h(t)}</div><div class="rule">{h(r)}</div>'
        o+=f'<div class="ex"><div class="l">예시</div><div class="e">{fill(ea,eak)}</div><div class="k">{h(pa)}</div><div class="k">{h(eak)}</div></div>'
        o+=f'<details><summary>이럴 땐 달라져요 (비교해 보기)</summary><div class="ex"><div class="e">{fill(eb,ebk)}</div><div class="k">{h(pb)}</div><div class="k">{h(ebk)}</div></div></details></div>'
    return o
def card(cls,w,ko,rs,badge=''):
    b=f'<span class="bg">{badge}</span>' if badge else ''
    return f'<div class="cd {cls}">{b}<span class="w1">{h(w)}</span><span class="ko">{h(ko)}</span><div class="rs">{h(rs)}</div></div>'
def sec(n):
    d=D[n];o=f'<section id="p{n}"><div class="hd"><h2>문항 {n} · {TITLE[n]}</h2><span class="ans">정답 {ANS[n]}</span></div>'
    o+=f'<div class="pt">출제 포인트: {h(d["point"])}</div>'+strat(d['strat'])
    o+='<h3>선택지 확인</h3>'
    if 'blanks' in d:
        for lab,cs in d['blanks']:
            o+=f'<div class="lab">{lab}</div>'
            for w,ko,rs,ok in cs:
                o+=card('ok' if ok else 'bad',w,ko,rs,'정답' if ok else '오답')
        o+='<div class="lab">번호별 오답 정리</div>'
        for num,combo,rs in d['wrong']:
            o+=card('nm',f'{num} {combo}','',rs)
    else:
        for num,w,ko,rs,ok in d['opts']:
            o+=card('ok' if ok else 'nm',f'{num} {w}',ko,rs,'정답' if ok else '')
    o+='<h3>더 알아두기</h3>'
    for t,r,e,k in d['more']:
        o+=f'<div class="mo"><div class="t">{h(t)}</div><div>{h(r)}</div><div class="x"><div class="e">{h(e)}</div><div class="k">{h(k)}</div></div></div>'
    o+='<h3>출제 가능 문장 2</h3>'
    for i,p in enumerate(d['pred'],1):
        o+=f'<div class="pr"><div class="e">{i}. {h(p["en"])}</div><div class="k">{h(p["ko"])}</div><ul>'+''.join(f'<li>{h(x)}</li>' for x in p['pts'])+'</ul>'
        lab='변형 문제 (틀린 곳 찾기)' if p['kind']=='fix' else '변형 문제 (어법 고르기)'
        o+=f'<div class="lab">{lab}</div><div class="q">{h(p["q"])}</div><div class="qa"><b>정답 {h(p["ans"])}</b> - {h(p["exp"])}</div></div>'
    return o+'</section>'
html='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>어법 뽀개기 해설 샘플</title><style>'+CSS+'</style></head><body><nav>'+''.join(f'<a href="#p{n}">문항 {n}</a>' for n in range(1,5))+'</nav><div class="w">'+''.join(sec(n) for n in range(1,5))+'</div></body></html>'
open('out/e3.html','w',encoding='utf8').write(html)
