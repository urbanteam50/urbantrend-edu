import json,os
B={'yunjung':'7708308c273771104627088e0b1957e5','dahye':'abdb9b8a72760df0e048bb1bd2d29ba3','yonghwan':'e0b1dbde747800ba9fed5d0088474181','eunho':'8274bca88d107d6b16d1a83b4536af38','hawon':'54f2ec0b93764dee00fa3b600a778cb1','joeun':'6764013696bcee9f05b06526c94c7641'}
INK='#141414';CREAM='#F5F2EC';GOLD='#C9A86A';BROWN='#7A6439'
def page(title,inner,bg):
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&family=Noto+Serif+KR:wght@700;900&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&display=swap" rel="stylesheet">
<style>body{{margin:0}}</style>
</helmet>
<div style="width:1080px;height:1350px;box-sizing:border-box;position:relative;overflow:hidden;background:{bg};font-family:'Noto Sans KR',sans-serif;word-break:keep-all;display:flex;flex-direction:column">
{inner}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>
'''
def top(dark,n,total):
    c=CREAM if dark else INK; sub='#8A847A' if dark else '#6B665D'
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:56px 72px 0"><span style="font-family:\'Cormorant Garamond\',serif;font-size:30px;font-weight:600;letter-spacing:0.14em;color:{c}">STAR LAP</span><span style="font-size:24px;font-weight:700;color:{sub}">{n} / {total}</span></div>'
def foot(dark,txt='분당 서현역 · 스타랩아카데미'):
    c='#BDB6A8' if dark else '#4A463F'
    return f'<div style="margin-top:auto;padding:0 72px 56px;font-size:24px;font-weight:500;color:{c}">{txt}</div>'
def eyebrow(t,dark): return f'<div style="font-family:\'Cormorant Garamond\',serif;font-size:30px;letter-spacing:0.3em;color:{GOLD if dark else BROWN}">{t}</div>'
def h(t,size,dark,serif=True): return f'<h1 style="margin:0;font-family:{"\'Noto Serif KR\',serif" if serif else "inherit"};font-weight:900;font-size:{size}px;line-height:1.3;color:{CREAM if dark else INK}">{t}</h1>'
def p(t,dark,size=32): return f'<p style="margin:0;font-size:{size}px;line-height:1.6;font-weight:500;color:{"#D6D0C4" if dark else "#4A463F"}">{t}</p>'

# shared slides
def s_hook(n,tot,eb,title,sub):
    inner=top(True,n,tot)+f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:36px;padding:0 72px">
<div style="align-self:flex-start;background:{GOLD};color:{INK};font-weight:900;font-size:30px;padding:14px 28px;border-radius:999px">10기 수강생 모집 · 1월 개강</div>
{eyebrow(eb,True)}
{h(title,84,True)}
{p(sub,True,34)}
</div>'''+foot(True,'수인분당선 서현역 5번 출구 · 스타랩아카데미')
    return inner,INK
def s_instructors(n,tot,title):
    people=[('yunjung','윤정 부원장','베이직 맨즈컷'),('dahye','다혜 원장','베이직 우먼컷'),('yonghwan','용환 원장','비달사순 ABC'),('eunho','은호 실장','응용 우먼컷'),('hawon','하원 원장','베이직펌'),('joeun','조은 디자이너','베이직 드라이')]
    cards=''.join(f'<div style="display:flex;flex-direction:column;gap:12px"><img src="/_blob/{B[k]}" alt="{nm}" style="width:100%;height:300px;object-fit:cover;object-position:center 18%;display:block"><div style="font-size:30px;font-weight:900;color:{CREAM}">{nm}</div><div style="font-size:24px;font-weight:500;color:{GOLD}">{c}</div></div>' for k,nm,c in people)
    inner=top(True,n,tot)+f'''<div style="display:flex;flex-direction:column;gap:20px;padding:56px 72px 0">{eyebrow("INSTRUCTORS",True)}{h(title,60,True)}</div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px 24px;padding:48px 72px 0">{cards}</div>'''+foot(True,'어반트랜드 · 오브앤미 · 리수헤어 현직 디자이너')
    return inner,INK
