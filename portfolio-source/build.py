from pathlib import Path
import json,html,re
m=json.loads(Path('assets/manifest.json').read_text())
P=[]
ORDER=[2, 3, 8, 4, 6, 5, 19, 20, 7, 9, 10, 11, 18, 17, 12, 13, 14, 15, 16]
NEW_NUM={k:i+1 for i,k in enumerate(ORDER)}
def src(old,num,alt): 
 a=m[str(old)]['images'][num-1]
 return f'<img src="assets/{a["file"]}" alt="{html.escape(alt)}">'
def fig(old,num,caption,cls=''):
 return f'<figure class="{cls}">{src(old,num,caption)}<figcaption>{caption}</figcaption></figure>'
def links(old,names):
 return '　'.join(f'<a href="{html.escape(url)}">{html.escape(label)}</a>' for url,label in zip(m[str(old)]['links'],names))
def link(page,label):return f'<a href="#page-{page:02}">{label}</a>'
def section(label,body):return '<div class="part'+(' execution' if label in ('핵심 실행','검증 설계') else '')+'"><h3>'+label+'</h3>'+body+'</div>'
def body(txt):return '<p>'+txt+'</p>'
def outcome(main,sub=''):return f'<div class="outcome"><div class="metric">{main}</div><p>{sub}</p></div>'
def small(s):return f'<p class="fine">{s}</p>'
def grid(left,right,typ='case'):return f'<div class="grid {typ}"><div>{left}</div><div>{right}</div></div>'
def ads_strip(items,kind=""):
 def details(caption):
  if kind == "gallery-four":
   return ''.join(f'<span class="ad-detail">{html.escape(x)}</span>' for x in caption.split(' · '))
  return '<br>'+html.escape(caption)
 return f'<div class="ads-row {kind}">'+''.join(f'<figure><img src="assets/{name}" alt="{html.escape(label)}"><figcaption><b>{html.escape(label)}</b>{details(caption)}</figcaption></figure>' for name,label,caption in items)+'</div>' 
def twocol(a,b):return f'<div class="two">{a}{b}</div>'
def table(rows,classes=''):
 return '<table class="'+classes+'"><thead><tr>'+''.join('<th>'+x+'</th>' for x in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in r)+'</tr>' for r in rows[1:])+'</tbody></table>'
def steps(arr):
 return '<div class="steps">'+''.join(f'<div><small>{i+1:02}</small>{t}</div>' for i,t in enumerate(arr))+'</div>'

# Project/Action index and customer journey (only applicable stages are highlighted).
journey_meta = {3: ('PROJECT 01', 'ACTION 1', '과정·지원 경로 설계', [0, 2], '상품 기획, 지원 경로와 학습 경험 설계'), 4: ('PROJECT 01', 'ACTION 2', '모집 흐름 대조', [0], 'GA4와 지원서 응답 일자 대조'), 5: ('PROJECT 01', 'ACTION 3', '광고 소재·비용 비교', [0], '광고 유입·지원서 클릭 비용 분석'), 6: ('PROJECT 01', 'ACTION 4', '유입별 지원 행동 분석', [0], '유입 경로별 지원 행동 비교'), 7: ('PROJECT 02', 'ACTION', '회고 반영·공동 기획', [2, 4], '구매·행사 운영 실적은 팀 성과'), 8: ('PROJECT 03', 'ACTION', '권한 설계·이관 검수', [1, 2], '역할별 이용 환경과 접근 권한'), 9: ('PROJECT 04', 'ACTION', '뉴스레터·세미나 운영', [2, 3], '학습 콘텐츠와 구독 유지 활동'), 10: ('PROJECT 05', 'ACTION', '커리큘럼 개선', [2], '학습 경험 개선과 과정 설계'), 11: ('PROJECT 06', 'ACTION', '심화 상품 제안·개설', [2], '수료생 의견을 반영한 상품 기획'), 12: ('PROJECT 07', 'ACTION', '문제 변환 도구 기획', [], '팀 프로토타입 기준 변환 시간 검증'), 13: ('PROJECT 08', 'ACTION', '제안서 작성 UX 설계', [], '팀 프로토타입 완성'), 14: ('PROJECT 09', 'ACTION', '행사·콘텐츠 기획', [0, 2, 4], '콘텐츠 유입 및 유료 행사 기획'), 15: ('PROJECT 10', 'ACTION', '핵심 이용 경험 설계', [1, 2], '프로토타입의 설계 대상'), 16: ('PROJECT 11·12', 'ACTION', '서비스 UX/UI 기획·디자인', [1, 2], '팀 프로젝트의 설계 대상'), 17: ('RESEARCH 01', 'ACTION', 'LLM 과업 수행 평가', [], '중간 결과 공개 · 사람 평가 진행 중'), 18: ('RESEARCH 02', 'ACTION', '결제 UX 사용성 검증', [], '검증 대상: 결제 UX · 실제 결제 없음')}
for _old,_code,_action in [(3,'PROJECT 01','ACTION 1'),(4,'PROJECT 01','ACTION 2'),(6,'PROJECT 01','ACTION 3'),(5,'PROJECT 01','ACTION 4'),(11,'PROJECT 02','ACTION'),(8,'PROJECT 03','ACTION'),(7,'PROJECT 04','ACTION'),(10,'PROJECT 05','ACTION'),(9,'PROJECT 06','ACTION'),(18,'RESEARCH 01','ACTION'),(17,'RESEARCH 02','ACTION')]:
 _j=journey_meta[_old]; journey_meta[_old]=(_code,_action,*_j[2:])
journey_meta[19]=('PROJECT 01','ACTION 5','카카오톡 채널 광고',[0,2], '광고 메시지와 지원·신청 경로')
journey_meta[20]=('PROJECT 01','ACTION 7','메시지 반응과 친구 유지',[2,3], '첫 카드 클릭 집중도')
for _k,_act in [(8,2),(4,3),(6,4),(5,5),(19,6)]:
 _j=journey_meta[_k]; journey_meta[_k]=('PROJECT 01',f'ACTION {_act}',*_j[2:])
for _k,_code,_act in [(7,'PROJECT 02','ACTION'),(9,'PROJECT 03','ACTION'),(10,'PROJECT 04','ACTION 1'),(11,'PROJECT 04','ACTION 2'),(12,'PROJECT 05','ACTION'),(13,'PROJECT 06','ACTION'),(14,'PROJECT 07','ACTION'),(15,'PROJECT 08','ACTION'),(16,'PROJECT 09·10','ACTION')]:
 _j=journey_meta[_k]; journey_meta[_k]=(_code,_act,*_j[2:])
