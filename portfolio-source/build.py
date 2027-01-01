from pathlib import Path
import json,html
m=json.loads(Path('assets/manifest.json').read_text())
P=[]
def src(old,num,alt): 
 a=m[str(old)]['images'][num-1]
 return f'<img src="assets/{a["file"]}" alt="{html.escape(alt)}">'
def fig(old,num,caption,cls=''):
 return f'<figure class="{cls}">{src(old,num,caption)}<figcaption>{caption}</figcaption></figure>'
def links(old,names):
 return '　'.join(f'<a href="{html.escape(url)}">{html.escape(label)}</a>' for url,label in zip(m[str(old)]['links'],names))
def link(page,label):return f'<a href="#page-{page:02}">{label}</a>'
def section(label,body):return '<div class="part"><h3>'+label+'</h3>'+body+'</div>'
def body(txt):return '<p>'+txt+'</p>'
def outcome(main,sub=''):return f'<div class="outcome"><div class="metric">{main}</div><p>{sub}</p></div>'
def small(s):return f'<p class="fine">{s}</p>'
def grid(left,right,typ='case'):return f'<div class="grid {typ}"><div>{left}</div><div>{right}</div></div>'
def twocol(a,b):return f'<div class="two">{a}{b}</div>'
def table(rows,classes=''):
 return '<table class="'+classes+'"><thead><tr>'+''.join('<th>'+x+'</th>' for x in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in r)+'</tr>' for r in rows[1:])+'</tbody></table>'
def steps(arr):
 return '<div class="steps">'+''.join(f'<div><small>{i+1:02}</small>{t}</div>' for i,t in enumerate(arr))+'</div>'
def page(k,employer,period,title,sub,content,source='',urls='',typ='case'):
 P.append(f'<section class="sheet {typ}" id="page-{k:02}"><header><span>{employer}</span><span>{period}</span></header><h1>{title}</h1><p class="sub">{sub}</p><div class="content">{content}</div><footer><span>{source}</span><span class="refs">{urls}</span><span>{k:02} / 18</span></footer></section>')