def s_classes(n,tot):
    rows=[('BASIC','베이직펌','하원 원장','8강'),('BASIC','베이직 드라이','조은 디자이너','8강'),('JUNIOR','비달사순 ABC','용환 원장','12강'),('JUNIOR','베이직 맨즈컷','윤정 부원장','8강'),('JUNIOR','베이직 우먼컷','다혜 원장','8강'),('SENIOR','응용 우먼컷','은호 실장','8강')]
    r=''.join(f'<div style="display:flex;align-items:center;gap:24px;padding:26px 0;border-bottom:2px solid #D9D3C7"><span style="width:130px;font-size:22px;font-weight:700;letter-spacing:0.08em;color:{BROWN}">{lv}</span><span style="flex:1;font-size:36px;font-weight:900">{c}</span><span style="font-size:26px;color:#4A463F">{t} · {k}</span></div>' for lv,c,t,k in rows)
    inner=top(False,n,tot)+f'''<div style="display:flex;flex-direction:column;gap:20px;padding:56px 72px 24px">{eyebrow("CLASSES",False)}{h("필요한 과목만<br>골라 듣는 6개 클래스",64,False)}</div>
<div style="display:flex;flex-direction:column;padding:0 72px;border-top:3px solid {INK};margin:0 72px;padding:0">{r}</div>'''+foot(False,'커트 · 펌 · 드라이 · 과목별 선택 수강')
    return inner,CREAM
def s_fee(n,tot,title):
    inner=top(False,n,tot)+f'''<div style="display:flex;flex-direction:column;gap:20px;padding:56px 72px 0">{eyebrow("TUITION",False)}{h(title,64,False)}</div>
<div style="display:flex;flex-direction:column;gap:24px;padding:56px 72px 0">
<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px">
<div style="border:2px solid {INK};padding:40px 36px;display:flex;flex-direction:column;gap:16px;background:#FFFFFF"><span style="font-size:28px;font-weight:700;color:#4A463F">일반 (비회원)</span><span style="font-size:30px;font-weight:500">정기교육 월 4회</span><span style="font-size:56px;font-weight:900">월 40만원</span><span style="font-size:26px;color:#4A463F">1과목 월 2회 20만원</span></div>
<div style="background:{INK};color:{CREAM};padding:40px 36px;display:flex;flex-direction:column;gap:16px"><span style="font-size:28px;font-weight:700;color:{GOLD}">멤버십 살롱</span><span style="font-size:30px;font-weight:500">정기교육 월 4회</span><span style="font-size:56px;font-weight:900;color:{GOLD}">월 20만원</span><span style="font-size:26px;color:#D6D0C4">1과목 월 2회 10만원</span></div>
</div>
<div style="background:#FFFFFF;padding:32px 36px;display:flex;flex-direction:column;gap:10px;border-left:0"><b style="font-size:32px">멤버십 살롱은 특강도 50% 할인</b><span style="font-size:28px;line-height:1.6;color:#4A463F">한 번 가입하면 매장 직원 전원이 같은 혜택을 받습니다.</span></div>
</div>'''+foot(False,'교육비는 1인 기준입니다')
    return inner,CREAM
