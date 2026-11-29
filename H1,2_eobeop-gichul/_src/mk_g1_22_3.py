# -*- coding: utf-8 -*-
import json,sys,re
sys.path.insert(0,'/home/claude/w')
import build_all,ex26
L=ex26.ext('e7c4611d',pi=4)[1:-1]
text=' '.join(L)
text=text.replace('①<u>exist.</u>','①<u>exist</u>.').replace('②<u>do.</u>','②<u>do</u>.')
text=re.sub(r'\*species.*$','',text).strip()
assert text.count('<u>')==5,text
tr="우리는 보통 우리와 같다고 생각하는 사람들과 가장 잘 지낸다. 사실, 우리는 그들을 찾아낸다. 그것이 리틀 이탈리아, 차이나타운, 코리아타운과 같은 장소들이 존재하는 이유이다. 하지만 나는 인종, 피부색, 또는 종교만을 말하는 것이 아니다. 나는 우리의 가치관을 공유하고 우리와 같은 방식으로 세상을 바라보는 사람들을 말하는 것이다. 속담에서처럼, 같은 깃털을 가진 새가 함께 무리 짓는다. 이것은 우리 종이 발전한 방식에 깊게 뿌리박혀 있는 매우 흔한 인간의 경향이다. 여러분이 숲에 나가 걷는다고 상상해 보라. 친숙하지 않거나 낯선 것은 여러분을 죽이는 데 관심이 있을 가능성이 커 여러분은 그런 것을 피하도록 조건화되어 있을 것이다. 유사점(을 갖고 있는 것)은 우리가 다른 사람들과 마음이 더 잘 통할 수 있도록 하는데, 그들이 우리를 다른 사람들보다 더 깊이 있는 수준으로 이해할 것으로 생각하기 때문이다."
voc=[['get along with ~','~와 잘 지내다'],['seek out ~','~을 찾아내다'],['race','인종'],['skin color','피부색'],['religion','종교'],['value','가치관'],['as the saying goes','속담에서처럼'],['flock together','함께 모이다, 무리 짓다'],['tendency','경향'],['be rooted in ~','~에 뿌리를 두다'],['species','종(種)'],['develop','발전하다, 발달하다'],['be conditioned to ~','~하도록 조건화되다'],['unfamiliar','친숙하지 않은'],['foreign','낯선, 외래의'],['likelihood','가능성'],['similarity','유사점'],['relate to ~','~와 마음이 통하다'],['on a deeper level','더 깊은 수준에서']]
it=dict(tag='2022_3월_고1_서울교육청_29',instr='다음 글의 밑줄 친 부분 중, 어법상 틀린 것은?',ans=3,tr=tr,expl='',voc=voc,text=text,notes=['*species: 종(생물 분류의 기초 단위)'],choices=[],ch=None,kind='ul')
g=json.load(open('final_g1.json'))
g=[i for i in g if i['tag']!=it['tag']]+[it]
g.sort(key=build_all.key)
json.dump(g,open('final_g1.json','w'),ensure_ascii=False)
print(len(g),[i['tag'] for i in g if i['tag'].startswith('2022')]);print(text)
