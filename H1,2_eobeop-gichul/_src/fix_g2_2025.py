# -*- coding: utf-8 -*-
# 2025 고2 4문항을 실제 고2 지문으로 교체 (final_g2.json + edata_qa/e_s8.json)
import json,re,sys
SRC='/home/claude/w/via/H1,2_eobeop-gichul/_src/'
V=lambda *a:[list(x) for x in a]

NEW={}
# ---------------- 3월 서울 ----------------
NEW['2025_3월_고2_서울교육청_29']=dict(
ans=4,expl='④ does를 do로',
text="The prominence of the social dimension in food writing might suggest that the flavor of food is taking a back seat. I suspect ①<u>that</u> most people view flavor as of secondary importance in social settings where food is served. Although our social gatherings coalesce around food, the meaning of these gatherings does not seem to depend on flavor. Flavor ②<u>assists</u> with the narrow purpose of filling the belly, and once that is accomplished it provides the backdrop for whatever social dynamics characterize the gathering. These can be understood independently of the flavor of the food on offer, the appreciation of ③<u>which</u> is understood to be personal and subjective. According to this conventional wisdom, the ceremonies and rituals around food, the social events that supply food with its meaning, ④<u>does</u> not depend on the quality of sensations provided by the food. To focus ⑤<u>excessively</u> on flavor is to miss the larger significance of these social relations.",
tr="음식에 관한 글에서 사회적 측면이 두드러지는 것은 음식의 맛이 뒷전으로 밀려나고 있음을 시사할지도 모른다. 나는 대부분의 사람들이 음식이 제공되는 사교적 상황에서 맛을 부차적인 중요성을 가진 것으로 여긴다고 생각한다. 우리의 사교 모임이 음식을 중심으로 모이기는 하지만, 이러한 모임의 의미는 맛에 달려 있지 않은 것처럼 보인다. 맛은 배를 채운다는 좁은 목적에 도움이 되고, 그것이 달성되고 나면 모임을 특징짓는 사회적 역학 관계가 무엇이든 그 배경을 제공한다. 이러한 사회적 역학 관계는 제공되는 음식의 맛과는 별개로 이해될 수 있으며, 그 맛에 대한 감상은 개인적이고 주관적인 것으로 이해된다. 이러한 통념에 따르면, 음식을 둘러싼 의례와 의식, 즉 음식에 의미를 부여하는 사회적 행사는 음식이 주는 감각의 질에 달려 있지 않다. 맛에 지나치게 집중하는 것은 이러한 사회적 관계의 더 큰 의미를 놓치는 것이다.",
voc=V(('prominence','두드러짐'),('dimension','측면'),('flavor','맛'),('take a back seat','뒷전으로 밀려나다'),('suspect','생각하다, 의심하다'),('secondary','부차적인'),('coalesce','모이다'),('assist with ~','~에 도움이 되다'),('backdrop','배경'),('dynamics','역학 관계'),('characterize','특징짓다'),('on offer','제공되는'),('appreciation','감상'),('subjective','주관적인'),('conventional wisdom','통념'),('ritual','의식'),('supply A with B','A에 B를 제공하다'),('sensation','감각'),('excessively','지나치게'),('significance','의미, 중요성')),
notes=['*coalesce: 모이다 **backdrop: 배경'])
NEW['2025_3월_고2_서울교육청_29']['E']=dict(
point="긴 꾸밈말 뒤에서도 복수 주어에는 복수 동사 (does를 do로)",
strat=[
["긴 꾸밈말에 가려진 진짜 주어 찾기","동사의 수는 바로 앞 명사가 아니라 {{진짜 주어}}에 맞춰요. 주어와 동사 사이에 끼어든 꾸밈말은 잠깐 지워 보세요.",
 "The rituals around the table [does / do] not depend on taste.","진짜 주어가 rituals(의식들)로 {{복수}}라서 {{do}}가 맞다. (원형 do 하다, depend 달려 있다)",
 "The ritual around the table [does / do] not depend on taste.","주어가 ritual(의식 하나)로 {{단수}}라서 {{does}}가 맞다. (원형 do 하다, depend 달려 있다)",
 "A. 식탁을 둘러싼 의식들은 맛에 달려 있지 않다.  B. 식탁을 둘러싼 의식은 맛에 달려 있지 않다."],
["A and B 주어는 복수","{{A and B}}처럼 and로 이은 주어는 둘이라서 {{복수}} 취급해요. 동사도 복수로 써요.",
 "Ceremonies and rituals [does / do] not depend on taste.","ceremonies and rituals는 and로 이은 둘이라 {{do}}가 맞다. (원형 do 하다)",
 "Every ritual [does / do] not depend on taste.","every 뒤에는 단수 명사가 오므로 {{does}}가 맞다. (원형 do 하다)",
 "A. 의례와 의식은 맛에 달려 있지 않다.  B. 모든 의식은 맛에 달려 있지 않다."],
["콤마 사이 설명은 건너뛰기","콤마 사이에 들어간 설명은 주어를 풀어 쓴 {{덧붙임}}이에요. 동사의 수를 정할 때는 건너뛰고 진짜 주어만 봐요.",
 "My friends, the kids next door, [is / are] kind.","진짜 주어가 friends로 복수라서 {{are}}가 맞다. (원형 be 이다)",
 "My friend, the kid next door, [is / are] kind.","진짜 주어가 friend로 단수라서 {{is}}가 맞다. (원형 be 이다)",
 "A. 이웃집 아이들인 내 친구들은 친절하다.  B. 이웃집 아이인 내 친구는 친절하다."]],
opts=[
["①","that","~라는 것","{{I suspect ①that most people view flavor ...}}: suspect(생각하다)의 목적어가 되는 절을 이끄는 {{접속사 that}}이에요. 뒤에 완전한 문장이 와요. (원형 suspect 생각하다)",False],
["②","assists","돕는다","{{Flavor ②assists with the narrow purpose}}: 주어 Flavor가 {{단수}}라서 3인칭 단수 동사 assists가 맞아요. (원형 assist 돕다)",False],
["③","which","그것(맛)에 대한","{{the appreciation of ③which is understood}}: of 뒤에 와서 앞의 the flavor of the food(음식의 맛)를 가리키는 {{전치사 + 관계대명사}}예요. 뒤의 is understood의 주어는 the appreciation이에요. (원형 understand 이해하다)",False],
["④","does","하다","{{the ceremonies and rituals around food, the social events ..., ④does not depend}}: 주어가 ceremonies and rituals로 {{복수}}라서 {{do}}로 고쳐야 해요. 가운데 낀 긴 설명에 속지 마세요. (원형 do 하다, depend 달려 있다)",True],
["⑤","excessively","지나치게","{{To focus ⑤excessively on flavor}}: 동사 focus(집중하다)를 꾸미는 {{부사}}라서 excessively가 맞아요. (원형 focus 집중하다)",False]],
more=[
["of which (명사 + of + 관계대명사)","'the appreciation of which'는 {{'그것에 대한 감상'}}이라는 뜻이에요. which는 앞에 나온 말을 가리켜요.",
 "I read a book, the cover of which was red.","나는 책을 읽었는데, 그 책의 표지는 빨간색이었다. (원형 read 읽다)"],
["to부정사 주어는 단수","{{To + 동사원형}}이 주어이면 단수 취급이라 {{is}}를 써요. 마지막 문장 To focus ... is to miss ...도 같아요.",
 "To read books is fun.","책을 읽는 것은 즐겁다. (원형 read 읽다)"]],
pred=[
{"en":"Flavor assists with the narrow purpose of filling the belly.","ko":"맛은 배를 채운다는 좁은 목적에 도움이 된다.","pts":["{{주어 Flavor는 단수}}라서 assists를 써요. (원형 assist 돕다)"],
 "q":"Flavor ①assist ②with the narrow ③purpose of ④filling the belly.","ans":"①","kind":"fix","exp":"① assist를 assists로 고쳐야 해요. 주어 Flavor가 {{단수}}예요."},
{"en":"The social events that supply food with its meaning do not depend on the quality of sensations.","ko":"음식에 의미를 부여하는 사회적 행사는 감각의 질에 달려 있지 않다.","pts":["{{events가 복수}}라서 do를 써요. that절은 events를 꾸미는 말이에요. (원형 supply 제공하다)"],
 "q":"The social events that supply food with its meaning [does / do] not depend on the quality of sensations.","ans":"do","kind":"choose","exp":"주어 events가 {{복수}}라서 do가 맞아요. that절 안의 supply에 속지 마세요."}])