def s_cta(n,tot):
    blk='<div style="background:#E4DFD5"></div>'
    inner=top(True,n,tot)+f'''<div style="display:flex;flex-direction:column;gap:20px;padding:56px 72px 0">{eyebrow("CONTACT",True)}{h("수강 신청 · 교육 문의",68,True)}</div>
<div style="margin:44px 72px 0;border:2px solid {GOLD};padding:36px 40px;display:flex;flex-direction:column;gap:8px"><span style="font-size:28px;font-weight:700;color:{GOLD}">스타랩아카데미 신용환 원장</span><span style="font-size:76px;font-weight:900;color:{CREAM};letter-spacing:0.02em">010-7114-9428</span><span style="font-size:26px;color:#D6D0C4">살롱명 · 이름 · 희망 과목을 함께 남겨주세요</span></div>
<div style="margin:36px 72px 0;background:#FFFFFF;padding:28px;display:grid;grid-template-columns:200px minmax(0,1fr);gap:12px">
<div style="background:{INK};color:{CREAM};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:26px;font-weight:900;text-align:center;line-height:1.3">서현역 AK<span style="font-size:22px;color:{GOLD}">5번 출구</span></div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:96px 56px 96px;gap:8px">{blk}{blk}<div style="background:{GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:24px;font-weight:900;color:{INK};line-height:1.3;text-align:center">스타랩<br>지하 1층</div><div style="grid-column:1 / -1;background:#D9D3C7;display:flex;align-items:center;gap:14px;padding:0 16px;font-size:24px;font-weight:900;color:{INK}"><span style="display:flex;align-items:center"><span style="width:44px;height:4px;background:{INK}"></span><span style="width:0;height:0;border-top:8px solid transparent;border-bottom:8px solid transparent;border-left:12px solid {INK}"></span></span>서현역 로데오거리</div><div style="background:#E4DFD5;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:900;letter-spacing:0.08em;color:{INK}">ZARA</div>{blk}{blk}</div>
</div>'''+foot(True,'경기 성남시 분당구 서현로210번길 16 B1층')
    return inner,INK

C={}
# A: 강사진/브랜드형
os.makedirs('.',exist_ok=True)
C['a']=('A. 현직 강사진',[
 lambda: s_hook(1,5,'HAIR ACADEMY','인턴 기본기,<br>현직 디자이너에게<br>배우세요','지금도 살롱에서 고객을 받는 원장·실장급 디자이너 6명이<br>커트·펌·드라이 기본기를 직접 가르칩니다.'),
 lambda: s_instructors(2,5,'STAR LAP 강사진 6인'),
 lambda: s_classes(3,5),
 lambda: s_fee(4,5,'교육비 안내'),
 lambda: s_cta(5,5)])
# B: 인턴 공감형
def b2():
    inner=top(False,2,5)+f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px;padding:0 72px">
{eyebrow("WHY STAR LAP",False)}
{h("혼자 하는 연습,<br>방향이 맞는지<br>확인받고 계신가요?",72,False)}
<div style="display:flex;flex-direction:column;gap:20px;border-top:3px solid {INK};padding-top:36px">
<div style="display:flex;gap:20px;align-items:baseline"><b style="font-family:'Cormorant Garamond',serif;font-size:44px;color:{BROWN}">01</b><span style="font-size:34px;font-weight:700">현직 원장·실장급 디자이너가 직접 지도</span></div>
<div style="display:flex;gap:20px;align-items:baseline"><b style="font-family:'Cormorant Garamond',serif;font-size:44px;color:{BROWN}">02</b><span style="font-size:34px;font-weight:700">매장에서 바로 쓰는 현장 노하우까지</span></div>
<div style="display:flex;gap:20px;align-items:baseline"><b style="font-family:'Cormorant Garamond',serif;font-size:44px;color:{BROWN}">03</b><span style="font-size:34px;font-weight:700">내 연차에 필요한 과목만 선택</span></div>
</div></div>'''+foot(False)
    return inner,CREAM
def b3():
    lv=[('Basic','1~6개월차','베이직펌 · 베이직 드라이',CREAM,INK),('Junior','6~12개월차','비달사순 ABC · 베이직 맨즈컷 · 베이직 우먼컷','#FFFFFF',INK),('Senior','12~18개월차','응용 우먼컷',INK,CREAM)]
    cards=''.join(f'<div style="background:{bg};color:{fg};border:2px solid {INK};padding:36px 40px;display:flex;flex-direction:column;gap:14px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-family:\'Cormorant Garamond\',serif;font-size:56px;font-weight:600">{a}</span><span style="font-size:30px;font-weight:900">{b}</span></div><span style="font-size:30px;font-weight:500">{c}</span></div>' for a,b,c,bg,fg in lv)
    inner=top(False,3,5)+f'''<div style="display:flex;flex-direction:column;gap:20px;padding:56px 72px 0">{eyebrow("LEVEL GUIDE",False)}{h("내 연차에 맞는<br>클래스부터 시작",68,False)}</div>