journey_stages = [('고객 획득','Acquisition'),('첫 핵심 경험','Activation'),('이용·참여','Engagement'),('재이용·유지','Retention'),('수익화','Monetization')]
def rail(k):
 if k not in journey_meta: return ''
 project, action, label, active, note = journey_meta[k]
 nav = ''
 if k in (3,8,4,5,6,19,20):
  nav = '<div class="action-nav">'+''.join(f'<a class="{"sel" if j==k else ""}" href="#page-{j:02}" aria-label="Action {NEW_NUM[j]-1}">{NEW_NUM[j]-1}</a>' for j in ORDER[1:8])+'</div>'
 # Smooth quadratic silhouette, cut into five horizontal ribbons. Labels follow each curved edge.
 bands=[]
 active_tones=['#5b7cdd','#4568d5','#3459ca','#294bb6','#1e3b96']
 inactive_tones=['#e2e9f9','#dce5f7','#d5e0f4','#cfdbf1','#c9d6ee']
 H=231.0; cx=38.0
 def edge(y):
  t=y/H; half=37*(1-1.68*t+.68*t**2); slope=37*(-1.68+1.36*t)/H
  return cx+half,cx-half,slope
 for i,(ko,en) in enumerate(journey_stages):
  y=47*i; endy=min(y+43,H); tall=endy-y; right,left,slope0=edge(y); hi,lo,slope1=edge(endy)
  # Each band has true curved Bezier sides, all on the same continuous silhouette.
  curve=f'M {left:.2f} {y:.2f} H {right:.2f} C {right+slope0*tall/3:.2f} {y+tall/3:.2f} {hi-slope1*tall/3:.2f} {endy-tall/3:.2f} {hi:.2f} {endy:.2f} H {lo:.2f} C {lo+slope1*tall/3:.2f} {endy-tall/3:.2f} {left-slope0*tall/3:.2f} {y+tall/3:.2f} {left:.2f} {y:.2f} Z'
  bg=active_tones[i] if i in active else inactive_tones[i]; ink='#244bc1' if i in active else '#68788e'; labelx=edge(y+tall/2)[0]+8
  bands.append(f'<g><path d="{curve}" fill="{bg}"/><text x="{labelx:.2f}" y="{y+17}" font-size="11.7" font-weight="{750 if i in active else 500}" fill="{ink}">{html.escape(en)}</text><text x="{labelx:.2f}" y="{y+32}" font-size="11.5" fill="{ink}">{ko}</text><path d="M {labelx:.2f} {y+43} H 146" stroke="#dfe5ef" stroke-width=".65" fill="none"/></g>')
 rows='<svg class="funnel-graphic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 235" role="img" aria-label="고객 획득, 첫 핵심 경험, 이용·참여, 재이용·유지, 수익화"><title>Product lifecycle metrics</title>'+''.join(bands)+'</svg>'

 # Frameworks are selected by the nature of the work, not imposed on unrelated projects.
 title='PRODUCT FUNNEL'; caption='상품 성장 단계'; outside=''
 if k in (12,13):
  title='LEAN UX'; caption='문제 탐색 · 빠른 실험'
  labels=[('Think','문제 정의'),('Make','프로토타입 제작'),('Check','변환 시간 확인' if k==12 else '후속 검증')]
  parts=['<svg class="process-graphic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 232" role="img" aria-label="Lean UX: Think, Make, Check"><title>Lean UX: Think, Make, Check</title><path d="M 22 31 V 194 Q 22 210 10 210 Q 2 210 2 195 V 30 Q 2 14 16 14" fill="none" stroke="#d2dcef" stroke-width="1.6" stroke-linecap="round"/><path d="M 12 10 L 17 14 L 12 18" fill="none" stroke="#a2b3da" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>']
  for i,(en,ko) in enumerate(labels):
   y=35+75*i; done=i<2; fill='#3459ca' if done else ('#fff' if k==12 else '#e4eaf6'); stroke='#3459ca' if done or k==12 else '#c5d3ec'; ink='#294bb6' if done or k==12 else '#79879a'
   parts.append(f'<circle cx="22" cy="{y}" r="9" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/><text x="42" y="{y-2}" font-size="14" font-weight="700" fill="{ink}">{en}</text><text x="42" y="{y+14}" font-size="11.5" fill="{ink}">{ko}</text><path d="M 42 {y+26} H 146" stroke="#dfe5ef" stroke-width=".65"/>')
  parts.append('</svg>');rows=''.join(parts)
 elif k in (17,18):
  title='RESEARCH LIFECYCLE'; caption='연구 질문부터 결과 공개'; labels=[('Concept','연구 질문',1),('Planning','실험 설계',1),('Data collection','자료 수집',2 if k==17 else 1),('Analysis','결과 분석',2 if k==17 else 1),('Dissemination','결과 공개',1)]
  parts=['<svg class="process-graphic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 232" role="img" aria-label="Research Lifecycle"><title>Research Lifecycle</title><path d="M 10 14 V 202" stroke="#d6dfef" stroke-width="1.2" fill="none"/>']
  for i,(en,ko,status) in enumerate(labels):
   y=14+47*i; fill='#3459ca' if status==1 else 'white'; stroke='#3459ca'; ink='#294bb6'
   parts.append(f'<circle cx="10" cy="{y}" r="4.8" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/><text x="25" y="{y}" font-size="11.6" font-weight="650" fill="{ink}">{html.escape(en)}</text><text x="25" y="{y+15}" font-size="11.5" fill="{ink}">{html.escape(ko)}</text>')
  parts.append('</svg>');rows=''.join(parts)
 legend_html='<span class="legend-dot"></span>관여 단계' if k not in (12,13,17,18) else '<span class="legend-dot"></span>참여 단계'
 return f'<aside class="journey-rail" aria-label="프로젝트 번호와 수행 영역"><div class="rail-code">{project}</div><div class="rail-action">{action.title() if action.startswith("ACTION") else action}</div><p class="rail-label">{label}</p>{nav}<div class="rail-divider"></div><div class="journey-title">{title}</div><p class="journey-caption">{caption}</p><div class="journey-list">{rows}</div>{outside}<p class="journey-note">{note}</p><p class="journey-legend">{legend_html}</p></aside>'

# Evidence graphics: native SVG generated from the supplied, verified aggregate values.
COBALT='#3159d4'; SECONDARY='#a7b9e9'; THIRD='#6e83ad'; INK='#192a44'
def bars_panel(title,rows,maxv,range_label,compact=False):
 # Name, numeric value, display value, fill
 w=326; top=34 if compact else 42; rowh=36 if compact else 51; H=top+rowh*(max(3,len(rows)) if compact else len(rows))+(7 if compact else 23)
 a=[f'<svg class="evidence-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" role="img" aria-label="{html.escape(title)}"><title>{html.escape(title)}</title><text x="0" y="15" font-size="15" font-weight="700" fill="{INK}">{html.escape(title)}</text><text x="0" y="31" font-size="10.5" fill="#69778a">{html.escape(range_label)}</text>']
 for i,(name,value,display,color) in enumerate(rows):
  y=top+i*rowh; bw=max(0,(w-1)*value/maxv)
  a.append(f'<text x="0" y="{y+11}" font-size="13" fill="#435067">{html.escape(name)}</text><text x="{w-1}" y="{y+11}" text-anchor="end" font-size="14" font-weight="700" fill="{INK}">{html.escape(display)}</text><rect x="0" y="{y+20}" width="{w-1}" height="10" rx="2" fill="#f0f3f8"/><rect x="0" y="{y+20}" width="{bw:.2f}" height="10" rx="2" fill="{color}"/>')
 a.append('</svg>');return '<div class="chart-panel">'+''.join(a)+'</div>'
def chart_pair(a,b,caption=''):
 return '<div class="chart-pair">'+a+b+'</div>'+('<p class="chart-caption">'+caption+'</p>' if caption else '')
def newsletter_chart():
 vals=[23.1,24.2,25.0,27.3,32.3,36.0,21.4,32.1,28.0]; w=680;h=330;left=42;right=9;top=52;bottom=280;plotw=w-left-right;step=plotw/len(vals)
 a=[f'<svg class="evidence-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="3월부터 11월 뉴스레터 이메일 오픈율"><text x="0" y="18" font-size="20" font-weight="700" fill="{INK}">뉴스레터 이메일 오픈율</text><text x="0" y="36" font-size="12.5" fill="#69778a">발송 성공 대비 · 스티비 오픈 집계</text>']
 for v in [0,10,20,30,40]:
  y=bottom-(bottom-top)*v/40;a.append(f'<line x1="{left}" x2="{w-right}" y1="{y}" y2="{y}" stroke="#e2e7ef" stroke-width="1"/><text x="{left-7}" y="{y+4}" font-size="11" text-anchor="end" fill="#738092">{v}%</text>')
 for i,v in enumerate(vals):
  x=left+(i+.5)*step;y=bottom-(bottom-top)*v/40;fill=SECONDARY if i<3 else COBALT
  a.append(f'<rect x="{x-19}" y="{y}" width="38" height="{bottom-y}" rx="2" fill="{fill}"/><text x="{x}" y="{y-8}" font-size="13" text-anchor="middle" font-weight="650" fill="{INK}">{v:.1f}%</text><text x="{x}" y="{bottom+21}" font-size="12" text-anchor="middle" fill="#526175">{i+3}월</text>')
 # 9월 주석: 사용자 설명에 따른 연휴 영향
 x=left+(6+.5)*step
 a.append(f'<g><path d="M {x-39:.1f} 104 H {x+39:.1f} Q {x+45:.1f} 104 {x+45:.1f} 110 V 128 Q {x+45:.1f} 134 {x+39:.1f} 134 H {x+6:.1f} L {x:.1f} 143 L {x-6:.1f} 134 H {x-39:.1f} Q {x-45:.1f} 134 {x-45:.1f} 128 V 110 Q {x-45:.1f} 104 {x-39:.1f} 104 Z" fill="#eef3ff" stroke="#3159d4" stroke-width="1"/><text x="{x:.1f}" y="123" font-size="11.5" font-weight="700" text-anchor="middle" fill="#3159d4">추석 연휴 영향</text></g>')
 a.append('<rect x="43" y="314" width="11" height="11" rx="1" fill="'+SECONDARY+'"/><text x="60" y="324" font-size="11" fill="#526175">3~5월</text><rect x="130" y="314" width="11" height="11" rx="1" fill="'+COBALT+'"/><text x="147" y="324" font-size="11" fill="#526175">6~11월</text></svg>');return '<figure class="vector-figure">'+''.join(a)+'<figcaption>스티비 발송 통계</figcaption></figure>'