# ---------------- 6월 부산 ----------------
NEW['2025_6월_고2_부산교육청_29']=dict(
ans=2,expl='② has를 have로',
text="In art, there are a number of ways to use perspective to obtain the illusion of depth, including using colors and graduated values of black and white, and ①<u>accurately</u> drawing the subject by applying the rules of the geometric system of perspective. In order to achieve perspective, you must make a number of observations. The forms or objects that you draw on a flat surface actually ②<u>has</u> depth and dimension in real life. As you view them and place their shapes and forms on a drawing surface, ③<u>try</u> to represent that depth to make the objects appear realistic and three-dimensional. Objects appear differently when ④<u>viewed</u> from various positions. Because of this, it’s important to establish the viewpoint, and stick with ⑤<u>it</u>. When observing a subject, you see depth and three dimensions. When you draw this subject onto a flat surface as it appears to the eye, you are drawing in perspective.",
tr="미술에서 깊이의 착시를 얻기 위해 원근법을 사용하는 방법은 많은데, 색상과 흑백의 단계적인 명도를 사용하는 것과 원근법의 기하학적 체계의 규칙을 적용하여 대상을 정확하게 그리는 것이 포함된다. 원근법을 구현하려면 여러 가지 관찰을 해야 한다. 평평한 표면에 그리는 형태나 사물은 실제로는 현실에서 깊이와 차원을 가지고 있다. 그것들을 보고 그 모양과 형태를 그림 표면에 옮길 때는, 사물이 사실적이고 입체적으로 보이도록 그 깊이를 표현하려고 노력하라. 사물은 다양한 위치에서 보면 다르게 보인다. 이 때문에 시점을 정하고 그것을 고수하는 것이 중요하다. 대상을 관찰할 때 여러분은 깊이와 3차원을 본다. 이 대상을 눈에 보이는 그대로 평평한 표면에 그릴 때 여러분은 원근법으로 그리고 있는 것이다.",
voc=V(('perspective','원근법'),('obtain','얻다'),('illusion','착시, 환상'),('depth','깊이'),('graduated','단계적으로 변하는'),('value','명도'),('apply','적용하다'),('geometric','기하학적인'),('achieve','이루다, 구현하다'),('observation','관찰'),('flat','평평한'),('dimension','차원'),('represent','표현하다'),('realistic','사실적인'),('three-dimensional','입체적인'),('viewpoint','시점'),('stick with ~','~을 고수하다'),('a number of ~','많은 ~')),
notes=['*perspective: 원근법 **geometric: 기하학적인'])
NEW['2025_6월_고2_부산교육청_29']['E']=dict(
point="관계절 뒤에서도 복수 주어에는 복수 동사 (has를 have로)",
strat=[
["관계절에 가려진 진짜 주어 찾기","주어와 동사 사이에 {{관계절}}(that you draw ...)이 길게 끼어 있어도, 동사는 {{진짜 주어}}에 맞춰요.",
 "The objects that you draw [has / have] depth.","진짜 주어가 objects(사물들)로 {{복수}}라서 {{have}}가 맞다. (원형 have 가지다, draw 그리다)",
 "The object that you draw [has / have] depth.","주어가 object(사물 하나)로 {{단수}}라서 {{has}}가 맞다. (원형 have 가지다, draw 그리다)",
 "A. 네가 그리는 사물들은 깊이를 가진다.  B. 네가 그리는 사물은 깊이를 가진다."],
["A or B 주어의 수","{{A or B}} 주어는 {{동사에 가까운 쪽}}에 수를 맞춰요. 둘 다 복수이면 당연히 복수 동사예요.",
 "A pen or pencils [is / are] on the desk.","동사에 가까운 pencils가 복수라서 {{are}}가 맞다. (원형 be 이다)",
 "Pencils or a pen [is / are] on the desk.","동사에 가까운 a pen이 단수라서 {{is}}가 맞다. (원형 be 이다)",
 "A. 펜이나 연필들이 책상 위에 있다.  B. 연필들이나 펜 하나가 책상 위에 있다."],
["명령문은 동사원형으로 시작","'~해라'라고 시키는 문장은 {{동사원형}}으로 시작해요. 앞에 As you view ... 같은 부사절이 와도 똑같아요.",
 "When you cook, [try / tries] new recipes.","명령문이라 동사원형 {{try}}가 맞다. (원형 try 시도하다, cook 요리하다)",
 "When she cooks, she [try / tries] new recipes.","주어 she가 단수라서 {{tries}}가 맞다. (원형 try 시도하다, cook 요리하다)",
 "A. 요리할 때는 새 요리법을 시도해 봐라.  B. 그녀는 요리할 때 새 요리법을 시도한다."]],
opts=[
["①","accurately","정확하게","{{accurately drawing the subject}}: 동명사 drawing을 꾸미는 {{부사}}라서 accurately가 맞아요. (원형 draw 그리다)",False],
["②","has","가지고 있다","{{The forms or objects that you draw ... actually ②has depth}}: 주어가 forms or objects로 {{복수}}라서 {{have}}로 고쳐야 해요. that you draw on a flat surface는 주어를 꾸미는 말일 뿐이에요. (원형 have 가지다)",True],
["③","try","노력하라","{{③try to represent that depth}}: '~하라'는 {{명령문}}이라 동사원형 try가 맞아요. (원형 try 노력하다, represent 표현하다)",False],
["④","viewed","보이는","{{Objects appear differently when ④viewed from various positions}}: when 뒤에 they are가 생략된 {{수동 관계}}(사물은 보여지는 쪽)라서 과거분사 viewed가 맞아요. (원형 view 보다)",False],
["⑤","it","그것","{{stick with ⑤it}}: 앞에 나온 the viewpoint(시점)를 가리키는 {{단수 대명사}}라서 it이 맞아요. (원형 stick 붙들다)",False]],
more=[
["접속사 뒤 '주어 + be동사' 생략","when/while 뒤에서 주어가 주절 주어와 같으면 {{주어 + be동사}}를 생략하고 분사만 남길 수 있어요.",
 "Objects look different when seen from above.","사물은 위에서 보면 다르게 보인다. (원형 see 보다, look 보이다)"],
["a number of + 복수 명사","{{a number of ~}}는 '많은 ~'라는 뜻이고 뒤에는 {{복수 명사}}가 와요.",
 "A number of students were late.","많은 학생이 늦었다. (원형 be 이다)"]],
pred=[
{"en":"The colors that artists use on a canvas create the illusion of depth.","ko":"화가가 캔버스에 사용하는 색상은 깊이의 착시를 만든다.","pts":["{{colors가 복수}}라서 create를 써요. that절은 colors를 꾸미는 말이에요. (원형 create 만들어 내다)"],
 "q":"The colors that artists use on a canvas [creates / create] the illusion of depth.","ans":"create","kind":"choose","exp":"주어 colors가 {{복수}}라서 create가 맞아요. 뒤의 canvas(단수)에 속지 마세요."},
{"en":"As you view them, try to represent that depth.","ko":"그것들을 볼 때, 그 깊이를 표현하려고 노력하라.","pts":["{{명령문}}은 동사원형으로 시작해요. (원형 try 노력하다)"],
 "q":"As you view them, ①tries ②to represent ③that ④depth.","ans":"①","kind":"fix","exp":"① tries를 try로 고쳐야 해요. 명령문은 {{동사원형}}으로 시작해요."}])