def case_parts(context,task,action,result):return section('문제',body(context))+section('목표',body(task))+section('내 역할과 실행',body(action))+section('결과',result)
op='2025.07~현재 | PM · Senior PM (2026.07 진급)'
go='2022.12~2025.06 | 콘텐츠 개발 매니저'
pd='2026.12.16~2027.01.01 16:00 중간집계 · 진행 중'
# Cover and career overview
P.append('<section class="sheet cover" id="page-01"><header><span>PORTFOLIO / 2026</span></header><div class="cover-inner"><h1><span>Product Manager</span><br>Portfolio</h1><h2>한연희</h2><p>교육 상품 · 학습 플랫폼</p><p><a href="mailto:jess0884@gmail.com">jess0884@gmail.com</a><br><a href="https://hanyeonhee.github.io/">hanyeonhee.github.io</a></p></div><footer><span>2026.12</span><span></span><span>01 / 18</span></footer></section>')
page(2,'PROFILE','경력 5년 7개월 · 한연희','사용자 문제를 발견하고 개선으로 연결하는 PM','교육 상품 · 학습 플랫폼 | 근거를 바탕으로 우선순위를 정하고 실행',twocol(
'<div class="profilecol"><h2>Experience</h2><h3>DUOTONE · OPENPATH</h3><p class="fine">2025.07~현재 | PM (2026.07 Senior PM 진급)</p><p>국비 훈련 기획·모집 개선, 연간 컨퍼런스, LMS 이관, VOD 멤버십 개선</p><h3>goorm · EDU BIZ</h3><p class="fine">2022.12~2025.06 | 콘텐츠 개발 매니저</p><p>국비 훈련 과정 기획·개선, 팀 프로젝트 과정 개설, 사내 해커톤 1위·3위</p><h3>eBrain · OKKY</h3><p class="fine">2020.10~2022.04 | 콘텐츠 에디터</p><p>개발자 커뮤니티 세미나, 컨퍼런스, 콘텐츠 기획</p></div>',
'<div class="profilecol"><h2>Education</h2><h3>Apple Developer Academy</h3><p>@POSTECH · 1기 수료</p><p class="fine">2022.03~2022.11</p><h3>멋쟁이사자처럼</h3><p>명지대학교 서울 · 7기 수료</p><p class="fine">2019.03~2020.02</p><h3>명지대학교</h3><p>디지털콘텐츠디자인학과 졸업</p><p class="fine">2018~2026</p></div>')+'<div class="profile-evidence"><h2>일하는 방식과 결과</h2><div class="pillars"><div><h3>01 · 데이터를 근거로 판단</h3><p>방문·지원서 클릭과 전년도 참여율을 분석해 광고·지원 경로 개선안을 제안.</p><b>33명 지원 → 24명 참여(73%)</b><small>전년도 실적을 예측 기준으로 활용 · '+link(3,'사례')+'</small></div><div><h3>02 · 학습자 문제를 상품으로 해결</h3><p>수료생의 실무 경험 부족 의견을 팀 프로젝트형 심화 과정으로 구체화.</p><b>PROFECT 신규 과정 개설</b><small>과정 구성·커리큘럼·운영 담당 · '+link(11,'사례')+'</small></div><div><h3>03 · 실행과 사업 결과를 연결</h3><p>컨퍼런스 회고를 다음 기획에 반영하고 LMS 권한·VOD 보호 기능 검수.</p><b>팀 판매액 약 986만 원 · LMS 3개 모듈</b><small>팀 실적 · '+link(7,'컨퍼런스')+' · '+link(8,'LMS')+'</small></div></div></div>','한연희 · PM','',typ='summary')
# 03 recruitment
left=case_parts('주니어 UX/UI 디자이너는 실무 프로젝트 경험이 부족했고, 팝업에 없는 과정은 이벤트 메뉴에서만 찾을 수 있었다.','실무형 국비 훈련 기획과 과정 지원 경로 개선.','24일·192시간 오프라인 과정을 기획·운영. 홈에서 두 과정을 비교하고 전용 메뉴로 접근하도록 지원 경로 개선.',
'<div class="metrics"><div><b>23명</b><span>과정 수료</span></div><div><b>4.6 / 5</b><span>수강 만족도</span></div><div><b>2개</b><span>후속 과정 심사 합격</span></div></div>')+'<div class="pair thumbs">'+fig(3,1,'개선 전 · 팝업 한 과정')+fig(3,2,'개선 후 · 홈에서 두 과정 비교')+'</div>'
right='<h2>2027 포트폴리오 과정 모집 전망 및 대응안</h2>'+fig(3,3,'실선: 집계값 / 점선: 마감 시점 지원자 수 전망','wide forecast')+'<div class="soft"><h3>전년도 모집 결과</h3><div class="metrics line"><div><b>33명</b><span>지원</span></div><div class="arrow">→</div><div><b>24명 (약 73%)</b><span>실제 참여</span></div></div><p>전년도 참여 비율을 참고해 마감 전 문자·광고 집중과 내일배움카드 확인을 제안. 릴스 영상 광고 소재 집행.</p></div>'
page(3,'DUOTONE / OPENPATH · 01',op,'UX/UI 교육 과정 기획·운영 및 모집 개선','포트폴리오·디자인시스템 국비 훈련',grid(left,right),'출처: 기수별 지원 추이 및 모집 운영 자료',links(3,['국비 과정 안내','릴스 영상'])+'　'+link(4,'날짜별 모집 흐름')+'　'+link(5,'광고 분석'))
# 04 graph
left=section('확인한 흐름',body('12/16~17 지원서 클릭 25회(광고 5회, 그 외 20회). 12/30~31에는 방문자 3,346명, 클릭 17회(광고 4회), 실제 지원 7건. 방문자가 늘어도 클릭이 함께 늘지는 않았다.'))+section('해석할 때 주의할 점',body('방문, 지원서 클릭, 실제 지원은 집계 기준이 다르다. 같은 날짜의 수치를 나눠 실제 지원 전환율로 해석하지 않는다.'))+small('12/4~10 실제 지원 2건은 그래프에서 제외. 1/1은 16시까지 방문·클릭만 집계했고 실제 지원은 집계 전. 모두 전체 경로의 지원이며 광고 기여로 해석하지 않음.')
page(4,'DUOTONE / OPENPATH · 01 · 모집 흐름','2026.12.11~2027.01.01 · 1/1 16:00 중간집계','방문부터 실제 지원까지, 날짜별로 살펴보기','8주 완성 실무형 UX/UI 포트폴리오 과정 모집',grid(left,fig(4,1,'날짜별 상세페이지 방문자, 지원서 클릭, 실제 지원 (원본 그래프)','tall graph'),'data'),'출처: GA4, 지원서 응답 일시 기준 모집 집계',link(5,'소재별 광고 분석'),typ='data')
# 05 creative
page(5,'DUOTONE / OPENPATH · 01 · 광고 성과 분석',pd,'릴스는 유입 비용이 낮았지만 지원서 클릭 비용은 비슷했다','8주 완성 실무형 UX/UI 포트폴리오 과정 모집', 
section('내 역할과 실행',body('Meta 이미지·영상 소재 집행. GA4로 지원서 클릭까지 분석하고, 노출 지면과 연령대 조정에 참여해 예산 및 지원 경로 개선안을 제안.'))+
table([['소재','광고비','LPV당 비용','지원서 클릭','클릭당 비용'],['릴스 4종','675,655원','<strong>111원</strong>','11회','61,423원'],['이미지 7종','361,142원','333원','6회','60,190원'],['다시 보여주기(리타겟)','217,504원','–','12회','<strong>18,125원</strong>']],'data-table')+
twocol('<div class="soft">'+section('핵심 결과',body('<b>릴스 LPV 비용 67% 낮음.</b> 지원서 클릭당 비용 차이는 작았다. 리타겟 광고는 클릭당 비용이 더 낮았으나 집행 조건이 다르다.'))+'</div>','<div class="soft">'+section('광고 집행 흐름',body('8주 PF 릴스(33) LPV당 76원. 오픈→마감 광고 LPV당 256→145원(-43%), CTR 2.38→3.38%(+1%p).'))+'</div>')+
small('LPV: 랜딩 페이지 조회. 1만원 이상 집행 소재만 비교했고 이름이 깨진 일부 방문은 제외. 기간·대상·집행 조건이 다르며 12/31~1/1 GA 처리 후 달라질 수 있음. 개인의 인과 성과가 아닌 광고 집계.'),
'출처: Meta Ads 보고서, GA4 및 과정 모집 중간집계',links(5,['릴스 소재 보기'])+'　'+link(4,'날짜별 흐름')+'　'+link(6,'유입 경로 비교'),typ='data')
# 06 GA source
page(6,'DUOTONE / OPENPATH · 01 · 지원 행동 분석','2026.12.16~31 GA4 · 1/1 중간집계','방문 대비 지원서 클릭은 비광고 경로에서 더 높았다','8주 완성 실무형 UX/UI 포트폴리오 과정 모집',
table([['유입 경로','상세페이지 최초 진입','지원서 클릭','방문 대비'],['Meta 광고','8,378회','35회','0.4%'],['비광고','250회','28회','<strong>11.2%</strong>']],'data-table')+
twocol('<div>'+section('관찰한 결과',body('광고 유입은 97%였으나 방문 대비 지원서 클릭 비율은 비광고 경로에서 더 높았다. 세미나 페이지를 먼저 방문한 30회는 제외했다.'))+section('이전 소재 집계(12/3~15)',table([['소재','IG CTR','GA 방문자','클릭'],['‘30명’ 이미지','3.68%','556명','3회(0.5%)'],['강사 소재','2.17%','732명','14회(1.9%)']])+small('CTR은 인스타그램만이며 GA4는 채널 범위가 다름. 클릭 수가 적어 인과로 해석하지 않음.'))+'</div>',
'<div>'+section('모집 현황',outcome('22건','12/31 기준 전체 경로 지원, 그중 12/28~31 지원 10건.'))+section('다음 검증',body('LPV 비용과 지원서 클릭당 비용을 함께 비교해 소재와 예산을 판단. 같은 조건에서 재검증하고 유입 이후 지원 경로를 개선한 뒤 실제 지원과의 연결을 별도로 확인.'))+small('방문·클릭 횟수는 동일 사용자의 중복이나 실제 지원 여부를 구분하지 않는다. 광고 기여나 실제 지원 전환율로 해석하지 않는다.')+'</div>'),
'출처: GA4 및 과정 모집 자료(중간집계)',link(4,'날짜별 그래프')+'　'+link(5,'소재별 광고 분석'),typ='data')
# 07 conference 
left=section('문제',body('2025년 설문과 운영 회고에서 실무 사례와 도구 시연을 선호한다는 점을 확인.'))+section('목표',body('지난 회차에서 배운 점을 다음 프로그램과 판매 방식에 반영.'))+section('내 역할과 실행',body('동료와 기획·운영. 연사 7명, 패널토크 2회 구성. 단계별 얼리버드와 다시보기 단독 상품 출시. 현장 부담을 줄이기 위해 라이브 송출과 부스 운영 제외.'))+'<div class="pair thumbs">'+fig(6,1,'2025 행사 현장')+fig(6,2,'2026 현장 세션')+'</div>'
right='<h2>팀 성과 · 연도별 집계</h2>'+twocol('<div class="soft"><h3>2025</h3><p>디자이너와 AI, 함께하는 변화</p>'+outcome('144명','오프라인 결제자')+outcome('122명','온라인 결제자')+small('9/17 기준 누적 집계')+'</div>','<div class="soft"><h3>2026</h3><p>AI 시대, 디자이너의 관점</p>'+outcome('123명','구매자')+outcome('약 986만 원','판매액')+small('25일간 팀 판매 집계')+'</div>')+'<div class="soft">'+section('2025 회고 → 2026 적용',body('설문 46명, 만족도 3.52/5. 실무 사례·도구 시연 선호를 2026년 프로그램과 판매 방식에 반영.'))+'</div>'
page(7,'DUOTONE / OPENPATH · 02',op,'OPEN SQUARE 2025·2026: 회고를 다음 행사에 반영','연간 디자이너 컨퍼런스 · 팀 공동 기획',grid(left,right),'출처: 2025년 결제 추세·만족도 조사 및 회고, 2026년 팀 집계')
# 08 LMS
left=case_parts('학습자, 강사, 운영팀의 기능과 권한이 다르고 VOD 무단 공유 위험도 있었다.','역할에 맞는 이용 환경과 콘텐츠 접근 권한 설계.','이관 일정 조율과 검수 2회. AI로 Figma·코드·기존 사이트를 대조하고 실제 동작은 팀이 확인.',outcome('LMS 3개 모듈','팀 오픈: VOD 재생 권한 보호, 운영 현황, 강의 탐색. 유료 VOD에는 DRM을 적용.'))
right=fig(7,1,'검수 진행 현황 대시보드','wide')+section('후속 검증',body('학습자, 강사, 관리자 등 역할별 주요 업무 완료율을 확인할 예정.'))
page(8,'DUOTONE / OPENPATH · 03',op,'원격훈련 LMS 이관: 역할별 권한과 콘텐츠 보호','2026 · 학습자의 이용 경험과 운영 효율 개선',grid(left,right),'출처: LMS 이관 검수 현황')
#09 membership
left=case_parts('VOD 개별 구매 부담을 낮추고 구독자가 꾸준히 방문할 이유가 필요했다.','구독자가 계속 이용할 수 있는 실무 콘텐츠 제공.','3~11월 뉴스레터 9회 발송, 제목·발송 시점·수신 대상 조정. AI 세미나 4회 운영 및 디자인시스템 기본 VOD 기획.',outcome('+5.4%p','뉴스레터 평균 오픈율 24.1%→29.5%(3~5월 대비 6~11월 발송별 평균).'))
right=fig(7,2,'스티비 · 2026년 3~11월 뉴스레터 발송 통계','wide')+section('후속 검증',body('VOD 재방문율과 구독 갱신율을 별도로 확인해야 한다.'))
page(9,'DUOTONE / OPENPATH · 04',op,'연간 VOD 멤버십 운영: 꾸준히 이용할 이유 만들기','2025~2026 · 연간 구독 혜택과 학습 경험',grid(left,right),'출처: 스티비 2026년 3~11월 발송 통계')
#10 goorm
left=case_parts('기수별 수강생과 강사의 의견을 다음 과정에 반영해야 했다.','국비 훈련 과정의 커리큘럼과 운영 품질 개선.','4단계 커리큘럼 설계. 강사 면접, 시험 출제, 평가, 팀 프로젝트 심사 참여. KDT 제안, 구름EDU 기획·검수, ROUTE 기획.',body('기획한 커리큘럼은 kt cloud TECH UP 프로덕트 디자인 과정(2026년, 7개월, 50명)의 전신.'))+steps(['만족도 조사<br>수료생 의견','강사 인터뷰<br>개선점 파악','커리큘럼과 운영에 반영'])
right=fig(8,1,'딥다이브 수강생 작업 화면 · 구름 공식 블로그(2024.12)','wide')+'<h2>4단계 커리큘럼</h2>'+steps(['문제 정의','UX 설계·<br>프로토타입','디자인 QA·<br>시스템','디자이너 코딩'])
page(10,'goorm · 01',go,'회차별 의견을 반영해 국비 훈련 과정 개선','구름톤 딥다이브 프로덕트 디자이너 과정 · KDT · 약 7개월 온라인',grid(left,right),'2023~2025 · SW 교육 플랫폼 goorm',links(8,['수강생 작업','딥다이브','TECH UP']))
#11 profect
left=case_parts('KDT 수료생이 실무 팀 프로젝트 경험이 부족하다고 지적.','수료생이 실무 프로젝트를 경험할 수 있는 심화 과정 설계.','강의 대신 100% 팀 프로젝트로 진행하는 풀스택·클라우드 엔지니어링 과정 제안. 과정 구성, 커리큘럼과 운영 전담.',body('팀 프로젝트 중심 단기 과정 개설·운영.'))+steps(['수료생 의견','실무형 과정 설계','개설·운영'])
right='<div class="pair posters">'+fig(9,1,'PROFECT 커리큘럼 소개')+fig(9,2,'PROFECT 공식 모집 자료')+'</div>'
page(11,'goorm · 02',go,'팀 프로젝트형 실무 심화 과정 PROFECT 기획·운영','2024~2025 · 풀스택·클라우드 엔지니어링 · 약 2개월 오프라인',grid(left,right),'출처: PROFECT 공식 모집 자료',links(9,['과정 안내']))
#12 hackathon
left=case_parts('일반형 문제를 함수형으로 바꾸는 데 건당 약 20분이 걸렸다.','함수형 문제 수요를 파악하고 변환 작업을 자동화.','설문을 제안하고 자동 변환 도구 기획과 UI 디자인 담당. 팀 의견을 반영해 조작 흐름 개선.',outcome('약 20분 → 1분 내외','프로토타입 기준 건당 변환 시간. 팀 5개 중 1위.'))+steps(['50여 명 중<br>81% 함수형 선호','변환 도구<br>기획·UI 설계','체크박스·버튼<br>진행률 표시'])
right=fig(10,1,'푸르미 시연 영상 · 구름 기술 블로그','wide')+small('함수형 코딩 문제: 입출력 처리 없이 주어진 함수에 풀이 로직을 작성하는 유형.')
page(12,'goorm · 03',go,'푸르미: 코딩 문제 변환 도구, 사내 해커톤 1위','2023 · 기획·UI 디자인 · 4인 팀 · 5개 팀 중 1위',grid(left,right),'개인: 서비스 기획·UI 디자인 / 팀: 수상·프로토타입',links(10,['시연 및 기술 블로그']))
#13 gps
left=case_parts('특정 시기에 사업제안서 작성이 몰려 비슷한 내용을 반복 작성.','제안요청서부터 발표자료까지 작성 과정을 간소화.','UX·UI 디자인 담당. 개발자 1명의 구현 부담을 줄이기 위해 Vapor GDS의 기존 컴포넌트 활용.',outcome('약 20시간','팀 RAG 프로토타입 완성, 사내 활용 가능성 검토. 해커톤 3위.'))+steps(['제안요청서<br>업로드','목차 생성','항목별 초안','발표자료'])
right=fig(11,1,'GPS 프로토타입 · 구름 기술 블로그','wide')
page(13,'goorm · 04',go,'GPS: 사업제안서 생성 서비스, 사내 해커톤 3위','2024 · UX·UI 디자인 · 3인 팀',grid(left,right),'개인: UX·UI 디자인 / 팀: 수상·프로토타입',links(11,['프로토타입','Vapor GDS']))
#14 okky
left=case_parts('개발자 회원이 궁금해하는 주제로 세미나를 열 필요가 있었다.','회원 관심사에 맞는 행사와 콘텐츠 기획.','월간 세미나와 유료 OKKYCON 2021 기획. 뉴스레터와 개발자 인터뷰 연재, 행사 홍보물과 세션 영상 제작.',outcome('약 4.8만 회','세션 영상 14편 누적 조회수'))
right=fig(12,1,'OKKYCON 2021 및 OKKY 뉴스레터 · 공식 자료','wide')
page(14,'eBrain / OKKY · 01','2020.10~2022.04 | 콘텐츠 에디터 (프리랜서)','개발자 관심사에 맞춘 세미나와 컨퍼런스 기획','OKKY(회원 13만 명) · 월간 세미나 및 OKKYCON 2021 「협업의 기술」',grid(left,right),'2021~2022 · 개발자 커뮤니티 콘텐츠 기획·운영',links(12,['OKKYCON 2021','OKKY']))
#15 Muse
left=case_parts('공개 정보를 요약하는 데 그치지 않고 사용자가 하루를 기록하고 돌아보는 경험을 탐색.','Gemini API로 일기를 쓰고 감정에 맞는 음악을 추천하는 서비스 기획.','PM으로 아이디어를 정리하고 팀 회의 진행. 초기 시안에서 하단 메뉴를 빼고 핵심 기능에 집중.',body('Google Gemini API Developer Competition 출품. 클라이언트 및 서버 소스코드 공개.'))+steps(['대화·글로<br>일기 작성','감정에 맞는<br>음악 추천','기록과 음악으로<br>하루 돌아보기'])
right=fig(13,1,'Muse Diary 디자인 시안 · 팀원 프로젝트 회고','wide')
page(15,'SIDE PROJECT · MUSE DIARY','PM · 팀 프로젝트','AI로 기록하고 음악으로 하루를 돌아보는 앱 Muse Diary','2024 · Google Gemini API Developer Competition',grid(left,right),'PM · 아이디어 및 서비스 흐름 기획',links(13,['프로젝트 회고','GitHub 소스코드']))
#16 two project summary
a='<div class="casecol"><h2>당근채찍</h2>'+section('Product',body('청년의 소비 습관을 개선하는 챌린지·가계부 앱'))+section('내 역할',body('서비스 UI·UX 디자인 · 팀 프로젝트'))+section('팀 성과',outcome('과학기술정보통신부 장관상','마이 핀테크 서비스 해커톤 대상 · 학생 부문 1위(2022).'))+'<div class="pair mini-pics">'+fig(14,1,'홈·챌린지 UI')+fig(14,2,'기간별 가계부 UI')+'</div>'+small('Behance 공개 이미지')+'</div>'
b='<div class="casecol"><h2>merging (머징)</h2>'+section('Product',body('커밋과 커뮤니티로 개발자가 꾸준히 성장하도록 돕는 앱'))+section('내 역할',body('Apple Developer Academy @POSTECH 1기 활동 중 iOS·Android·Web 기획과 디자인 참여'))+section('팀 성과',outcome('App Store ‘오늘의 앱’ 선정','2022년 팀 프로젝트'))+'<div class="triple mini-pics">'+fig(14,3,'App Store 공개 이미지')+fig(14,4,'')+fig(14,5,'')+'</div></div>'
page(16,'SIDE PROJECTS · RECOGNITION','2022 · 팀 프로젝트','당근채찍과 merging (머징)','핀테크 서비스 디자인, 개발자 커뮤니티 앱 기획·디자인',twocol(a,b),'제품 수상과 선정은 팀 성과이며 개인 역할은 별도로 표시.',links(14,['당근채찍 디자인','App Store','선정 소식']),typ='summary')
#17 research LLM
page(17,'RESEARCH · 01','탐색 연구 · 2026.11.14 중간 평가','구체적인 지시는 근거 추적을 돕지만 수치 정확성의 차이는 작았다','대화형 LLM의 UX 조사 설계·분석 과업 평가',
'<div class="research-intro">'+section('검증 방법',body('설계·분석 6개 과업을 4개 기준(총 24개)으로 나누어 LLM이 채점. 짧은 지시와 구체적인 지시를 비교했다.'))+'</div>'+
table([['평가 항목 (점)','짧은 지시','구체적인 지시'],['사용성 테스트 근거 추적','3.00','<strong>4.67</strong>'],['설문 수치 정확성','2.11','<strong>2.22</strong>']],'data-table big')+
twocol('<div class="soft">'+section('별도 사람 평가',body('실제 자료 P2 결과물 17개에서 선별한 30문장을 사람이 별도 평가. 2026.11.14 기준 진행 중.'))+'</div>','<div class="soft">'+section('해석 범위',body('표는 LLM 예비 채점 평균이다. 사람의 평가 결과와 동일하게 보거나, 수치 정확성이 확보됐다고 단정하지 않는다.'))+'</div>'),
'출처: 소논문 · 연구 중간 평가',links(15,['소논문 공개본','장표 공개본'])+'　'+link(18,'사용성 테스트'),typ='data')
#18 research UT
left=section('검증 방법',body('비대면 주문 확인 시안. 정답 금액 116,100원(실제 결제 없음). Maze 보고 화면 도달 성공률은 두 시안 모두 100%.'))+table([['응답','쿠폰 직접 적용','가격 인하 자동 반영'],['결제 금액 정확히 응답','7건 중 1건','6건 중 4건'],['최저가 여부 ‘모르겠다’','7건 중 4건','6건 중 5건']])+section('해석 범위',body('7·6은 금액 문항 응답 수(성공률 분모 아님). 순서를 고정한 비대응 비교여서 개선 효과를 단정할 수 없음.'))+section('후속 검증',body('자동 할인 조건에서도 6건 중 5건이 최저가인지 모르겠다고 응답. 가격 인하 근거 표시와 최저가 판단의 관계는 더 검증해야 함.'))
right='<h2>가격 인하 자동 반영 프로토타입</h2><div class="triple phones">'+fig(15,1,'홈 · 가격 인하 알림')+fig(15,2,'장바구니 · 할인 반영')+fig(15,3,'주문 확인 · 총 결제 금액')+'</div>'
page(18,'RESEARCH · 02','2026.11.09 Maze 보고서 확인','화면 도달과 결제 금액 이해는 달랐다','탐색 연구 · 사용성 테스트',grid(left,right),'출처: 소논문 · Maze 리포트(2026.11.09 확인)',links(15,['소논문 공개본','장표 공개본'])+'　'+link(17,'LLM 평가'),typ='data')
assert len(P)==18
css='''@font-face{font-family:Pretendard;src:url(assets/Pretendard-Regular.ttf) format("truetype");font-weight:400;font-display:block}
:root{--blue:#2855d9;--ink:#15171c;--text:#323743;--muted:#55606b;--line:#d9dfe8;--soft:#eef3ff}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#edf0f5;color:var(--ink);font:16px/1.45 Pretendard,"Noto Sans KR",sans-serif;word-break:keep-all} main{margin:0 auto;padding:16px 0}
.sheet{width:1280px;height:720px;margin:0 auto 20px;background:white;padding:37px 54px 52px;position:relative;overflow:hidden;break-after:page}
.sheet:last-child{break-after:auto}header{display:flex;justify-content:space-between;align-items:center;color:var(--blue);font-weight:700;letter-spacing:.05em;font-size:14px}
header span+span{color:var(--muted);font-weight:400;letter-spacing:0}
h1,h2,h3,p,figure{margin:0}h1{font-size:34px;letter-spacing:-.045em;line-height:1.20;margin:16px 0 4px;font-weight:800}h2{font-size:21px;letter-spacing:-.025em;line-height:1.3;margin:0 0 7px}h3{font-size:14px;letter-spacing:.015em;color:var(--blue);font-weight:750;margin:0 0 4px}
.sub{font-size:16px;color:var(--muted);margin-bottom:17px}.content{min-width:0}.grid{display:grid;grid-template-columns:minmax(0,445px) minmax(0,1fr);column-gap:36px;align-items:start}
.grid.data{grid-template-columns:minmax(0,310px) minmax(0,1fr)}.grid>div,.two>div{min-width:0}.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}.part{margin-bottom:13px}.part p{margin-bottom:4px;color:var(--text)}.fine{font-size:13px;line-height:1.40;color:var(--muted);margin:6px 0}
.soft{background:var(--soft);border-left:3px solid var(--blue);padding:14px 17px;margin-top:12px}.soft .part:last-child{margin-bottom:0}.metrics{display:flex;align-items:center;gap:24px;margin-top:5px}.metrics>div{flex:1}.metrics .arrow{flex:0;color:var(--blue)}.metrics b,.metric{color:var(--blue);font-size:35px;line-height:1.14;letter-spacing:-.04em;font-weight:800;display:block}.metrics span,.outcome p{font-size:14px;color:var(--text);display:block;margin-top:4px}.metrics.line b{font-size:29px}.metric{font-size:34px}.outcome{padding:9px 0 7px;border-top:1px solid var(--line)}.outcome + .outcome{margin-top:9px}
img{display:block;max-width:100%;width:100%;height:auto;object-fit:contain}figure{margin-top:10px}figure img{max-height:365px}figcaption{color:var(--muted);font-size:12px;line-height:1.3;margin-top:5px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px}.triple{display:grid;grid-template-columns:repeat(3,1fr);gap:13px}.thumbs figure img{height:105px;object-fit:contain;object-position:left center}.posters figure img{height:390px}#page-03 .forecast img{height:260px}#page-03 .part{margin-bottom:6px}#page-03 .thumbs img{height:110px}#page-03 .soft{padding:11px 14px;margin-top:8px}#page-03 .metrics.line b{font-size:25px}#page-03 .metrics b{font-size:31px}#page-03 figure{margin-top:6px}.wide img{height:355px}.graph img{width:auto;height:470px;max-height:470px;margin:0 auto}.graph figcaption{text-align:center}.phones figure img{height:365px}.mini-pics figure img{height:180px}.casecol{padding:12px 0 0;border-top:1px solid var(--line)}.casecol .outcome .metric{font-size:26px}.casecol .part{margin-bottom:8px}.casecol .mini-pics{margin-top:0}.casecol .mini-pics figure{margin-top:0}
.steps{display:flex;gap:7px;margin:12px 0}.steps>div{flex:1;background:#f2f5fb;border-bottom:1px solid #b8c8ef;padding:8px;line-height:1.3;font-size:13px}.steps small{display:block;color:var(--blue);font-size:10px;font-weight:700;margin-bottom:2px}
table{border-collapse:collapse;width:100%;font-size:14px;margin:7px 0 10px;line-height:1.38}td,th{padding:7px 5px;border-bottom:1px solid var(--line);text-align:right}td:first-child,th:first-child{text-align:left}th{color:var(--muted);font-weight:600}strong,b{font-weight:750}table strong{color:var(--blue)}.data-table{font-size:19px;margin:12px 0 14px}.data-table td,.data-table th{padding:12px 9px}.data-table.big{font-size:23px}.data-table.big td,.data-table.big th{padding:18px 12px}.profilecol>h2{color:var(--blue);border-bottom:1px solid var(--blue);padding-bottom:10px}.profilecol h3{font-size:20px;color:var(--ink);margin-top:27px}.profilecol p{font-size:16px}.profilecol p.fine{font-size:14px}#page-02 .profilecol h3{margin-top:15px}#page-02 .profilecol p{line-height:1.35}#page-02 .profilecol p.fine{margin:3px 0}.profile-evidence{margin-top:24px;border-top:1px solid var(--line);padding-top:11px}.profile-evidence>h2{font-size:18px;margin-bottom:11px}.pillars{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.pillars>div{border-top:2px solid var(--blue);padding-top:8px}.pillars h3{font-size:14px}.pillars p{font-size:14px;line-height:1.4;color:var(--text);margin:4px 0 7px}.pillars b{display:block;font-size:17px;color:var(--ink);line-height:1.3;letter-spacing:-.02em}.pillars small{font-size:12px;color:var(--muted);display:block;margin-top:4px}
footer{position:absolute;bottom:19px;left:54px;right:54px;display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:16px;color:var(--muted);font-size:11px;line-height:1.30}.refs{text-align:right}a{color:var(--blue);text-decoration:underline;text-decoration-thickness:.7px;text-underline-offset:2px}a:focus{outline:2px solid var(--blue)}.cover{background:#f5f7fb}.cover-inner{margin:100px 0 0 22px}.cover-inner h1{font-size:66px;line-height:1.02;margin-bottom:40px}.cover-inner h1 span{color:var(--blue)}.cover-inner h2{font-size:31px}.cover-inner p{font-size:18px;margin-bottom:18px}
@page{size:960pt 540pt;margin:0}@media print{html,body{background:white}main{padding:0}.sheet{margin:0;print-color-adjust:exact;-webkit-print-color-adjust:exact}}
@media screen and (max-width:1279px){main{width:100%;overflow-x:auto}.sheet{margin:0 0 20px}}
'''
doc='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>한연희 | PM 포트폴리오</title><style>'+css+'</style></head><body><main>'+''.join(P)+'</main></body></html>'
Path('portfolio.html').write_text(doc)