def human_detection_chart():
 rows=[('원문과 바로 비교되는 수치',22,25),('근거 없는 추정',7,12),('맥락 오독',2,12),('세고 따져야 하는 집계',5,16)]
 a=['<svg class="evidence-svg" viewBox="0 0 680 156" role="img" aria-label="오류 종류별로 사람이 찾아낸 판정 비율">']
 for i,(label,k,n) in enumerate(rows):
  y=11+37*i; a.append(f'<text x="0" y="{y+11}" font-size="13.5" fill="#435067">{label}</text><rect x="265" y="{y}" width="320" height="13" rx="2" fill="#e4ebf9"/><rect x="265" y="{y}" width="{320*k/n:.1f}" height="13" rx="2" fill="#3459ca"/><text x="675" y="{y+11}" text-anchor="end" font-size="15" font-weight="700" fill="#294bb6">{k}/{n}</text>')
 a.append('</svg>');return ''.join(a)

def count_diagram():
 rows=[('정확한 금액','쿠폰 직접 적용',1,7),('정확한 금액','가격 인하 자동 반영',4,6),('최저가 모르겠다','쿠폰 직접 적용',4,7),('최저가 모르겠다','가격 인하 자동 반영',5,6)];w=430;H=145
 a=[f'<svg class="evidence-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" role="img" aria-label="금액 및 최저가 응답 분포">']
 for i,(q,label,k,n) in enumerate(rows):
  y=19+i*31; a.append(f'<text x="0" y="{y+4}" font-size="12.5" fill="#435067">{q if i%2==0 else ""}</text><text x="126" y="{y+4}" font-size="11.5" fill="#526175">{label}</text>')
  for j in range(n):a.append(f'<circle cx="{264+j*15}" cy="{y}" r="5" fill="{COBALT if j<k else "#dbe4f4"}"/>')
  a.append(f'<text x="425" y="{y+4}" text-anchor="end" font-size="12.5" font-weight="650" fill="{INK}">{n}건 중 {k}건</text>')
  if i==1:a.append(f'<line x1="0" x2="430" y1="{y+15}" y2="{y+15}" stroke="#dfe5ef" stroke-width="1"/>')
 a.append('</svg>');return '<div class="count-diagram">'+''.join(a)+'</div>'

def page(k,employer,period,title,sub,content,source='',urls='',typ='case'):
 P.append(f'<section class="sheet {typ}{" has-rail" if k in journey_meta else ""}" id="page-{k:02}">{rail(k)}<header><span>{employer}</span><span>{period}</span></header><h1>{title}</h1><p class="sub">{sub}</p><div class="content">{content}</div><footer><span>{source}</span><span class="refs"></span><span>{NEW_NUM[k]:02} / {len(ORDER)}</span></footer></section>')