# ---------------- 9월 인천 ----------------
NEW['2025_9월_고2_인천교육청_29']=dict(
ans=2,expl='② depend를 depends로',
text="All human cultures mark the passing of time by the differences they observe in the world around ①<u>them</u>. Our choice of which differences to mark ②<u>depend</u> firstly on what we can observe and secondly on what is important in our lives. How we mark the differences―the shapes of our calendars and our rituals―depends on the connections we make between those two things. In the agricultural society of the pre-modern Europe, where higher latitudes make the seasons easily ③<u>observable</u>, it was natural to monitor the solar cycle. Conversely, among the largely nomadic peoples of Arabia, ④<u>for whom</u> seasonal changes were less significant, the lunar calendar was a more sensible choice. That did not make it inevitable that Islam would use a lunar calendar and Roman Christianity a solar one, but political and religious decisions were made from options limited by geography and lifestyle, ⑤<u>filtered</u> through tradition.",
tr="모든 인간 문화는 자신들을 둘러싼 세상에서 관찰하는 차이에 의해 시간의 흐름을 표시한다. 어떤 차이를 표시할지에 대한 우리의 선택은 첫째로 우리가 무엇을 관찰할 수 있는지에, 둘째로 우리 삶에서 무엇이 중요한지에 달려 있다. 우리가 그 차이를 표시하는 방식, 즉 우리 달력과 의식의 모양은 우리가 그 두 가지 사이에 만드는 연관성에 달려 있다. 고위도가 계절을 쉽게 관찰할 수 있게 하는 전근대 유럽의 농경 사회에서는 태양의 주기를 관찰하는 것이 자연스러웠다. 반대로, 계절 변화가 덜 중요했던 대체로 유목 생활을 하는 아라비아 사람들 사이에서는 태음력이 더 합리적인 선택이었다. 그렇다고 해서 이슬람이 태음력을, 로마 기독교가 태양력을 사용하게 된 것이 필연적인 것은 아니었지만, 정치적, 종교적 결정은 지리와 생활 방식에 의해 제한되고 전통을 통해 걸러진 선택지 중에서 이루어졌다.",
voc=V(('mark','표시하다'),('passing','흐름'),('observe','관찰하다'),('depend on ~','~에 달려 있다'),('firstly','첫째로'),('ritual','의식'),('connection','연관성'),('agricultural','농경의'),('pre-modern','전근대의'),('latitude','위도'),('observable','관찰할 수 있는'),('monitor','관찰하다'),('solar','태양의'),('conversely','반대로'),('nomadic','유목(생활)의'),('lunar','달의, 태음의'),('sensible','합리적인'),('inevitable','필연적인'),('geography','지리'),('filter','거르다'),('tradition','전통')),
notes=['*latitude: 위도 **nomadic: 유목(생활)의'])
NEW['2025_9월_고2_인천교육청_29']['E']=dict(
point="of 뒤 복수 명사에 속지 않고 진짜 주어(choice)에 수 일치 (depend를 depends로)",
strat=[
["진짜 주어는 of 앞의 명사","'Our choice of ...'에서 진짜 주어는 {{choice}}예요. of 뒤의 말은 꾸밈말이라서 동사 수를 정할 때는 건너뛰어요.",
 "Our choice of colors [depend / depends] on the weather.","진짜 주어가 choice(선택)로 {{단수}}라서 {{depends}}가 맞다. (원형 depend 달려 있다)",
 "Our choices of colors [depend / depends] on the weather.","주어가 choices로 {{복수}}라서 {{depend}}가 맞다. (원형 depend 달려 있다)",
 "A. 우리의 색 선택은 날씨에 달려 있다.  B. 우리의 색 선택들은 날씨에 달려 있다."],
["전치사 + 관계대명사 (for whom)","'for whom'은 {{전치사 + 관계대명사}}예요. 전치사 바로 뒤에는 {{whom}}이 오고, 그 뒤에는 완전한 문장이 와요.",
 "She is the friend for [whom / who] I bought a gift.","전치사 for 바로 뒤라서 {{whom}}이 맞다. (원형 buy 사다)",
 "She is the friend [who / whom] likes music.","바로 뒤에 동사 likes가 와서 주어 자리가 비어 있으니 {{who}}가 맞다. (원형 like 좋아하다)",
 "A. 그녀는 내가 선물을 사 준 친구다.  B. 그녀는 음악을 좋아하는 친구다."],
["make + 목적어 + 형용사","{{make + 목적어 + 형용사}}는 '~을 …하게 만들다'예요. 목적어 뒤 자리에는 {{형용사}}가 와요.",
 "The light makes the room [bright / brightly].","목적어 the room의 상태를 말하는 자리라서 형용사 {{bright}}가 맞다. (원형 make 만들다)",
 "The light shines [bright / brightly].","동사 shines를 꾸미는 말이라서 부사 {{brightly}}가 맞다. (원형 shine 빛나다)",
 "A. 그 빛은 방을 밝게 만든다.  B. 그 빛은 밝게 빛난다."]],
opts=[
["①","them","그들(문화들)","{{the world around ①them}}: 주어 All human cultures(복수)를 가리키는 대명사라서 them이 맞아요.",False],
["②","depend","달려 있다","{{Our choice of which differences to mark ②depend firstly on ...}}: 진짜 주어는 {{choice(단수)}}라서 {{depends}}로 고쳐야 해요. 바로 앞의 복수 differences에 속지 마세요. (원형 depend 달려 있다)",True],
["③","observable","관찰할 수 있는","{{make the seasons easily ③observable}}: make + 목적어 + {{형용사}} 구조라서 형용사 observable이 맞아요. (원형 make 만들다)",False],
["④","for whom","그들에게(계절 변화가 덜 중요했던)","{{the largely nomadic peoples of Arabia, ④for whom seasonal changes were less significant}}: 전치사 + 관계대명사예요. whom이 사람들(peoples)을 가리키고 뒤는 완전한 문장이에요.",False],
["⑤","filtered","걸러진","{{options limited by geography and lifestyle, ⑤filtered through tradition}}: 앞의 options를 꾸미는 {{과거분사구}}예요. 선택지는 전통을 통해 걸러지는 쪽이라서 수동이에요. (원형 filter 거르다)",False]],
more=[
["명사 뒤에서 꾸미는 과거분사","'~된'이라는 뜻이면 명사 뒤에서 {{과거분사}}가 꾸밀 수 있어요. options limited by ...가 그 예예요.",
 "Options limited by money are common.","돈에 의해 제한된 선택지는 흔하다. (원형 limit 제한하다)"],
["make it + 형용사 + that절","{{make it inevitable that ...}}에서 it은 {{가짜 목적어}}이고 진짜 목적어는 that절이에요.",
 "The rain made it clear that we should stay home.","비는 우리가 집에 있어야 한다는 것을 분명하게 만들었다. (원형 make 만들다, stay 머물다)"]],
pred=[
{"en":"Our choice of foods depends on what we can find.","ko":"우리의 음식 선택은 우리가 찾을 수 있는 것에 달려 있다.","pts":["{{choice가 단수}}라서 depends를 써요. (원형 depend 달려 있다)"],
 "q":"Our choice of foods [depend / depends] on what we can find.","ans":"depends","kind":"choose","exp":"주어 choice가 {{단수}}라서 depends가 맞아요. 뒤의 복수 foods에 속지 마세요."},
{"en":"Among nomadic peoples, for whom seasons were less important, the lunar calendar was sensible.","ko":"계절이 덜 중요했던 유목 민족들 사이에서는 태음력이 합리적이었다.","pts":["{{for whom}}: 전치사 + 관계대명사예요. (원형 be 이다)"],
 "q":"Among nomadic peoples, ①for ②who seasons ③were less important, the lunar calendar ④was sensible.","ans":"②","kind":"fix","exp":"② who를 whom으로 고쳐야 해요. 전치사 for 바로 뒤에는 {{whom}}이 와요."}])

