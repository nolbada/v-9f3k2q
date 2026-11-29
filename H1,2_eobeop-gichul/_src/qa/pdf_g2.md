# 고2 문제 PDF 전수 검수 (261130_어법뽀개기_고2_2010-2026_문제_초안.pdf)

검수 방법: 76쪽 전부 pdftoppm -r 80 이미지로 육안 확인 + pdftotext / final_g2.json(78문항) 대조.
확인 결과 요약: 문항번호 1~78 연속, 출처 라벨(년·월·번호) 78건 모두 JSON tag와 일치, ①~⑤ 원번호·밑줄 누락/겹침 없음(66개 어법틀린것 문항 모두 정상), (A)(B)(C)형 12문항(1,3,5,8,10,12,14,16,17,34,41,44) 표시·보기표 정상, 지문 잘림 없음. 해석(tr)은 숫자·문장수 대조 및 육안 확인 결과 영문과 어긋난 문항 없음.
치명적인 것은 "우측 단어칸 넘침(73, 74번)"과 "복합어 하이픈 소실(지문 오탈자)"입니다.

## A. 우측 단어·숙어 칸 문제 (높음)

| 쪽 | 문항(tag) | 문제점 | 제안 수정안 |
|---|---|---|---|
| 71 | 73번 2025_9월_고2_인천교육청_29 | 단어 37개가 칸을 넘쳐 마지막 줄('blindly', 'up to ~', 'at a speed of ~')이 하단 쪽번호/구분선과 겹침 | 단어 수 줄이기(쉬운 단어 삭제) 또는 단어칸 글자 크기·줄간격 축소, 해석 상자 높이 축소 |
| 72 | 74번 2025_10월_고2_경기도교육청_29 | 단어 48개 중 10개(sweetener, witness, poorly, undergo, transition, complete, question ~, far, humility, fare)가 쪽 아래로 잘려 인쇄되지 않음 | 위와 같이 줄이거나 2단 배치/글자 축소. 잘린 10개가 나오게 할 것 |
| 71 | 73번 | 단어칸 오류: 'captivity 감금, 억류 game'(뒤에 'game' 잘못 붙음), 'be likely+to 부정사'(표기 어색) | 'captivity 감금, 억류' / 'be likely to ~ ~할 것 같다' ('game 사냥감' 별도 단어로 넣든지 삭제) |
| 72 | 74번 | 단어칸 오류: 'generally 일반적으로 society'(society 잘못 붙음), 'choose A over B B | 보다 A를 선택하다'(B가 뜻 쪽으로 샘), 'poorly 형편없이 사회'('사회' 잘못 붙음) | 'generally 일반적으로' / 'choose A over B B보다 A를 선택하다'(표제어는 'choose A over B') / 'poorly 형편없이' |
| 21 | 22번 2012_11월_고2_경기도교육청_22 | 단어칸 표제어 오타 'host down' | 'hose down 호스로 물을 뿌리다' (지문은 hosing down) |
| 27 | 28번 2014_6월_고2_부산교육청_21 | 단어칸 exert·tremendous가 지문에 없음(지문엔 'had great influence') | 두 단어 삭제하거나 지문 원문이 'exerted tremendous influence'인지 확인 |

## B. 지문 복합어 하이픈 소실·붙어버린 단어 (높음, 지문 오탈자)

PDF 지문에서 하이픈이 빠져 단어가 붙어 있음. 같은 단어가 단어칸·다른 문항에는 하이픈 있음(예: 25번 old-fashioned) → 일관성 문제. final_g2.json text 자체가 이미 그러함(데이터 수정 필요).