def case_parts(context,task,action,result):return section('문제 정의',body(context))+section('목표',body(task))+section('핵심 실행',body(action))+section('성과',result)
op='2025.07~현재 | PM · Senior PM (2026.07 진급)'
go='2022.12~2025.06 | 콘텐츠 개발 매니저'
pd='2026.12.16~2027.01.01 16:00 중간집계 · 진행 중'
# Cover and career overview
P.append('<section class="sheet cover" id="page-01"><header><span>PORTFOLIO / 2027</span></header><div class="cover-inner"><h1><span>Product Manager</span><br>Portfolio</h1><h2>한연희</h2><p>교육 상품 · 학습 플랫폼</p><p><a href="mailto:jess0884@gmail.com">jess0884@gmail.com</a><br><a href="https://hanyeonhee.github.io/">hanyeonhee.github.io</a></p></div><footer><span>2027.01</span><span></span><span>01 / 18</span></footer></section>')
page(2,'PROFILE · PORTFOLIO 2027','경력 5년 7개월','한연희 | 상품·플랫폼 기획 PM','상품과 사업을 기획하고, 광고·고객 행동 데이터로 개선 방향을 정합니다.',twocol(
'<div class="profilecol"><h2>Experience</h2><h3>DUOTONE · OPENPATH</h3><p class="fine">2025.07~현재 | PM (2026.07 Senior PM 진급)</p><p>상품 기획·광고 분석, 컨퍼런스 상품화, LMS 기능·권한 설계, 구독 상품 운영</p><h3>goorm · EDU BIZ</h3><p class="fine">2022.12~2025.06 | 콘텐츠 개발 매니저</p><p>신규 상품 기획·운영, 고객 의견 기반 상품 개선, 사내 해커톤 1위·3위</p><h3>eBrain · OKKY</h3><p class="fine">2020.10~2022.04 | 콘텐츠 에디터</p><p>개발자 커뮤니티 콘텐츠·행사 기획 및 운영</p></div>',
'<div class="profilecol"><h2>Education</h2><h3>Apple Developer Academy</h3><p>@POSTECH · 1기 수료</p><p class="fine">2022.03~2022.11</p><h3>멋쟁이사자처럼</h3><p>명지대학교 서울 · 7기 수료</p><p class="fine">2019.03~2020.02</p><h3>명지대학교</h3><p>디지털콘텐츠디자인학과 졸업</p><p class="fine">2018~2026</p></div>')+'<div class="profile-evidence"><h2>주요 경험과 성과</h2><div class="pillars"><div><h3>광고 운영·고객 행동 분석</h3><p>Meta 광고 집행, GA4 지원 행동 분석, 카카오톡 채널 메시지 성과 비교.</p><b>12월 메시지 열람 2,094회</b><small>전월 대비 +241% · '+link(20,'Project 01')+'</small></div><div><h3>상품 기획·사업개발</h3><p>신규 상품 기획, 컨퍼런스 판매 방식과 구독 상품 운영.</p><b>구매자 123명 · 판매액 약 986만 원</b><small>OPEN SQUARE 2026 · '+link(7,'Project 02')+'</small></div><div><h3>플랫폼 기획·운영 개선</h3><p>역할별 기능·권한 설계, 이관 일정 조율과 검수.</p><b>LMS 3개 모듈 오픈</b><small>팀 실적 · '+link(8,'Project 01')+'</small></div></div></div>','<a href="mailto:jess0884@gmail.com">jess0884@gmail.com</a> · <a href="https://hanyeonhee.github.io/">hanyeonhee.github.io</a>','2027.01',typ='summary')
# 03 recruitment
left=case_parts('주니어 UX/UI 디자이너는 실무 프로젝트 경험이 부족했습니다. 팝업에 없는 과정은 이벤트 메뉴에서만 찾을 수 있었습니다.','실무형 국비 훈련 기획과 과정 지원 경로 개선.','24일·192시간 오프라인 과정을 기획·운영했습니다. 플랫폼 이관 후 확보한 유연한 상품 배치를 활용해 홈에서 두 과정을 비교할 수 있게 개선했습니다.',
'<div class="metrics"><div><b>23명</b><span>과정 수료</span></div><div><b>4.6 / 5</b><span>수강 만족도</span></div><div><b>2개</b><span>후속 과정 심사 합격</span></div></div>')+'<div class="pair thumbs">'+fig(3,1,'개선 전 · 팝업 한 과정')+fig(3,2,'개선 후 · 홈에서 두 과정 비교')+'</div>'
right='<h2>2027 포트폴리오 과정 모집 전망 및 대응안</h2>'+fig(3,3,'실선: 집계값 · 점선: 모집 전망','wide forecast')+'<div class="soft"><h3>전년도 모집 결과</h3><div class="metrics line"><div><b>33명</b><span>지원</span></div><div class="arrow">→</div><div><b>24명 (약 73%)</b><span>실제 참여</span></div></div><p>전년도 참여율을 바탕으로 마감 전 광고·문자 발송 집중을 제안했습니다.</p></div>'
page(3,'DUOTONE / OPENPATH · UX/UI 국비 과정',op,'실무형 UX/UI 국비 과정 설계, 수료 23명·만족도 4.6/5','포트폴리오·디자인시스템 국비 훈련',grid(left,right),'출처: 기수별 지원 추이 및 모집 운영 자료',links(3,['국비 과정 안내','릴스 영상'])+'　'+link(4,'2 · 모집 흐름')+'　'+link(5,'4 · 광고 분석')+'　<a href="https://www.amplitude.com/blog/product-metrics-guide">Amplitude</a>')
# 04 graph
left=section('핵심 실행',body('Google Analytics 4(GA4) 방문·클릭과 지원서 제출 일자를 대조했습니다.'))+section('분석 결과',outcome('3,346명 · 17회','12/30~31 방문자 · 지원서 클릭 / 전체 경로 지원 7건')+body('12/16~17 방문자 823명, 지원서 클릭 25회. 마감 직전 방문자는 4배로 늘었지만 지원서 클릭은 오히려 줄었습니다.'))+section('인사이트',body('유입량만 보지 않고 상세페이지에서 지원으로 이어지는 행동을 함께 살펴봤습니다.'))+small('12/11~1/1(16시) 집계 · 실제 지원은 12/31까지 · 12/4~10 지원 2건 제외')
page(4,'DUOTONE / OPENPATH · UX/UI 국비 과정','2026.12.11~2027.01.01 · 1/1 16:00 중간집계','방문자 증가만큼 지원서 클릭이 늘지는 않았습니다','8주 완성 실무형 UX/UI 포트폴리오 과정 모집',grid(left,fig(4,1,'일별 상세페이지 방문자 · 지원서 클릭 · 실제 지원','tall graph'),'data'),'출처: GA4, 지원서 응답 일시 기준 모집 집계',link(5,'4 · 광고 분석'),typ='data')
# 05 creative
left=section('핵심 실행',body('Meta 광고를 집행하고 GA4 데이터를 비교했습니다. 지면·연령대 조정과 예산 개선안을 제안했습니다.'))+section('분석 결과',body('<b>싸게 방문자를 모으는 것과 지원서를 클릭하게 하는 것은 달랐습니다.</b>'))+section('집행 개선',body('오픈→마감 광고 조회당 256→145원(-43%), 광고 클릭률 2.38→3.38%(+1%p).'))+section('영상별 반응',body('채용 시즌 영상은 3초 이상 재생률 40.9%, 조회당 76원을 기록했습니다.'))+small('광고비 1만 원 이상 소재 기준.')
right='<h2>소재별 유입·지원서 클릭 비용</h2>'+chart_pair(bars_panel('상세페이지 조회당 비용',[('릴스',111,'111원',COBALT),('이미지',333,'333원',SECONDARY)],350,'0~350원',True),bars_panel('지원서 클릭당 비용',[('릴스',61423,'61,423원',COBALT),('이미지',60190,'60,190원',SECONDARY),('리타겟',18125,'18,125원',THIRD)],70000,'0~70,000원',True),'')+'<h2 class="evidence-detail">상세 집계</h2>'+table([['소재','광고비','상세페이지 조회당 비용','지원서 클릭','클릭당 비용'],['릴스 4종','675,655원','<strong>111원</strong>','11회','61,423원'],['이미지 7종','361,142원','333원','6회','60,190원'],['다시 보여주기(리타겟)','217,504원','–','12회','<strong>18,125원</strong>']],'data-table compact')
gallery='<div class="creative-gallery"><h2 class="evidence-detail">영상 광고 소재와 성과</h2>'+ads_strip([('report-reel-30.jpg','포트폴리오 화면 (30)','12/25~30 · 조회당 135원 · 지원서 클릭 6회 · 3초 이상 재생 25.0%'),('report-reel-33.jpg','채용 시즌 (33)','12/30~1/1 · 조회당 76원 · 지원서 클릭 4회 · 3초 이상 재생 40.9%'),('report-reel-11.jpg','디자인시스템 · 한연희 (11)','12/23~31 · 조회당 195원 · 지원서 클릭 2회 · 3초 이상 재생 17.7%')],'gallery-four')+small('소재별 집행 기간 기준 · 11번은 디자인시스템 과정')+'</div>'
page(5,'DUOTONE / OPENPATH · UX/UI 국비 과정',pd,'릴스의 조회당 비용은 67% 낮고 지원서 클릭 비용은 비슷했습니다','8주 완성 실무형 UX/UI 포트폴리오 과정 모집',grid(left,right,'compact-creative')+gallery,'출처: Meta Ads·GA4 중간집계, 광고 소재 성과 리포트·인스타그램',links(5,['릴스 소재 보기'])+'　'+link(4,'2 · 모집 흐름')+'　'+link(6,'3 · 경로 비교')+'　<a href="https://www.instagram.com/openpath.kr/reels/">공식 릴스</a>',typ='data')
# 06 GA source
left=section('핵심 실행',body('GA4에서 Paid Traffic(광고 유입)과 Organic Traffic(자연 유입)의 지원서 클릭을 비교했습니다.'))+section('분석 결과',outcome('0.4% vs 11.2%','Paid · Organic 방문 대비 지원서 클릭 비율'))+section('다음 의사결정',body('상세페이지 조회 비용과 지원서 클릭 비용 비교, 지원 경로 개선 및 실제 지원 검증.'))+'<h2 class="evidence-detail">12/16 세미나 광고 소재</h2>'+ads_strip([('report-seminar-pf5.jpg','5장 캐러셀','광고 클릭률 2.76% · 조회당 293원'),('report-seminar-pf1.jpg','1장 이미지','광고 클릭률 1.59% · 조회당 238원')])+small('Organic: 검색·직접 방문 등 광고 외 유입. 선행 방문 30회 제외.')
right='<h2>유입 규모와 지원서 클릭 비율 비교</h2>'+chart_pair(bars_panel('상세페이지 최초 진입',[('Paid Traffic',8378,'8,378회',COBALT),('Organic Traffic',250,'250회',SECONDARY)],9000,'0~9,000회'),bars_panel('방문 대비 지원서 클릭',[('Paid Traffic',0.4,'0.4%',COBALT),('Organic Traffic',11.2,'11.2%',SECONDARY)],12,'0~12%'),'지원서 클릭 ÷ 최초 상세페이지 진입')+table([['유입 경로','최초 진입','지원서 클릭','방문 대비'],['Paid Traffic','8,378회','35회','0.4%'],['Organic Traffic','250회','28회','<strong>11.2%</strong>']],'data-table compact')+'<h2 class="evidence-detail">초기 이미지 소재별 성과</h2>'+ads_strip([('report-pf-04.jpg','30명 (04)','클릭률 3.68% · 조회당 255원'),('report-pf-02.jpg','키비주얼 (02)','클릭률 3.39% · 조회당 225원'),('report-pf-03.jpg','인턴십 (03)','클릭률 3.06% · 조회당 265원'),('report-pf-05.jpg','강사 (05)','클릭률 2.17% · 조회당 256원')],'ads-four')+small('<b>클릭률 1위와 지원 행동 1위는 달랐습니다.</b> 30명 소재 0.5% · 강사 소재 1.9% (GA4 방문 대비 지원서 클릭).<br>12/3~15 · 광고 클릭률은 Meta 기준')
page(6,'DUOTONE / OPENPATH · UX/UI 국비 과정','2026.12.16~31 GA4 · 1/1 중간집계','Paid 유입 97%, Organic의 지원서 클릭 비율은 11.2%','8주 완성 실무형 UX/UI 포트폴리오 과정 모집',grid(left,right),'출처: GA4·Meta Ads 중간집계, 광고 소재 성과 리포트',link(4,'2 · 모집 흐름')+'　'+link(5,'4 · 광고 분석')+'　<a href="https://www.instagram.com/openpath.kr/">실제 홍보 소재</a>',typ='data')
# 07 conference 
left=section('문제 정의',body('2025년 설문과 운영 회고에서 실무 사례와 도구 시연을 선호한다는 점을 확인.'))+section('목표',body('지난 회차에서 배운 점을 다음 프로그램과 판매 방식에 반영.'))+section('핵심 실행',body('동료와 기획·운영. 연사 7명, 패널토크 2회 구성. 단계별 얼리버드와 다시보기 단독 상품 출시. 현장 부담을 줄이기 위해 라이브 송출과 부스 운영 제외.'))+'<div class="pair thumbs">'+fig(6,1,'2025 행사 현장')+fig(6,2,'2026 현장 세션')+'</div>'
right='<h2>팀 성과 · 연도별 집계</h2>'+twocol('<div class="soft"><h3>2025</h3><p>디자이너와 AI, 함께하는 변화</p>'+outcome('144명','오프라인 결제자')+outcome('122명','온라인 결제자')+small('9/17 기준 누적 집계')+'</div>','<div class="soft"><h3>2026</h3><p>AI 시대, 디자이너의 관점</p>'+outcome('123명','구매자')+outcome('약 986만 원','판매액')+small('25일간 팀 판매 집계')+'</div>')+'<div class="soft">'+section('2025 회고 → 2026 적용',body('설문 46명, 만족도 3.52/5. 실무 사례·도구 시연 선호를 2026년 프로그램과 판매 방식에 반영.'))+'</div>'
page(7,'DUOTONE / OPENPATH · OPEN SQUARE',op,'OPEN SQUARE 회고를 바탕으로 다음 행사를 기획했습니다','OPEN SQUARE 2025·2026 · 연간 디자이너 컨퍼런스 · 팀 공동 기획',grid(left,right),'출처: 2025년 결제 추세·만족도 조사 및 회고, 2026년 팀 집계')
# 08 LMS
left=case_parts('학습자, 강사, 운영팀마다 필요한 기능과 권한이 달랐고 VOD 무단 공유 위험도 있었습니다.','역할에 맞는 이용 환경과 콘텐츠 접근 권한 설계.','학습자·강사·관리자별 기능과 권한을 설계하고, 이관 일정 조율과 두 차례 검수를 담당했습니다.',outcome('LMS 3개 모듈','팀에서 VOD 재생 권한 보호, 운영 현황, 강의 탐색 기능을 오픈했습니다. 유료 VOD에는 콘텐츠 보호 기술(DRM)을 적용했습니다.'))
right=fig(7,1,'검수 진행 현황 대시보드','wide')+section('상품 배치 개선',body('이관 후 상품 배치의 자유도가 높아져 홈에서 여러 과정을 유연하게 노출할 수 있게 되었습니다.'))
page(8,'DUOTONE / OPENPATH · 원격훈련 LMS',op,'LMS 역할별 기능과 권한을 설계하고 정상 동작을 검수했습니다','2026 · 학습자의 이용 경험과 운영 효율 개선',grid(left,right),'출처: LMS 이관 검수 현황')
#09 membership
left=case_parts('VOD 개별 구매 부담을 낮추고 구독자가 꾸준히 방문할 수 있도록 운영했습니다.','구독자가 계속 이용할 수 있는 실무 콘텐츠 제공.','뉴스레터 9회 발송, 제목·시점·수신 대상을 조정했습니다. AI 세미나 4회와 디자인시스템 VOD를 기획했습니다.',outcome('+5.4%p','뉴스레터 평균 오픈율 24.1%→29.5%(3~5월 대비 6~11월 발송별 평균).'))
right=newsletter_chart()+section('후속 검증',body('VOD 재방문율·구독 갱신율 검증'))
page(9,'DUOTONE / OPENPATH · VOD 멤버십',op,'뉴스레터 평균 오픈율 24.1% → 29.5%','2025~2026 · 연간 VOD 구독 혜택과 학습 경험',grid(left,right),'출처: 스티비 2026년 3~11월 발송 통계','<a href="https://hanyeonhee.github.io/portfolio-source/assets/p07-2.png">원본 집계 그래프</a>')
#10 goorm product evolution
left=section('문제 발견',body('구름톤 트레이닝 운영 경험과 수강생·강사 의견을 살펴보며 기존 커리큘럼과 실무 프로젝트 경험을 보완할 필요가 있다고 판단했습니다.'))+section('핵심 실행',body('딥다이브는 문제 정의, UX 설계, 디자인 QA·시스템, 디자이너 코딩의 4단계로 설계했습니다. 이후 팀 프로젝트 경험을 보완한 PROFECT와 kt cloud TECH UP 과정 기획에 참여했습니다.'))+section('상품 개선의 흐름',steps(['구름톤 트레이닝<br>기존 상품 진단','딥다이브<br>커리큘럼 설계','PROFECT<br>팀 프로젝트 강화','TECH UP<br>후속 상품 기획']))
right='<h2>상품별 개선 방향</h2><div class="product-evolution"><figure><img src="assets/goorm-training-2024.png"><figcaption>구름톤 트레이닝 · 운영 피드백에서 개선 과제 발굴</figcaption></figure><figure><div class="curriculum-visual"><b>DEEP DIVE</b><div>01 문제 정의</div><div>02 UX 설계 · 프로토타입</div><div>03 디자인 QA · 시스템</div><div>04 디자이너 코딩</div></div><figcaption>딥다이브 · 직무 흐름에 맞춰 4단계 설계</figcaption></figure><figure>'+src(9,1,'PROFECT 모집 포스터')+'<figcaption>PROFECT · 실무 경험 보완, 44일 팀 프로젝트</figcaption></figure><figure><img src="assets/techup-official.png"><figcaption>kt cloud TECH UP · 후속 과정 기획</figcaption></figure></div>'
page(10,'goorm · 교육 상품 기획',go,'기존 상품에서 발견한 문제를 다음 상품 기획에 반영했습니다','구름톤 트레이닝 → 딥다이브 → PROFECT → kt cloud TECH UP',grid(left,right),'출처: 구름 공식 블로그 · PROFECT 모집 자료 · kt cloud TECH UP 공식 사이트')
#11 profect
left=case_parts('수료생 의견을 살펴보고 실무 팀 프로젝트 경험이 더 필요하다고 판단했습니다.','수료생이 실무 프로젝트를 경험할 수 있는 심화 과정 설계.','강의 대신 100% 팀 프로젝트로 진행하는 풀스택·클라우드 과정을 제안하고 커리큘럼과 운영을 전담했습니다.',body('두 달간 팀 프로젝트 중심의 심화 과정을 개설했습니다.'))+steps(['수료생 의견','실무형 과정 설계','개설·운영'])
right='<div class="pair posters">'+fig(9,1,'PROFECT 커리큘럼 소개')+fig(9,2,'PROFECT 공식 모집 자료')+'</div>'
page(11,'goorm · PROFECT',go,'수료생의 의견에서 출발한 100% 팀 프로젝트 과정','2024~2025 · 풀스택·클라우드 엔지니어링 · 약 2개월 오프라인',grid(left,right),'출처: PROFECT 공식 모집 자료',links(9,['과정 안내']))
#12 hackathon
left=case_parts('일반형 문제를 함수형으로 바꾸는 데 건당 약 20분이 걸렸습니다.','함수형 문제 수요를 파악하고 변환 작업을 자동화.','설문을 제안하고 자동 변환 도구 기획·UI 디자인을 담당했습니다. 조작 흐름을 개선했습니다.',outcome('약 20분 → 1분 내외','프로토타입 기준 건당 변환 시간. 팀 5개 중 1위.')+'<svg class="evidence-svg" viewBox="0 0 440 76" role="img" aria-label="프로토타입 기준 코딩 문제 변환 시간 비교"><text x="0" y="12" fill="#526175" font-size="13">기존 수작업</text><rect x="110" y="2" width="272" height="12" rx="2" fill="#a7b9e9"/><text x="429" y="12" text-anchor="end" font-size="13" fill="#192a44">약 20분</text><text x="0" y="42" fill="#526175" font-size="13">자동 변환</text><rect x="110" y="32" width="13.6" height="12" rx="2" fill="#3459ca"/><text x="429" y="42" text-anchor="end" font-size="13" fill="#192a44">1분 내외</text><text x="110" y="65" font-size="11" fill="#68788e">건당 분 단위 · 프로토타입 비교</text></svg>')+steps(['50여 명 중<br>81% 함수형 선호','변환 도구<br>기획·UI 설계','체크박스·버튼<br>진행률 표시'])
right=fig(10,1,'푸르미 시연 영상 · 구름 기술 블로그','wide')+small('함수형 코딩 문제: 입출력 처리 없이 주어진 함수에 풀이 로직을 작성하는 유형.')+'<div class="research-callout"><b>프로젝트 경험을 다시 교육으로</b><p>2024 구름톤 유니브 온보딩 〈해커톤 기획 마스터하기〉에서 실패 복기와 문제 정의, 협업, 가설 검증 경험을 공유했습니다.</p></div>'
page(12,'goorm · 푸르미',go,'코딩 문제 변환 시간: 약 20분에서 1분 내외로','2023 · 기획·UI 디자인 · 4인 팀 · 5개 팀 중 1위',grid(left,right),'출처: 구름 기술 블로그, 구름톤 유니브 온보딩 발표 자료(2024) / 팀 수상',links(10,['시연 및 기술 블로그'])+'　<a href="https://www.oreilly.com/radar/what-is-lean-ux/">Lean UX</a>')
#13 gps
left=case_parts('사업제안서 작성이 특정 시기에 몰리고 비슷한 내용을 반복해서 작성했습니다.','제안요청서부터 발표자료까지 작성 과정을 간소화.','개발자 1명의 구현 부담을 줄이기 위해 기존 Vapor 디자인 시스템을 활용해 UX·UI를 설계했습니다.',outcome('약 20시간','팀 프로토타입 개발 소요 시간 · 해커톤 3위'))+steps(['제안요청서<br>업로드','목차 생성','항목별 초안','발표자료'])
right=fig(11,1,'GPS 프로토타입 · 구름 기술 블로그','wide')
page(13,'goorm · GPS',go,'20시간 만에 사업제안서 작성 프로토타입을 완성했습니다','2024 · UX·UI 디자인 · 3인 팀 · 사내 해커톤 3위',grid(left,right),'개인: UX·UI 디자인 / 팀: 수상·프로토타입',links(11,['프로토타입','Vapor GDS']))
#14 okky
left=case_parts('개발자 커뮤니티에서 관심이 높은 주제를 발굴했습니다.','회원 관심사에 맞는 행사와 콘텐츠 기획.','월간 세미나와 유료 OKKYCON을 기획하고 뉴스레터·인터뷰·홍보물과 세션 영상을 제작했습니다.',outcome('약 4.8만 회','세션 영상 14편 누적 조회수'))
right=fig(12,1,'OKKYCON 2021 및 OKKY 뉴스레터 · 공식 자료','wide')
page(14,'eBrain / OKKY · 개발자 커뮤니티','2020.10~2022.04 | 콘텐츠 에디터 (프리랜서)','OKKY 세션 영상 14편, 누적 조회수 약 4.8만 회','OKKY(회원 13만 명) · 월간 세미나 및 OKKYCON 2021 「협업의 기술」',grid(left,right),'2021~2022 · 개발자 커뮤니티 콘텐츠 기획·운영',links(12,['OKKYCON 2021','OKKY']))
#15 Muse
left=case_parts('공개 정보를 요약하는 데 그치지 않고 사용자가 하루를 기록하고 돌아보는 경험을 탐색.','Gemini API로 일기를 쓰고 감정에 맞는 음악을 추천하는 서비스 기획.','PM으로 아이디어를 정리하고 팀 회의 진행. 초기 시안에서 하단 메뉴를 빼고 핵심 기능에 집중.',body('Google Gemini API Developer Competition 출품. 클라이언트 및 서버 소스코드 공개.'))+steps(['대화·글로<br>일기 작성','감정에 맞는<br>음악 추천','기록과 음악으로<br>하루 돌아보기'])
right=fig(13,1,'Muse Diary 디자인 시안 · 팀원 프로젝트 회고','wide')
page(15,'SIDE PROJECT · MUSE DIARY','PM · 팀 프로젝트','일기와 음악으로 하루를 돌아보는 경험을 설계했습니다','2024 · AI 일기 및 감정 기반 음악 추천 앱 · Google Gemini API Developer Competition',grid(left,right),'PM · 아이디어 및 서비스 흐름 기획',links(13,['프로젝트 회고','GitHub 소스코드']))
#16 two project summary
a='<div class="casecol"><h2>PROJECT 09 · 당근채찍</h2>'+section('서비스 개요',body('청년의 소비 습관을 개선하는 챌린지·가계부 앱'))+section('핵심 실행',body('서비스 UI·UX 디자인 · 팀 프로젝트'))+section('팀 성과',outcome('과학기술정보통신부 장관상','마이 핀테크 서비스 해커톤 대상 · 학생 부문 1위(2022).'))+'<div class="pair mini-pics">'+fig(14,1,'홈·챌린지 UI')+fig(14,2,'기간별 가계부 UI')+'</div>'+small('Behance 공개 이미지')+'</div>'
b='<div class="casecol"><h2>PROJECT 10 · merging (머징)</h2>'+section('서비스 개요',body('커밋과 커뮤니티로 개발자가 꾸준히 성장하도록 돕는 앱'))+section('핵심 실행',body('Apple Developer Academy @POSTECH 1기 활동 중 iOS·Android·Web 기획과 디자인 참여'))+section('팀 성과',outcome('App Store ‘오늘의 앱’ 선정','2022년 팀 프로젝트'))+'<div class="triple mini-pics">'+fig(14,3,'App Store 공개 이미지')+fig(14,4,'')+fig(14,5,'')+'</div></div>'
page(16,'SIDE PROJECTS · 당근채찍 / merging','2022 · 팀 프로젝트','과기정통부 장관상과 App Store ‘오늘의 앱’','핀테크 서비스 디자인, 개발자 커뮤니티 앱 기획·디자인',twocol(a,b),'팀 프로젝트 · UI/UX 기획 및 디자인',links(14,['당근채찍 디자인','App Store','선정 소식']),typ='summary')
#17 research LLM
left=section('연구 질문',body('AI에 더 구체적으로 요청하면 UX 조사 결과를 더 믿을 수 있을까?'))+section('검증 설계',outcome('108개 결과물','6개 설계·분석 과업 × 3개 모델 × 2개 요청 방식 × 3회 반복.')+steps(['같은 입력 자료','짧은 지시 / 구체적 지시','과업별 4개 기준<br>총 24개']))+section('사람 평가',body('실제 자료 P2 결과물 17개에서 선별한 30문장을 원문과 대조. 11/14 13시 기준 제출 46건 중 확인 문항 통과 25건.'))+'<div class="research-callout"><b>원자료 94명 → AI 답변 92명</b><p>수치가 원문과 다른 문장도 있었습니다. 이 오류를 틀렸다고 판단한 횟수는 25회 중 22회였습니다.</p></div>'+small('2026.11.14 중간 평가')
right='<h2>01 · LLM 예비 채점 평균</h2>'+chart_pair(bars_panel('사용성 테스트 근거 추적',[('짧은 지시',3.00,'3.00',SECONDARY),('구체적인 지시',4.67,'4.67',COBALT)],5,'0~5점'),bars_panel('설문 수치 정확성',[('짧은 지시',2.11,'2.11',SECONDARY),('구체적인 지시',2.22,'2.22',COBALT)],5,'0~5점'),'근거 추적 +1.67점 · 수치 정확성 +0.11점')+'<h2 class="evidence-detail">02 · 원자료를 보여줘도 놓친 AI 오류</h2>'+human_detection_chart()+small('선별 오류 문장별 판정 횟수')
page(17,'RESEARCH · 02','탐색 연구 · 2026.11.14 중간 평가','AI가 근거를 더 잘 제시했지만 수치 오류는 남았습니다','대화형 LLM UX 조사 설계·분석 | 짧은 지시와 구체적인 지시 비교',grid(left,right),'출처: 소논문 · 연구 중간 평가',links(15,['소논문 공개본','장표 공개본'])+'　'+link(18,'사용성 테스트')+'　<a href="https://obssr.od.nih.gov/sites/g/files/mnhszr296/files/Design-Decisions-in-Research.pdf#page=3">NIH 연구 과정</a>',typ='data')
#18 research UT
left=section('검증 목적',body('주문 확인 화면 도달과 실제 금액 이해를 구분하여 확인.'))+section('검증 설계',body('비대면 주문 확인 시안. 정답 금액 116,100원(실제 결제 없음). Maze 테스트 결과, 두 시안 모두 목표 화면 도달 성공률은 100%였습니다.'))+section('문항별 응답',count_diagram())+section('검증 범위',body('금액 문항 응답자: 쿠폰 7명 · 자동 할인 6명'))+section('후속 검증',body('자동 할인 시안에서도 최저가인지 판단하기 어려웠습니다. 가격 인하 근거 표시를 검증.'))
right='<h2>가격 인하 자동 반영 프로토타입</h2><div class="triple phones">'+fig(15,1,'홈 · 가격 인하 알림')+fig(15,2,'장바구니 · 할인 반영')+fig(15,3,'주문 확인 · 총 결제 금액')+'</div>'
page(18,'RESEARCH · 01','2026.11.09 Maze 보고서 확인','화면 도달률은 100%였지만 결제 금액 이해에는 차이가 있었습니다','탐색 연구 · 사용성 테스트 | 화면 도달과 금액 이해의 차이',grid(left,right),'출처: 소논문 · Maze 리포트(2026.11.09 확인)',links(15,['소논문 공개본','장표 공개본'])+'　'+link(17,'LLM 평가'),typ='data')
#19 Kakao channel: actual received messages supplied by user. Crop ad cards only.
left=section('고객 접점',body('오픈패스 카카오톡 채널로 컨퍼런스 얼리버드, 무료 세미나, 국비 과정 모집을 안내했습니다.'))
right=section('메시지 구성',body('행사와 세미나에는 신청 버튼을, 국비 과정에는 세미나 글을 읽을 수 있는 버튼을 배치했습니다.'))
rows=[('kakao-sent-1.jpg','9/18 · OPEN SQUARE','발송 1,716회 · 열람 906회 · 클릭 107회'),('kakao-sent-2.jpg','11/19 · Physical AI 세미나','발송 1,738회 · 열람 868회 · 클릭 92회'),('kakao-sent-3.jpg','12/15 · 포트폴리오 세미나','발송 1,722회 · 열람 745회 · 클릭 71회'),('kakao-sent-4.jpg','12/29 · 포트폴리오 과정','발송 1,718회 · 열람 748회 · 클릭 21회'),('kakao-sent-5.jpg','12/29 · 디자인시스템','발송 1,709회 · 열람 601회 · 클릭 51회')]
def sent_group(title,items):
 return '<div class="sent-group"><h2>'+title+'</h2><div class="sent-row">'+''.join(f'<figure><div class="sent-photo"><img src="assets/{name}" alt="{html.escape(label)}"></div><figcaption><b>{html.escape(label)}</b><br>{html.escape(desc)}</figcaption></figure>' for name,label,desc in items)+'</div></div>'