# ---------------- 10월 경기 ----------------
NEW['2025_10월_고2_경기도교육청_29']=dict(
ans=5,expl='⑤ give를 giving으로',
text="When a cell divides, the genomes of ①<u>its</u> two daughters are often not quite identical to each other or to that of the parent cell. On rare occasions, the error may represent a change for the better; more probably, it will cause no significant difference in the cell’s prospects. But in some cases, the error will cause serious damage; for example, by ②<u>disrupting</u> the coding sequence for a key protein. Changes due to mistakes of the first type will tend to be perpetuated, because the altered cell has an increased likelihood of reproducing itself. Changes due to mistakes of the second type―neutral changes―may be perpetuated or not: it is a matter of chance ③<u>whether</u> the altered cell or its cousins will succeed. But changes that cause serious damage ④<u>lead</u> nowhere: the cell that suffers them dies, leaving no progeny. Through endless repetition of this cycle of mutation and natural selection organisms evolve: their genetic specifications change, sometimes ⑤<u>give</u> organisms new ways to exploit the environment more effectively, to survive in competition with others, and to reproduce successfully.",
tr="세포가 분열할 때, 그 두 딸세포의 유전체는 서로 간에도, 모세포의 유전체와도 완전히 똑같지 않은 경우가 많다. 드물게는 그 오류가 더 나은 쪽으로의 변화를 나타낼 수도 있지만, 아마 더 그럴 법하게는 그 오류가 세포의 전망에 이렇다 할 차이를 일으키지 않을 것이다. 그러나 어떤 경우에는 그 오류가 심각한 손상을 초래할 것이다. 예를 들어 핵심 단백질의 암호화 서열을 파괴함으로써 그렇다. 첫 번째 유형의 오류로 인한 변화는 영속될 경향이 있는데, 변화된 세포가 스스로를 복제할 가능성이 더 높기 때문이다. 두 번째 유형의 오류, 즉 중립적 변화로 인한 변화는 영속될 수도 있고 아닐 수도 있다. 변화된 세포나 그 사촌 세포들이 성공할지는 우연의 문제다. 그러나 심각한 손상을 일으키는 변화는 아무 결실도 맺지 못한다. 그것을 겪는 세포는 죽고 자손을 남기지 않는다. 이러한 돌연변이와 자연 선택의 순환이 끝없이 반복되면서 생물은 진화한다. 즉, 그들의 유전적 명세가 변하고, 때로는 그것이 생물에게 환경을 더 효과적으로 이용하고, 다른 것들과의 경쟁에서 살아남고, 성공적으로 번식할 새로운 방법을 주기도 한다.",
voc=V(('genome','유전체'),('identical','동일한'),('parent cell','모세포'),('represent','나타내다'),('prospect','전망'),('disrupt','파괴하다, 방해하다'),('coding sequence','암호화 서열'),('protein','단백질'),('perpetuate','영속시키다'),('likelihood','가능성'),('reproduce','번식하다, 복제하다'),('neutral','중립적인'),('a matter of chance','우연의 문제'),('lead nowhere','아무 결실도 맺지 못하다'),('suffer','겪다'),('progeny','자손'),('mutation','돌연변이'),('natural selection','자연 선택'),('specification','명세, 특성'),('exploit','이용하다')),
notes=['*perpetuate: 영속시키다 **progeny: 자손'])
NEW['2025_10월_고2_경기도교육청_29']['E']=dict(
point="이미 동사가 있는 절 뒤에는 분사구문 (give를 giving으로)",
strat=[
["동사가 있으면 콤마 뒤는 분사구문","한 문장에 접속사 없이 동사를 콤마로만 이어 쓸 수 없어요. 앞 절에 이미 동사가 있으면 뒤에는 {{-ing(분사구문)}}로 덧붙여요.",
 "The cell divides, [making / make] two new cells.","앞에 이미 동사 divides가 있고 접속사가 없으니 {{making}}이 맞다. (원형 make 만들다, divide 나누다)",
 "The cell divides, and [makes / making] two new cells.","and가 있으니 앞 동사 divides와 나란한 {{makes}}가 맞다. (원형 make 만들다, divide 나누다)",
 "A. 세포는 분열하면서 두 개의 새 세포를 만든다.  B. 세포는 분열하고 두 개의 새 세포를 만든다."],
["전치사 뒤에는 동명사","{{by, for, of}} 같은 전치사 뒤에는 {{동명사(-ing)}}가 와요.",
 "He saved money by [walk / walking] to school.","전치사 by 뒤라서 {{walking}}이 맞다. (원형 save 모으다, walk 걷다)",
 "He decided [walking / to walk] to school.","decide(결정하다)는 to부정사를 목적어로 써서 {{to walk}}가 맞다. (원형 decide 결정하다, walk 걷다)",
 "A. 그는 학교까지 걸어서 돈을 모았다.  B. 그는 학교까지 걷기로 결정했다."],
["whether는 '~인지 아닌지'","{{whether + 주어 + 동사}}는 '~인지 아닌지'라는 뜻의 명사절이에요. what은 뒤에 빠진 성분이 있을 때 써요.",
 "It is a matter of luck [whether / what] he wins.","'그가 이길지 아닐지'라는 뜻이라서 {{whether}}가 맞다. (원형 win 이기다)",
 "I know [what / whether] she bought.","'그녀가 산 것'이라는 뜻이고 bought의 목적어가 빠져 있어서 {{what}}이 맞다. (원형 buy 사다, know 알다)",
 "A. 그가 이길지 아닐지는 운의 문제다.  B. 나는 그녀가 산 것을 안다."]],
opts=[
["①","its","그것의","{{the genomes of ①its two daughters}}: 앞의 a cell(세포 하나, 단수)을 가리키는 소유격이라서 its가 맞아요.",False],
["②","disrupting","파괴함으로써","{{by ②disrupting the coding sequence}}: 전치사 by 뒤라서 {{동명사}} disrupting이 맞아요. (원형 disrupt 파괴하다)",False],
["③","whether","~인지 아닌지","{{it is a matter of chance ③whether the altered cell ... will succeed}}: '성공할지 아닐지'라는 뜻의 {{명사절}}이라서 whether가 맞아요. (원형 succeed 성공하다)",False],
["④","lead","이끈다","{{changes that cause serious damage ④lead nowhere}}: 주어 changes가 {{복수}}라서 lead가 맞아요. (원형 lead 이끌다)",False],
["⑤","give","준다","{{their genetic specifications change, sometimes ⑤give organisms new ways}}: 앞 절에 이미 동사 change가 있고 접속사가 없어서 또 동사를 쓸 수 없어요. '~하면서'라는 뜻의 {{분사구문 giving}}으로 고쳐야 해요. (원형 give 주다, change 변하다)",True]],
more=[
["to부정사의 나란한 모양","to V가 콤마와 and로 이어지면 {{같은 모양}}으로 나란히 써요. to exploit, to survive, and to reproduce가 그 예예요.",
 "I want to run, to jump, and to swim.","나는 달리고, 점프하고, 수영하고 싶다. (원형 run 달리다, jump 뛰다, swim 수영하다)"],
["관계대명사절의 동사 수 일치","that절 안의 동사는 {{꾸미는 명사(선행사)}}에 수를 맞춰요.",
 "Cells that suffer damage die.","손상을 겪는 세포는 죽는다. (원형 suffer 겪다, die 죽다)"]],
pred=[
{"en":"The cell divides, giving two new cells.","ko":"세포는 분열하면서 두 개의 새 세포를 만든다.","pts":["{{분사구문}}: 앞 절에 동사 divides가 있으니 뒤는 -ing예요. (원형 give 주다, divide 나누다)"],
 "q":"The cell ①divides, ②gives ③two new ④cells.","ans":"②","kind":"fix","exp":"② gives를 giving으로 고쳐야 해요. 이미 동사 divides가 있어서 {{분사구문}}이 와야 해요."},
{"en":"It is a matter of chance whether the cell will survive.","ko":"그 세포가 살아남을지는 우연의 문제다.","pts":["{{whether}}: '~인지 아닌지'라는 명사절이에요. (원형 survive 살아남다)"],
 "q":"It is a matter of chance [whether / what] the cell will survive.","ans":"whether","kind":"choose","exp":"'~인지 아닌지'이고 뒤가 완전한 문장이라서 whether가 맞아요. what 뒤에는 빠진 성분이 있어야 해요."}])