<div style="display:flex;flex-direction:column;gap:20px;padding:56px 72px 0">{cards}</div>'''+foot(False,'인턴부터 디자이너 데뷔까지 단계별로')
    return inner,CREAM
def b4():
    rows=[('월','윤정 · 맨즈컷 (1·3주)','하원 · 펌 (2·4주)'),('화','다혜 · 우먼컷 (1·3주)','은호 · 응용 우먼컷 (2·4주)'),('수','조은 · 드라이 (3주)',''),('목','조은 · 드라이 (1주)','용환 · 사순 ABC (2·3·4주)')]
    r=''.join(f'<div style="display:flex;gap:28px;align-items:center;padding:30px 0;border-bottom:2px solid #3A3833"><span style="width:84px;height:84px;flex:none;border-radius:50%;background:{GOLD};color:{INK};display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:900">{d}</span><div style="display:flex;flex-direction:column;gap:8px;font-size:32px;font-weight:700;color:{CREAM}"><span>{a}</span>{f"<span>{b}</span>" if b else ""}</div></div>' for d,a,b in rows)
    inner=top(True,4,5)+f'''<div style="display:flex;flex-direction:column;gap:20px;padding:56px 72px 0">{eyebrow("SCHEDULE",True)}{h("월 · 화 · 수 · 목<br>요일별 수업 안내",64,True)}</div>
<div style="display:flex;flex-direction:column;padding:40px 72px 0">{r}</div>'''+foot(True,'10기 첫 수업 2027년 1월 25일 (월)')
    return inner,INK
C['b']=('B. 인턴 공감형',[
 lambda: s_hook(1,5,'FOR INTERNS','인턴 기간,<br>기술은 언제<br>배우세요?','커트 · 펌 · 드라이 기본기를<br>현직 디자이너에게 제대로 배우세요.'),
 b2,b3,b4,lambda: s_cta(5,5)])
# C: 원장님 멤버십형
def c2():
    inner=top(False,2,5)+f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:44px;padding:0 72px">
{eyebrow("MEMBERSHIP",False)}
{h("멤버십 한 번 가입으로<br>우리 매장 직원<br>전원 혜택",76,False)}
<div style="background:{INK};color:{CREAM};padding:44px 48px;display:flex;flex-direction:column;gap:14px"><span style="font-size:32px;font-weight:700;color:{GOLD}">멤버십 살롱 교육비</span><span style="font-size:88px;font-weight:900;line-height:1.1">50% 할인</span><span style="font-size:30px;color:#D6D0C4">정기교육 · 1과목 수강 · 특강 모두</span></div>
</div>'''+foot(False)
    return inner,CREAM