content=grid(left,right)+'<div class="kakao-sent-gallery">'+sent_group('행사·세미나 단일 카드',rows[:3])+sent_group('과정 모집 캐러셀',rows[3:])+'</div>'+small('카카오톡 채널 메시지별 발송·총 열람·클릭 집계')
page(19,'DUOTONE / OPENPATH · UX/UI 국비 과정','2026.09~12 · 실제 발송 광고','고객의 관심 단계에 맞춰 카카오톡 광고를 발송했습니다','오픈스퀘어·무료 세미나·국비 과정 모집 | 광고 메시지 사례',content,'출처: 오픈패스 채널 수신 화면 및 메시지 상세통계',link(5,'4 · Meta 광고 분석')+'　'+link(20,'6 · 채널 성과'),typ='data')
#20 Channel statistics: exact values from user-shared monthly and profile analytics.
def cohort_table():
 rows=[('7월',2,[100,100,100,100,100,100]),('8월',8,[100,100,100,87,87]),('9월',22,[100,100,95,90]),('10월',22,[100,100,95]),('11월',6,[83,66]),('12월',6,[100])]
 result='<table class="retention-table"><thead><tr><th>추가월</th><th>추가</th>'+''.join(f'<th>{i}개월차</th>' for i in range(6))+'</tr></thead><tbody>'
 for month,n,values in rows:
  result+=f'<tr><td>{month}</td><td>{n}명</td>'+''.join(f'<td style="background:{"#b3c8f5" if v==100 else "#c3d3f4" if v>=95 else "#d8e3f7" if v>=87 else "#e2eafa" if v>=80 else "#eff3fb"};color:#203b74;font-weight:650">{v}%</td>' for v in values)+''.join('<td class="unavailable">—</td>' for v in range(6-len(values)))+'</tr>'
 return result+'</tbody></table>'