# ------------- apply -------------
g=json.load(open(SRC+'final_g2.json'))
for x in g:
    n=NEW.get(x['tag'])
    if not n: continue
    for k in ('ans','expl','text','tr','voc','notes'): x[k]=n[k]
json.dump(g,open(SRC+'final_g2.json','w'),ensure_ascii=False)
ef=SRC+'edata_qa/e_s8.json'
E=json.load(open(ef))
for t,n in NEW.items(): E[t]=n['E']
json.dump(E,open(ef,'w'),ensure_ascii=False,indent=1)

# ------------- validate -------------
EMO=re.compile('[\U0001F300-\U0001FAFF☀-➿←-⇿]')
for t,n in NEW.items():
    e=n['E'];s=json.dumps(e,ensure_ascii=False)
    assert s.count('{{')==s.count('}}'),t
    assert len(e['opts'])==5 and [o[4] for o in e['opts']].count(True)==1 and e['opts'][n['ans']-1][4],t
    assert len(e['pred'])==2 and len(e['strat'])==3,t
    assert not EMO.search(s) and '→' not in s,t
    for st in e['strat']: assert len(st)==7 and '  B. ' in st[6],t
    for i in range(1,6): assert '%s<u>'%'①②③④⑤'[i-1] in n['text'],t
print('ok')