def c4():
    inner=top(True,4,5)+f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px;padding:0 72px">
{eyebrow("FIRST MONTH",True)}
{h("가입이 고민되신다면<br>첫 달은 멤버십 금액으로<br>먼저 보내보세요",68,True)}
{p("직원들의 만족도를 직접 확인하고<br>가입을 결정하셔도 됩니다.",True,36)}
<div style="display:flex;flex-wrap:wrap;gap:14px">{''.join(f'<span style="border:2px solid #6B665D;color:{CREAM};padding:14px 24px;border-radius:999px;font-size:28px;font-weight:700">{x}</span>' for x in ['베이직펌','베이직 드라이','비달사순 ABC','베이직 맨즈컷','베이직 우먼컷','응용 우먼컷'])}</div>
</div>'''+foot(True)
    return inner,INK
C['c']=('C. 원장님 멤버십형',[
 lambda: s_hook(1,5,'FOR SALON OWNERS','원장님,<br>직원 교육까지<br>혼자 하고 계신가요?','현직 디자이너 강사진이<br>우리 매장 직원 기본기를 대신 잡아드립니다.'),
 c2,lambda: s_fee(3,5,'일반 vs 멤버십 살롱'),c4,lambda: s_cta(5,5)])

# D: 인턴 교육 고민 원장님형
def d_hook():
    inner=top(True,1,6)+f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:36px;padding:0 72px">
<div style="align-self:flex-start;background:{GOLD};color:{INK};font-weight:900;font-size:30px;padding:14px 28px;border-radius:999px">1인 · 소형 매장 원장님께</div>
{eyebrow('INTERN EDUCATION',True)}
{h('인턴 교육,<br>원장님 혼자<br>다 하고 계신가요?',84,True)}
{p('가르칠 시간도, 맡길 곳도 마땅치 않은<br>원장님들을 위한 인턴 교육 해결책',True,34)}
</div>"""+foot(True,'수인분당선 서현역 5번 출구 · 스타랩아카데미')
    return inner,INK
def d_pain():
    items=['직접 가르치자니<br>매장 볼 시간이 없고','디자이너에게 부탁하자니<br>눈치가 보이고','막상 시키면<br>직원들은 싫어하고','가르쳐도 제대로 하고 있는지<br>확신이 없고','외부 교육은 멀고<br>교육비는 부담되고']
    rows=''.join(f'<div style="display:flex;gap:28px;align-items:center;padding:26px 0;border-bottom:2px solid #D9D3C7"><span style="width:56px;height:56px;flex:none;border:4px solid {INK};display:flex;align-items:center;justify-content:center"><span style="width:26px;height:14px;border-left:6px solid {BROWN};border-bottom:6px solid {BROWN};transform:rotate(-45deg) translate(2px,-3px)"></span></span><span style="font-size:36px;font-weight:700;line-height:1.4">{t}</span></div>' for t in items)
    inner=top(False,2,6)+f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 72px 40px">
<div style="display:flex;flex-direction:column;gap:20px;margin-bottom:28px">{eyebrow('CHECK',False)}{h('이런 고민,<br>한 번쯤 해보셨죠?',68,False)}</div>
<div style="border-top:3px solid {INK}">{rows}</div></div>"""+foot(False)
    return inner,CREAM
def d_solution():
    ppl=['yunjung','dahye','yonghwan','eunho','hawon','joeun']
    faces=''.join(f'<img src="/_blob/{B[k]}" alt="" style="width:100%;aspect-ratio:1/1;object-fit:cover;object-position:center 18%;border-radius:50%;display:block;border:3px solid {GOLD}">' for k in ppl)
    inner=top(True,3,6)+f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:44px;padding:0 72px 40px">
{eyebrow('SOLUTION',True)}
{h('인턴 교육은<br>스타랩에 맡기세요',80,True)}
<div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px">{faces}</div>
{p('지금도 살롱에서 고객을 받는 원장·실장급 디자이너 6명이<br>커트 · 펌 · 드라이 기본기를 직접 가르칩니다.',True,32)}
<div style="border-left:6px solid {GOLD};padding:8px 0 8px 28px;font-size:40px;font-weight:900;color:{CREAM};line-height:1.4">원장님은<br>매장 운영에만 집중하세요</div>
</div>"""+foot(True,'어반트랜드 · 오브앤미 · 리수헤어 현직 디자이너')
    return inner,INK
def d_near():
    blk='<div style="background:#E4DFD5"></div>'
    inner=top(False,4,6)+f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px;padding:0 72px 40px">
{eyebrow('LOCATION',False)}
{h('멀리 갈 필요 없이,<br>서현역에서',76,False)}
{p('수인분당선 서현역 5번 출구에서 로데오거리 따라 직진.<br>월 · 화 · 수 · 목, 과목별로 정해진 요일에 수업합니다.',False,32)}
<div style="background:#FFFFFF;border:2px solid {INK};padding:28px;display:grid;grid-template-columns:200px minmax(0,1fr);gap:12px">
<div style="background:{INK};color:{CREAM};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:28px;font-weight:900;text-align:center;line-height:1.3">서현역 AK<span style="font-size:24px;color:{GOLD}">5번 출구</span></div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:110px 60px 110px;gap:8px">{blk}{blk}<div style="background:{GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:26px;font-weight:900;color:{INK};line-height:1.3;text-align:center">스타랩<br>지하 1층</div><div style="grid-column:1 / -1;background:#D9D3C7;display:flex;align-items:center;gap:14px;padding:0 16px;font-size:26px;font-weight:900;color:{INK}"><span style="display:flex;align-items:center"><span style="width:48px;height:4px;background:{INK}"></span><span style="width:0;height:0;border-top:9px solid transparent;border-bottom:9px solid transparent;border-left:13px solid {INK}"></span></span>서현역 로데오거리</div><div style="background:#E4DFD5;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:900;letter-spacing:0.08em;color:{INK}">ZARA</div>{blk}{blk}</div>
</div></div>"""+foot(False,'경기 성남시 분당구 서현로210번길 16 B1층')
    return inner,CREAM
def d_cost():
    inner=top(True,5,6)+f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:36px;padding:0 72px 40px">
{eyebrow('TUITION',True)}
{h('교육비 부담은<br>절반으로',80,True)}
<div style="background:{CREAM};color:{INK};padding:40px 44px;display:flex;flex-direction:column;gap:18px">
<span style="font-size:30px;font-weight:700;color:{BROWN}">멤버십 살롱 정기교육 (월 4회)</span>
<div style="display:flex;align-items:baseline;gap:24px;flex-wrap:wrap"><span style="font-size:36px;font-weight:700;color:#6B665D;text-decoration:line-through">월 40만원</span><span style="font-size:88px;font-weight:900;line-height:1">월 20만원</span></div>
<span style="font-size:30px;font-weight:500;color:#4A463F">1과목 (월 2회) 20만원 → 10만원 · 특강 50% 할인</span>
</div>
<div style="display:flex;flex-direction:column;gap:16px">
<div style="font-size:34px;font-weight:700;color:{CREAM}"><span style="color:{GOLD}">한 번 가입</span>으로 매장 직원 전원 같은 혜택</div>
<div style="font-size:34px;font-weight:700;color:{CREAM}"><span style="color:{GOLD}">첫 달</span>은 멤버십 금액으로 먼저 보내보기</div>
</div></div>"""+foot(True,'교육비는 1인 기준입니다')
    return inner,INK
C['d']=('D. 인턴 교육 고민 원장님형',[d_hook,d_pain,d_solution,d_near,d_cost,lambda: s_cta(6,6)])

boards={};order=[];notes={}
y=300
for key,(name,slides) in C.items():
    notes['title_'+key]={"x":0,"y":y-260,"text":name+" 캐러셀 (1080×1350)","kind":"title1","maxW":5600,"page":"ads"}
    for i,f in enumerate(slides,1):
        inner,bg=f()
        if 'flex:1;display:flex' not in inner:
            i0=inner.index('</div>',inner.index('/ ',inner.index('STAR LAP')))+6
            i1=inner.index('<div style="margin-top:auto')
            inner=inner[:i0]+'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px">'+inner[i0:i1].replace('padding:56px 72px 0','padding:0 72px',1)+'</div>'+inner[i1:]
        path=f'Ad{key.upper()}{i}.dc.html'
        open(path,'w',encoding='utf-8').write(page(f'{name} {i}장',inner,bg))
        boards[path]={"x":(i-1)*1160,"y":y,"w":1080,"h":1350,"page":"ads","title":f'{name} {i}'}
        order.append(path)
    y+=1350+420
c=json.load(open('canvas.json'))
c['pages']=[{"id":"detail","name":"상세페이지"},{"id":"ads","name":"인스타 광고"}]
c['boards']['Main.dc.html']['page']='detail'
c['boards'].update(boards);c['order']=['Main.dc.html']+order;c['notes'].update(notes)
json.dump(c,open('canvas.json','w'),ensure_ascii=False)
print(order)