def card_bars():
 rows=[('첫 카드',12,38),('후속 카드 2~6장 합계',9,13)]
 parts=['<svg class="evidence-svg" viewBox="0 0 430 122" role="img" aria-label="첫 카드와 이후 카드의 클릭 비교">','<rect x="110" y="4" width="11" height="11" rx="1" fill="#aebff1"/><text x="127" y="14" font-size="12" fill="#51607b">포트폴리오</text><rect x="229" y="4" width="11" height="11" rx="1" fill="#3158ce"/><text x="246" y="14" font-size="12" fill="#51607b">디자인시스템</text>']
 for i,(label,p,d) in enumerate(rows):
  y=26+44*i;parts.append(f'<text x="0" y="{y+13}" font-size="12" fill="#56647d">{label}</text>')
  for j,v in enumerate([p,d]):
   yy=y+j*13;w=260*v/38;parts.append(f'<rect x="133" y="{yy}" width="{w}" height="9" rx="2" fill="{["#aebff1","#3158ce"][j]}"/><text x="{138+w}" y="{yy+8}" font-size="11" font-weight="650" fill="#253b65">{v}</text>')
 parts.append('</svg>');return ''.join(parts)
left=section('12월 메시지 3건',outcome('2,094회','총 열람 · 전월 대비 +241%')+body('발송 5,149회 · 클릭 143회'))+section('12/29 캐러셀 클릭률',body('<b>포트폴리오 3.1% · 디자인시스템 8.6%</b>'))+section('첫 카드에 클릭 69.4% 집중',card_bars()+body('두 메시지의 클릭 72회 중 50회가 첫 장에서 발생했습니다. 첫 장 조회 1,536회, 두 번째 장 조회 192회였습니다.'))+section('인사이트',body('첫 카드에 고객의 고민과 핵심 메시지를 배치하는 것이 중요했습니다.'))
right='<h2>첫 카드 핵심 이미지</h2><div class="two first-card-visual"><figure><div class="first-banner"><img src="assets/kakao-sent-4.jpg"></div><figcaption>포트폴리오 · 첫 카드 클릭 12회</figcaption></figure><figure><div class="first-banner"><img src="assets/kakao-sent-5.jpg"></div><figcaption>디자인시스템 · 첫 카드 클릭 38회</figcaption></figure></div><h2>신규 친구의 월별 유지율</h2>'+cohort_table()+small('월별 신규 친구 기준 · —: 아직 집계 기간이 지나지 않음')+section('채널 이용자 특성',body('친구 1,703명 · 30~34세와 서울 거주자의 비중이 가장 높았습니다.'))
page(20,'DUOTONE / OPENPATH · UX/UI 국비 과정','2026.12 · 카카오톡 채널 관리자','캐러셀 클릭의 69.4%가 첫 장에 집중됐습니다','카카오톡 채널 월간 통계 | 메시지별 반응·카드별 클릭·친구 유지',grid(left,right),'출처: 카카오톡 채널 관리자 2026년 12월 리포트·메시지 상세통계',link(19,'5 · 실제 발송 광고'),typ='data')
assert len(P)==20
P=[P[k-1] for k in ORDER]
assert len(P)==19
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

