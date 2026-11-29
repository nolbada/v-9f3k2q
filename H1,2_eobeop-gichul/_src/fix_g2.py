import json,re
R=[('oldfashioned','old-fashioned'),('twenty four hours','twenty-four hours'),('statelaw','state-law'),('handsfree','hands-free'),('nowextinct','now-extinct'),('halfmile','half-mile'),('firstname basis','first-name basis'),('BandAid','Band-Aid'),('daytoday','day-to-day'),('meateating','meat-eating'),('afterclass','after-class'),('bestpaid','best-paid'),('fiveyearold','five-year-old'),('spindries','spin-dries'),('shortlived','short-lived'),('brotherinlaw','brother-in-law'),('highcarbohydrate','high-carbohydrate'),('thought provoking','thought-provoking'),('MarcAntoine','Marc-Antoine'),('druggedout','drugged-out'),('highcost','high-cost'),('everwidening','ever-widening'),('deepsea','deep-sea'),('coldblooded','cold-blooded'),('meaningseeking','meaning-seeking'),('selfesteem','self-esteem'),('host down','hose down'),('틀린 것은??','틀린 것은?')]
SP={'‐':'-','‑':'-','―':'—'}
def fx(s):
    if not isinstance(s,str):return s
    for a,b in R:s=s.replace(a,b)
    for a,b in SP.items():s=s.replace(a,b)
    s=s.replace('seized —and','seized—and').replace('seized ―and','seized—and')
    return s
def fv(v):return [[fx(a),fx(b)] for a,b in v]
DEL={'2025_9월_고2_인천교육청_29':['danger','species','nervous','instant','threat','protection','shock','fence','frequently','opportunity','run away','herd','mammal','hunted','panic'],
'2025_10월_고2_경기도교육청_29':['evolve','available','especially','experiment','probably','traditional','highly','honey','far','young','resource','diet','good reason','neatly','fit','fatty','sausage','spoonful','lean','fare','complete','transition','witness','otherwise']}
FIXV={'captivity':'감금, 억류','be likely+to':None,'generally':'일반적으로','poorly':'형편없이'}
for f in('final_g1.json','final_g2.json'):
    g=json.load(open(f))
    for i in g:
        for k in('text','tr','instr'):
            if k in i:i[k]=fx(i[k])
        i['notes']=[fx(n) for n in i.get('notes',[])]
        i['voc']=fv(i['voc'])
        if i['tag']=='2025_9월_고2_인천교육청_29' or i['tag']=='2025_10월_고2_경기도교육청_29':
            nv=[]
            for a,b in i['voc']:
                if a in DEL[i['tag']]:continue
                if a=='captivity':b='감금, 억류'
                if a=='be likely+to':a,b='be likely to ~','~할 것 같다'
                if a=='generally':b='일반적으로'
                if a=='poorly':b='형편없이'
                if a=='choose A over B B':a,b='choose A over B','B보다 A를 선택하다'
                nv.append([a,b])
            i['voc']=nv
        if i['tag']=='2014_6월_고2_부산교육청_21':
            i['voc']=[[a,b] for a,b in i['voc'] if a not in('exert','tremendous')]
    json.dump(g,open(f,'w'),ensure_ascii=False)
    print(f,[ (i['tag'],len(i['voc'])) for i in g if '2025_9월_고2' in i['tag'] or '2025_10월_고2' in i['tag']])