| 쪽 | 문항(tag) | 문제점 | 제안 수정안 |
|---|---|---|---|
| 1 | 1번 2010_3월_고2_서울교육청_21 | oldfashioned (단어칸은 old-fashioned) | old-fashioned |
| 14 | 15번 2011_11월_고2_경기도교육청_20 | twenty four hours | twenty-four hours |
| 16 | 17번 2012_3월_고2_부산교육청_20 | statelaw, handsfree (단어칸 hands-free) | state-law, hands-free |
| 17 | 18번 2012_3월_고2_부산교육청_21 | nowextinct | now-extinct |
| 18 | 19번 2012_6월_고2_서울교육청_19 | halfmile | half-mile |
| 22 | 23번 2013_3월_고2_부산교육청_22 | firstname basis (단어칸 first-name basis) | first-name |
| 26 | 27번 2014_3월_고2_서울교육청_23 | BandAid | Band-Aid |
| 27 | 28번 2014_6월_고2_부산교육청_21 | oldfashioned, daytoday | old-fashioned, day-to-day |
| 30 | 31번 2015_3월_고2_서울교육청_28 | meateating | meat-eating |
| 31 | 32번 2015_6월_고2_부산교육청_28 | afterclass, bestpaid | after-class, best-paid |
| 32 | 33번 2015_9월_고2_인천교육청_28 | fiveyearold | five-year-old |
| 36 | 37번 2016_9월_고2_인천교육청_28 | spindries (단어칸 spin-dry) | spin-dries |
| 38 | 40번 2017_6월_고2_부산교육청_28 | shortlived (단어칸 short-lived) | short-lived |
| 39 | 41번 2017_9월_고2_인천교육청_29 | brotherinlaw | brother-in-law |
| 41 | 43번 2018_3월_고2_서울교육청_28 | highcarbohydrate | high-carbohydrate |
| 42 | 44번 2018_6월_고2_부산교육청_28 | 'thought provoking'(지문·각주) | thought-provoking |
| 43 | 45번 2018_9월_고2_인천교육청_28 | MarcAntoine | Marc-Antoine |
| 45 | 47번 2019_3월_고2_서울교육청_28 | druggedout (지문과 각주 둘 다) | drugged-out |
| 46 | 48번 2019_6월_고2_부산교육청_29 | highcost provider (단어칸은 high-cost) | high-cost |
| 47 | 49번 2019_9월_고2_인천교육청_29 | everwidening (단어칸 ever-widening) | ever-widening |
| 55 | 57번 2021_9월_고2_인천교육청_29 | deepsea, coldblooded (단어칸 cold-blooded) | deep-sea, cold-blooded |
| 57 | 59번 2022_3월_고2_서울교육청_29 | meaningseeking, selfesteem (단어칸 표제어도 selfesteem) | meaning-seeking, self-esteem (단어칸 포함) |

## C. 오탈자·표기 (중간/낮음)

| 쪽 | 문항(tag) | 문제점 | 제안 수정안 |
|---|---|---|---|
| 31 | 32번 2015_6월_고2_부산교육청_28 | 지시문 '틀린 것은??' 물음표 2개 | '틀린 것은?' |
| 30 | 31번 2015_3월_고2_서울교육청_28 | 'Vihjalmur Stefansson' (정확한 이름은 Vilhjalmur) | 원문 확인 후 Vilhjalmur (원문 오타라면 유지 가능) |
| 32 | 33번 2015_9월_고2_인천교육청_28 | 'Issac Newton' (Isaac) | 원문 확인 후 Isaac |
| 1 | 1번 | 지문 따옴표가 직선(") — 다른 문항은 곡선(“ ”) | 곡선 통일 |
| 20,37,51,56,74,75 | 21, 38, 53, 58, 76, 77번 | 줄표가 U+2015(―) 혼용(다른 문항은 em dash —), 77번은 'seized ―and' 앞에 공백 | — 로 통일, 'seized—and' |
| 39,54,59 | 41(해석), 56, 61번 | 특수 하이픈 U+2010/U+2011(‐ ‑) 사용 — 폰트에 따라 깨질 위험 | 일반 하이픈(-)으로 치환 |
| 9,26,29,41 | 10번(주(州)), 27번(부성(父性)), 30번(청담(淸談)), 43번(고(高)탄수화물) | 한글 해석에 한자 병기 | 의도된 병기가 아니면 한글만 |
| 전체 | 41번 / 44번 | 지시문 변형: '다음 글의 괄호 (A), (B), (C) 안에서…'(41), '다음 (A), (B), (C)의 각 네모…'(44), 16번 '(A)~(C)에서…짝지은 것은?' — 원문 따라 달라 의도라면 OK, 1줄 넘어가 문항번호 배지와 어긋남 | 통일 여부 결정 |

## D. 레이아웃 (낮음)

| 쪽 | 문항 | 문제점 | 제안 |
|---|---|---|---|
| 3쪽부터 전체 | 4번~78번 | 거의 문항당 1쪽, 쪽 하단 40~60% 빈 공간(2쪽·4쪽 등). 2쪽(3번)은 하단이 절반 비는데 4번이 다음 쪽으로 넘어감. 38쪽(39·40번)만 2문항 | 의도(쪽 넘김 방지)라면 유지. 인쇄 매수 줄이려면 짧은 지문 2문항 묶기 |

## 출처 라벨 참고
쪽 출처 라벨은 JSON tag의 학교명을 정식 명칭(부산광역시교육청·인천광역시교육청)으로 표기함(서울·경기도는 그대로). 년·월·번호는 78건 모두 일치.