/* Standard 16:9 canvas with a separate, static left journey map. Main content width remains unchanged. */
.sheet{width:1440px;height:810px;padding:42px 134px 52px}.sheet.has-rail{padding-left:212px;padding-right:56px}.sheet:not(.has-rail) footer{left:134px;right:134px}.has-rail footer{left:212px;right:56px;bottom:24px}.sheet:not(.has-rail) footer{bottom:24px}
.journey-rail{position:absolute;left:32px;top:42px;bottom:30px;width:154px;border-right:1px solid var(--line);padding-right:16px;display:flex;flex-direction:column;color:var(--ink)}
.rail-code{font-size:13px;letter-spacing:-.02em;font-weight:800;color:var(--blue);line-height:1.1}.rail-action{font-size:20px;letter-spacing:-.03em;font-weight:700;margin-top:8px;line-height:1.10}.rail-label{font-size:13px;line-height:1.45;color:var(--text);font-weight:500;margin:8px 0 4px;word-break:keep-all}.action-nav{display:flex;gap:3px;margin-top:10px}.action-nav a{display:flex;justify-content:center;align-items:center;width:19px;height:19px;border:1px solid #d7e0f0;border-radius:50%;text-decoration:none;color:#6d7b8d;font-size:12px;line-height:1}.action-nav a.sel{background:#3158d0;border-color:#3158d0;color:#fff;font-weight:700}
.rail-divider{height:1px;background:var(--line);margin:21px 0 15px}.journey-title{font-size:11px;font-weight:700;color:var(--muted);letter-spacing:.025em}.journey-caption{font-size:11px;color:var(--muted);margin:4px 0 14px;line-height:1.3}.journey-list{display:block}.funnel-graphic,.process-graphic{display:block;width:100%;height:auto;overflow:visible;font-family:Pretendard,"Noto Sans KR",sans-serif;letter-spacing:0}.journey-stage{padding:7px 9px;background:#f4f6f9;border-left:2px solid transparent;min-height:49px;border-radius:2px;color:#667180}.journey-stage b{display:block;font-size:14px;line-height:1.1}.journey-stage small{display:block;font-size:10px;line-height:1.15;margin-top:3px}.journey-stage.on{background:#eaf0ff;border-left-color:var(--blue);color:#234fc3}.journey-stage.on b{font-weight:800}.journey-stage.on small{color:#3156b6}.outside{font-size:11px;font-weight:650;color:#526575;border-bottom:1px solid var(--line);padding:5px 0;margin-top:12px}.journey-note{font-size:12px;line-height:1.55;margin-top:17px;color:var(--text);font-weight:500}.journey-legend{font-size:10.5px;line-height:1.55;color:var(--muted);margin-top:auto;padding-top:10px}.legend-dot{display:inline-block;width:6px;height:6px;background:#3459ca;border-radius:50%;margin-right:5px;vertical-align:1px}.sheet .part h3{letter-spacing:-.005em}.wide img{height:400px;max-height:400px}.graph img{height:525px;max-height:525px}.posters figure img{height:445px;max-height:445px}.phones figure img{height:420px;max-height:420px}.mini-pics figure img{height:210px;max-height:210px}#page-03 .forecast img{height:320px;max-height:320px}#page-03 .thumbs img{height:125px}

.ads-row{display:grid;grid-template-columns:1fr 1fr;gap:13px;margin:5px 0 10px}.ads-row figure{margin:0;min-width:0}.ads-row figure img{height:158px;max-height:158px;width:auto;max-width:100%;object-fit:contain;object-position:left center}.ads-row figcaption{font-size:11.5px!important;line-height:1.35!important}.ads-row figcaption b{font-size:12px;color:#273754}
 #page-05 .research-callout{margin-top:10px;padding:10px 14px}
.ads-four{grid-template-columns:repeat(4,minmax(0,1fr));gap:11px}.ads-four figure img{height:130px;max-height:130px}.ads-four figcaption{font-size:11.5px!important}.ads-four figcaption b{font-size:12.5px}.creative-gallery{border-top:1px solid #d9dfe8;margin-top:6px}.creative-gallery .evidence-detail{margin-top:8px!important;margin-bottom:5px}.gallery-four{grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin:0 0 4px}.gallery-four figure{display:grid;grid-template-columns:132px minmax(0,1fr);gap:12px;align-items:center}.gallery-four figure img{box-sizing:border-box;width:132px;height:140.34px;max-width:132px;max-height:140.34px;object-fit:contain;object-position:center;background:#fff;border:0;border-radius:4px}.gallery-four figcaption{margin:0!important;align-self:center;line-height:1.55!important}.gallery-four figcaption b{display:block;min-height:17px;margin-bottom:3px;line-height:1.3}.gallery-four figcaption br{display:none}.gallery-four .ad-detail{display:block;font-size:12px;line-height:1.55;white-space:nowrap}.gallery-four figcaption b{font-size:13px;margin-bottom:7px}.creative-gallery p.fine{margin:2px 0!important;font-size:11.5px!important}
.grid.compact-creative{grid-template-columns:minmax(0,445px) minmax(0,1fr);column-gap:36px}.compact-creative .part{margin-bottom:6px!important}.compact-creative .chart-pair{margin-top:5px}.compact-creative .chart-panel svg{max-height:150px}.compact-creative .data-table.compact td,.compact-creative .data-table.compact th{padding:6px 5px!important}.compact-creative .evidence-detail{margin-top:8px!important}.compact-creative .chart-caption{margin:3px 0 7px!important}
 #page-06 .chart-panel svg{max-height:145px}#page-06 .chart-pair{margin-top:6px!important;margin-bottom:2px!important}#page-06 .data-table.compact th,#page-06 .data-table.compact td{padding:5px 6px!important}#page-06 .chart-caption{margin:3px 0 7px!important}#page-06 .evidence-detail{margin-top:9px!important}
 #page-19 .grid .part{margin-bottom:9px}.kakao-sent-gallery{display:grid;grid-template-columns:3fr 2fr;gap:22px;margin-top:9px;align-items:start}.sent-group h2{font-size:17px;margin:0 0 9px;color:#28384f}.sent-row{display:flex;gap:12px;align-items:start}.sent-row figure{flex:1;min-width:0;margin:0}.sent-photo{height:245px;display:flex;justify-content:center;align-items:center}.sent-photo img{display:block;object-fit:contain;object-position:center;width:auto;height:auto;max-width:100%;max-height:245px;border-radius:0;clip-path:inset(3px round 8% / 7%)}.sent-group:last-child .sent-photo{height:323px}.sent-group:last-child .sent-photo img{max-height:323px;border-radius:0;clip-path:inset(3px round 8% / 7%)}.kakao-sent-gallery figcaption{font-size:13px;line-height:1.4;margin-top:10px}.kakao-sent-gallery figcaption b{font-size:13px;color:#253450}.kakao-sent-gallery + .fine{margin-top:10px!important}
 #page-20 .grid .part{margin-bottom:12px}.retention-table{font-size:13px;line-height:1.3;margin:12px 0 8px;border-collapse:separate;border-spacing:2px}.retention-table th,.retention-table td{padding:9px 5px;text-align:center;border:0;white-space:nowrap}.retention-table th{background:#f5f7fa}.retention-table td.unavailable{background:#f6f8fa;color:#b1bac8}.retention-table td:first-child,.retention-table td:nth-child(2){background:#f5f7fa;color:#38465b}.retention-table+ .fine{margin-bottom:18px!important}
 /* One editorial hierarchy for the full-project and analytical page families. */
.grid.data,.grid.case{grid-template-columns:minmax(0,445px) minmax(0,1fr);column-gap:36px}.sheet.has-rail h1{font-size:32px;line-height:1.20;letter-spacing:-.04em;margin-top:16px;margin-bottom:5px}.sheet.has-rail .sub{font-size:16px;line-height:1.4;margin-bottom:20px}.sheet.has-rail header{font-size:13px;letter-spacing:.035em}.sheet.has-rail header span+span{font-size:12px}.sheet .part{margin-bottom:15px}.sheet .part h3{font-size:14px;line-height:1.3;color:#506078;font-weight:700;letter-spacing:0;margin-bottom:5px}.sheet .part.execution h3{color:var(--blue)}.sheet .part p{font-size:16px;line-height:1.5;color:#323743}.sheet h2{font-size:20px;line-height:1.35;letter-spacing:-.025em}.sheet figcaption,.chart-caption{font-size:12px;line-height:1.45;color:#617084}.sheet p.fine{font-size:12.5px;line-height:1.45;color:#617084}.sheet footer{font-size:11px;line-height:1.35}.sheet .metrics b,.sheet .metric{font-size:32px;line-height:1.15;font-weight:750}.sheet .outcome p,.sheet .metrics span{font-size:14px}.sheet .steps small{color:#4163bb}.sheet .steps>div{border-bottom:1px solid #ccd7ef;background:#f3f6fc;font-size:13px}.sheet .data-table.compact{font-size:14px;line-height:1.3;margin:8px 0 14px}.sheet .data-table.compact td,.sheet .data-table.compact th{padding:9px 6px}.sheet .data-table.compact th{background:#f7f9fc}.sheet .data-table.compact td:first-child,.sheet .data-table.compact th:first-child{white-space:normal}.chart-pair{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin:15px 0 4px;align-items:start}.chart-panel{min-width:0}.evidence-svg{display:block;width:100%;height:auto;font-family:Pretendard,"Noto Sans KR",sans-serif}.chart-caption{margin:6px 0 14px}.evidence-detail{margin-top:16px!important;font-size:17px!important;color:#26364d}.vector-figure{margin-top:6px}.research-callout{border-left:2px solid var(--blue);background:#f2f5fc;padding:14px 16px;margin-top:22px;font-size:16px;color:#273754}.research-callout p{font-size:14px;margin-top:6px;line-height:1.4;color:#4e5e72}.count-diagram{margin:5px 0 0}.sheet #page-07 .thumbs figure img,#page-07 .thumbs figure img{height:145px;max-height:145px}#page-03 .part{margin-bottom:9px}#page-06 .part{margin-bottom:11px}#page-06 .part p{font-size:15.5px}#page-18 .part{margin-bottom:10px}#page-18 .part p{font-size:15.5px}#page-18 .count-diagram svg{max-height:134px}#page-04 .graph img{width:100%;height:505px;max-height:505px;object-fit:contain}.sheet .profilecol h3{font-size:19px}.sheet .pillars h3{font-size:14px;color:var(--blue)}
@page{size:1080pt 607.5pt;margin:0}@media screen and (max-width:1439px){main{width:100%;overflow-x:auto}.sheet{margin:0 0 20px}}
#page-11 .posters{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;align-items:start}#page-11 .posters figure{margin:0;min-width:0}#page-11 .posters figure img{box-sizing:border-box;display:block;width:100%!important;height:395px!important;max-height:none!important;object-fit:contain;object-position:center;background:#f3f5f8;border:1px solid #e0e6ef;padding:9px}#page-11 .posters figcaption{margin-top:8px;text-align:left;line-height:1.3}
#page-04 .graph img{height:auto!important;max-height:none!important;width:100%!important;clip-path:inset(0 0 4.5% 0);margin-bottom:-27px}.sheet.has-rail h1{letter-spacing:-.018em}.funnel-graphic text,.process-graphic text{letter-spacing:.16px}.rail-label,.journey-note{letter-spacing:.05px}.sent-row figcaption{font-size:11.9px!important;letter-spacing:0}.first-card-visual figure{margin:2px 0 12px}.first-card-visual .first-banner{width:190px;height:142px;overflow:hidden;margin:auto;border-radius:10px}.first-card-visual img{height:auto;width:190px;max-height:none;object-fit:contain;clip-path:inset(2px round 7px)}.first-card-visual figcaption{text-align:center}.product-evolution{display:grid;grid-template-columns:1fr 1fr;gap:14px}.product-evolution figure{margin:0}.product-evolution img{height:175px;object-fit:contain;background:#f6f8fb;border:1px solid #e4e9f1}.product-evolution figcaption{font-size:12px}.curriculum-visual{height:175px;background:#f2f5fc;border:1px solid #e4e9f1;display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:11px}.curriculum-visual b{grid-column:span 2;font-size:14px;color:#2855d9}.curriculum-visual div{background:white;border-left:2px solid #3159d4;display:flex;align-items:center;padding:6px;font-size:13px;color:#273754}#page-20 .retention-table th,#page-20 .retention-table td{padding:6px 4px}#page-20 .grid .part{margin-bottom:9px}#page-20 .first-card-visual figure{margin-bottom:4px}.action-nav a{width:18px;height:18px;font-size:11px}
'''
doc='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>한연희 | PM 포트폴리오</title><style>'+css+'</style></head><body><main>'+''.join(P)+'</main></body></html>'
doc=re.sub(r'page-(\d{2})(?!\d)',lambda m:f'page-{NEW_NUM.get(int(m.group(1)),int(m.group(1))):02}',doc)
Path('portfolio.html').write_text(doc)
