from pathlib import Path
import json,html,re
m=json.loads(Path('assets/manifest.json').read_text())
P=[]
ORDER=[2, 3, 4, 6, 22, 5, 19, 7, 9, 10, 21, 12, 13, 18, 14, 15, 16]
NEW_NUM={k:i+1 for i,k in enumerate(ORDER)}
NEW_NUM[23]=NEW_NUM[18]
NEW_NUM[20]=NEW_NUM[19]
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
journey_meta[3]=('PROJECT 01','ACTION 1','상품 배치·지원 경로 개선',[0,1,2],'플랫폼 이관과 상품 배치 개선')
journey_meta[19]=('PROJECT 01','ACTION 5','카카오톡 채널 광고',[0,2], '광고 메시지와 지원·신청 버튼')
journey_meta[20]=('PROJECT 01','ACTION 6','메시지 반응 분석',[2,3], '첫 카드 클릭 집중도')
for _k,_act in [(4,2),(6,3),(5,4),(19,5)]:
 _j=journey_meta[_k]; journey_meta[_k]=('PROJECT 01',f'ACTION {_act}',*_j[2:])
for _k,_code,_act in [(7,'PROJECT 02','ACTION'),(9,'PROJECT 03','ACTION'),(10,'PROJECT 04','ACTION 1'),(11,'PROJECT 04','ACTION 2'),(12,'PROJECT 05','ACTION'),(13,'PROJECT 06','ACTION'),(14,'PROJECT 07','ACTION'),(15,'PROJECT 08','ACTION'),(16,'PROJECT 09·10','ACTION')]:
 _j=journey_meta[_k]; journey_meta[_k]=(_code,_act,*_j[2:])
journey_meta[18]=('RESEARCH','ACTION','UX 리서치·AI 검증',[],'사용자 관찰과 원자료 검증')
journey_meta[21]=('PROJECT 04','ACTION 2','사업 제안·상품 운영',[0,2],'공공사업 운영과 제품 소개')
journey_meta[22]=('PROJECT 01','ACTION 4','초기 과정·세미나 광고 비교',[0],'소재별 클릭과 지원 행동 대조')
journey_meta[5]=('PROJECT 01','ACTION 5','광고 소재·비용 비교',[0],'광고 유입·지원서 클릭 비용 분석')
journey_meta[19]=('PROJECT 01','ACTION 6','채널 운영·반응 분석',[0,2,3],'')
journey_meta[20]=('PROJECT 01','ACTION 7','메시지 반응 분석',[2,3],'첫 카드 클릭 집중도')
journey_meta[18]=('RESEARCH 01·02','ACTION','사용성·AI 결과 검증',[],'사용자 관찰과 원자료 대조')
journey_meta[23]=('RESEARCH 02','ACTION','AI 응답 검증',[],'AI 생성 결과와 실제 자료 대조')
journey_stages = [('고객 획득','Acquisition'),('첫 핵심 경험','Activation'),('이용·참여','Engagement'),('재이용·유지','Retention'),('수익화','Monetization')]
def rail(k):
 if k not in journey_meta: return ''
 project, action, label, active, note = journey_meta[k]
 action = "ACTION " + (action.split()[-1].zfill(2) if len(action.split())>1 else "01")
 nav = ''
 if k in (3,4,5,6,19,20,22):
  nav = '<div class="action-nav">'+''.join(f'<a class="{"sel" if j==k else ""}" href="#page-{j:02}" aria-label="{html.escape(journey_meta[j][2])}" title="{html.escape(journey_meta[j][2])}">{NEW_NUM[j]-1}</a>' for j in ORDER[1:7])+'</div>'
 # Smooth quadratic silhouette, cut into five horizontal ribbons. Labels follow each curved edge.
 bands=[]
 active_tones=['#3159d4','#3159d4','#2853c7','#2853c7','#2853c7']
 inactive_tones=['#e5ebf7','#e5ebf7','#d6e0f2','#d6e0f2','#d6e0f2']
 H=231.0; cx=38.0
 def edge(y):
  t=y/H; half=37*(1-1.68*t+.68*t**2); slope=37*(-1.68+1.36*t)/H
  return cx+half,cx-half,slope
 for i,(ko,en) in enumerate(journey_stages):
  y=47*i; endy=min(y+43,H); tall=endy-y; right,left,slope0=edge(y); hi,lo,slope1=edge(endy)
  # Each band has true curved Bezier sides, all on the same continuous silhouette.
  curve=f'M {left:.2f} {y:.2f} H {right:.2f} C {right+slope0*tall/3:.2f} {y+tall/3:.2f} {hi-slope1*tall/3:.2f} {endy-tall/3:.2f} {hi:.2f} {endy:.2f} H {lo:.2f} C {lo+slope1*tall/3:.2f} {endy-tall/3:.2f} {left-slope0*tall/3:.2f} {y+tall/3:.2f} {left:.2f} {y:.2f} Z'
  bg=active_tones[i] if i in active else inactive_tones[i]; ink='#2853c7' if i in active else '#63738b'; labelx=edge(y+tall/2)[0]+8
  bands.append(f'<g><path d="{curve}" fill="{bg}"/><text x="{labelx:.2f}" y="{y+17}" font-size="11.7" font-weight="{750 if i in active else 500}" fill="{ink}">{html.escape(en)}</text><text x="{labelx:.2f}" y="{y+32}" font-size="11.5" fill="{ink}">{ko}</text><path d="M {labelx:.2f} {y+43} H 146" stroke="#d6e0f2" stroke-width=".65" fill="none"/></g>')
 rows='<svg class="funnel-graphic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 235" role="img" aria-label="고객 획득, 첫 핵심 경험, 이용·참여, 재이용·유지, 수익화"><title>Product lifecycle metrics</title>'+''.join(bands)+'</svg>'

 # Frameworks are selected by the nature of the work, not imposed on unrelated projects.
 title='PRODUCT FUNNEL'; caption='제품 성장 단계'; outside=''
 if k in (12,13):
  title='PROTOTYPE PROCESS'; caption='시제품 기획·제작'
  labels=[('Define','문제 정의'),('Design','UX·UI 설계'),('Prototype','팀 시제품 제작')]
  parts=['<svg class="process-graphic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 232" role="img" aria-label="Prototype Process: Define, Design, Prototype"><title>Prototype Process</title><path d="M22 42 V177" fill="none" stroke="#a7b9e9" stroke-width="1.4"/>']
  for i,(en,ko) in enumerate(labels):
   y=35+75*i
   parts.append(f'<circle cx="22" cy="{y}" r="9" fill="#2853c7"/><text x="42" y="{y-2}" font-size="14" font-weight="700" fill="#2853c7">{en}</text><text x="42" y="{y+14}" font-size="11.5" fill="#2853c7">{ko}</text><path d="M42 {y+26} H146" stroke="#d6e0f2" stroke-width=".65"/>')
   if i<2:parts.append(f'<path d="M18 {y+37} L22 {y+42} L26 {y+37}" stroke="#6488df" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>')
  parts.append('</svg>');rows=''.join(parts)
 elif k in (17,18,23):
  title='RESEARCH LIFECYCLE'; caption='연구 질문부터 결과 공개'; labels=[('Concept','연구 질문',1),('Planning','실험 설계',1),('Data collection','자료 수집',2 if k in (17,23) else 1),('Analysis','결과 분석',2 if k in (17,23) else 1),('Dissemination','결과 공개',1)]
  parts=['<svg class="process-graphic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 232" role="img" aria-label="Research Lifecycle"><title>Research Lifecycle</title><path d="M 10 14 V 202" stroke="#d6e0f2" stroke-width="1.2" fill="none"/>']
  for i,(en,ko,status) in enumerate(labels):
   y=14+47*i; fill='#2853c7' if status==1 else 'white'; stroke='#2853c7'; ink='#2853c7'
   parts.append(f'<circle cx="10" cy="{y}" r="4.8" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/><text x="25" y="{y}" font-size="11.6" font-weight="650" fill="{ink}">{html.escape(en)}</text><text x="25" y="{y+15}" font-size="11.5" fill="{ink}">{html.escape(ko)}</text>')
  parts.append('</svg>');rows=''.join(parts)
 legend_html='<span class="legend-dot"></span>관여 단계' if k not in (12,13,17,18,23) else '<span class="legend-dot"></span>참여 단계'

 return f'<aside class="journey-rail" aria-label="프로젝트와 담당 업무"><div class="rail-code">{project}</div><div class="rail-action">{html.escape(label)}</div>{nav}<div class="rail-divider"></div><div class="journey-title">{title}</div><p class="journey-caption">{caption}</p><div class="journey-list">{rows}</div>{outside}<p class="journey-legend">{legend_html}</p></aside>'

# Evidence graphics: native SVG generated from the supplied, verified aggregate values.
COBALT='#3159d4'; SECONDARY='#a7b9e9'; THIRD='#63738b'; INK='#253248'
def bars_panel(title,rows,maxv,range_label,compact=False):
 # Name, numeric value, display value, fill
 w=326; top=34 if compact else 42; rowh=36 if compact else 51; H=top+rowh*(max(3,len(rows)) if compact else len(rows))+(7 if compact else 23)
 a=[f'<svg class="evidence-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" role="img" aria-label="{html.escape(title)}"><title>{html.escape(title)}</title><text x="0" y="15" font-size="15" font-weight="700" fill="{INK}">{html.escape(title)}</text><text x="0" y="31" font-size="10.5" fill="#63738b">{html.escape(range_label)}</text>']
 for i,(name,value,display,color) in enumerate(rows):
  y=top+i*rowh; bw=max(0,(w-1)*value/maxv)
  a.append(f'<text x="0" y="{y+11}" font-size="13" fill="#435168">{html.escape(name)}</text><text x="{w-1}" y="{y+11}" text-anchor="end" font-size="14" font-weight="700" fill="{INK}">{html.escape(display)}</text><rect x="0" y="{y+20}" width="{w-1}" height="10" rx="2" fill="#f2f5fb"/><rect x="0" y="{y+20}" width="{bw:.2f}" height="10" rx="2" fill="{color}"/>')
 a.append('</svg>');return '<div class="chart-panel">'+''.join(a)+'</div>'
def chart_pair(a,b,caption=''):
 return '<div class="chart-pair">'+a+b+'</div>'+('<p class="chart-caption">'+caption+'</p>' if caption else '')
def newsletter_chart():
 vals=[23.1,24.2,25.0,27.3,32.3,36.0,21.4,32.1,28.0]; w=680;h=364;left=42;right=9;top=86;bottom=314;plotw=w-left-right;step=plotw/len(vals)
 a=[f'<svg class="evidence-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="3월부터 11월 뉴스레터 이메일 오픈율"><text x="0" y="18" font-size="20" font-weight="700" fill="{INK}">뉴스레터 이메일 오픈율</text><text x="0" y="36" font-size="12.5" fill="#63738b">발송 성공 대비 · 스티비 오픈 집계</text>']
 for v in [0,10,20,30,40]:
  y=bottom-(bottom-top)*v/40;a.append(f'<line x1="{left}" x2="{w-right}" y1="{y}" y2="{y}" stroke="#e5ebf7" stroke-width="1"/><text x="{left-7}" y="{y+4}" font-size="11" text-anchor="end" fill="#738092">{v}%</text>')
 for i,v in enumerate(vals):
  x=left+(i+.5)*step;y=bottom-(bottom-top)*v/40;fill=SECONDARY if i<3 else COBALT
  a.append(f'<rect x="{x-19}" y="{y}" width="38" height="{bottom-y}" rx="2" fill="{fill}"/><text x="{x}" y="{y-8}" font-size="13" text-anchor="middle" font-weight="650" fill="{INK}">{v:.1f}%</text><text x="{x}" y="{bottom+21}" font-size="12" text-anchor="middle" fill="#435168">{i+3}월</text>')
 # 9월 주석: 사용자 설명에 따른 연휴 영향
 x=left+(6+.5)*step
 num_y=bottom-(bottom-top)*21.4/40-8
 a.append(f'<g><ellipse cx="{x}" cy="{num_y-4:.2f}" rx="28" ry="11" fill="none" stroke="#315be0" stroke-width="1.7"/><path d="M {x+17} {num_y-13:.2f} C {x+48} {num_y-48:.2f} {x+14} 94 {x+13} 62" stroke="#315be0" stroke-width="1.65" fill="none" stroke-linecap="round"/><path d="M {x+8} 69 L {x+13} 61 L {x+18} 68" fill="none" stroke="#315be0" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/><path d="M {x-46} 9 H {x+94} V 46 L {x+83} 57 H {x-46}Z" fill="#edf2ff" stroke="#a7b9e9" stroke-width=".8"/><path d="M {x+83} 57 V 46 H {x+94}" fill="#d6e0f2" stroke="#a7b9e9" stroke-width=".8"/><rect x="{x-46}" y="9" width="140" height="3" fill="#315be0"/><text x="{x-36}" y="28" font-size="12" font-weight="700" fill="#2853c7">9월 추석 연휴 영향</text><text x="{x-36}" y="43" font-size="12" fill="#435168">열람률 하락 추정</text></g>')
 a.append('<rect x="43" y="348" width="11" height="11" rx="1" fill="'+SECONDARY+'"/><text x="60" y="358" font-size="11" fill="#435168">3~5월</text><rect x="130" y="348" width="11" height="11" rx="1" fill="'+COBALT+'"/><text x="147" y="358" font-size="11" fill="#435168">6~11월</text></svg>');return '<figure class="vector-figure">'+''.join(a)+'<figcaption>스티비 발송 통계</figcaption></figure>'
def human_detection_chart():
 rows=[('원문과 바로 비교되는 수치',22,25),('근거 없는 추정',7,12),('맥락 오독',2,12),('세고 따져야 하는 집계',5,16)]
 a=['<svg class="evidence-svg" viewBox="0 0 680 156" role="img" aria-label="오류 종류별로 사람이 찾아낸 판정 비율">']
 for i,(label,k,n) in enumerate(rows):
  y=11+37*i; a.append(f'<text x="0" y="{y+11}" font-size="13.5" fill="#435168">{label}</text><rect x="265" y="{y}" width="320" height="13" rx="2" fill="#e5ebf7"/><rect x="265" y="{y}" width="{320*k/n:.1f}" height="13" rx="2" fill="#2853c7"/><text x="675" y="{y+11}" text-anchor="end" font-size="15" font-weight="700" fill="#2853c7">{k}/{n}</text>')
 a.append('</svg>');return ''.join(a)

def count_diagram():
 rows=[('정확한 금액','쿠폰 직접 적용',1,7),('정확한 금액','가격 인하 자동 반영',4,6),('최저가 모르겠다','쿠폰 직접 적용',4,7),('최저가 모르겠다','가격 인하 자동 반영',5,6)];w=430;H=145
 a=[f'<svg class="evidence-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" role="img" aria-label="금액 및 최저가 응답 분포">']
 for i,(q,label,k,n) in enumerate(rows):
  y=19+i*31; a.append(f'<text x="0" y="{y+4}" font-size="12.5" fill="#435168">{q if i%2==0 else ""}</text><text x="126" y="{y+4}" font-size="11.5" fill="#435168">{label}</text>')
  for j in range(n):a.append(f'<circle cx="{264+j*15}" cy="{y}" r="5" fill="{COBALT if j<k else "#d6e0f2"}"/>')
  a.append(f'<text x="425" y="{y+4}" text-anchor="end" font-size="12.5" font-weight="650" fill="{INK}">{n}건 중 {k}건</text>')
  if i==1:a.append(f'<line x1="0" x2="430" y1="{y+15}" y2="{y+15}" stroke="#d6e0f2" stroke-width="1"/>')
 a.append('</svg>');return '<div class="count-diagram">'+''.join(a)+'</div>'

def page(k,employer,period,title,sub,content,source='',urls='',typ='case'):
 P.append(f'<section class="sheet {typ}{" has-rail" if k in journey_meta else ""}" id="page-{k:02}">{rail(k)}<header><span>{employer}</span><span>{period}</span></header><h1>{title}</h1><p class="sub">{sub}</p><div class="content">{content}</div><footer><span>{source}</span><span class="refs"></span><span>{NEW_NUM.get(k,0):02} / {len(ORDER)}</span></footer></section>')
def case_parts(context,task,action,result):return section('문제 정의',body(context))+section('핵심 실행',body(action))+section('성과',result)
op='2025.07~현재 | PM · Senior PM (2026.07 진급)'
go='2022.12~2025.06 | 콘텐츠 개발 매니저'
pd='2026.12.16~2027.01.01 16:00 중간집계 · 진행 중'
# Cover and career overview
P.append('<section class="sheet cover" id="page-01"><header><span>PORTFOLIO / 2027</span></header><div class="cover-inner"><h1><span>Product Manager</span><br>Portfolio</h1><h2>한연희</h2><p>교육 상품 · 학습 플랫폼</p><p><a href="mailto:jess0884@gmail.com">jess0884@gmail.com</a><br><a href="https://hanyeonhee.github.io/">hanyeonhee.github.io</a></p></div><footer><span>2027.01</span><span></span><span>01 / 18</span></footer></section>')
page(2,'','총경력 약 5년 7개월 · 2027.01.01 기준(프리랜서 포함)','한연희 | 상품·사업 및 플랫폼 기획 PM','고객 특성에 맞춰 교육 상품·컨퍼런스·세미나를 기획하고, 모집 행동 데이터를 분석하며 학습 플랫폼의 기능·권한을 설계했습니다.',twocol(
'<div class="profilecol"><h2>경력</h2><h3>DUOTONE · OPENPATH</h3><p class="fine">2025.07~현재 | PM (2026.07 Senior PM 진급)</p><p>교육 상품 기획·운영, 학습관리시스템(LMS) 기능·권한 설계, 컨퍼런스·구독 상품 운영</p><h3>goorm · EDU BIZ</h3><p class="fine">2022.12~2025.06 | 콘텐츠 개발 매니저</p><p>신규 교육 과정 제안·커리큘럼 설계·운영, 사내 해커톤 팀 수상</p><h3>eBrain · OKKY</h3><p class="fine">2020.10~2022.04 | 콘텐츠 에디터(프리랜서)</p><p>개발자 커뮤니티 콘텐츠·행사 기획 및 운영</p></div>',
'<div class="profilecol"><h2>학력·교육</h2><h3>Apple Developer Academy</h3><p>@POSTECH · 1기 수료</p><p class="fine">2022.03~2022.11</p><h3>멋쟁이사자처럼</h3><p>명지대학교 서울 · 7기 수료</p><p class="fine">2019.03~2020.02</p><h3>명지대학교</h3><p>디지털콘텐츠디자인학과 졸업</p><p class="fine">2018~2026</p></div>')+'<div class="profile-evidence"><h2>핵심 기획 경험</h2><div class="pillars"><div><h3>교육 상품 기획</h3><p>기존 수강생과 강사 의견을 분석해 신규 과정 커리큘럼을 설계하고 운영했습니다.</p><b>23명 수료 · 만족도 4.6/5</b><small>2026 수료 과정 운영 실적</small><small><a href="#page-03">오픈패스 교육 과정 · 2쪽</a> / <a href="#page-10">구름 과정 기획 · 10쪽</a></small></div><div><h3>서비스·플랫폼 기획</h3><p>학습자·강사·관리자 기능과 권한을 설계하고 이관 일정 및 검수를 담당했습니다.</p><b>모듈 3개 오픈(팀 출시)</b><small><a href="#page-03">학습 플랫폼 · 2쪽</a> / <a href="#page-04">모집 행동 분석 · 3~7쪽</a></small></div><div><h3>사업 기획·운영</h3><p>컨퍼런스 프로그램과 판매 상품을 공동 기획하고 구독 상품을 운영했습니다.</p><b>구매자 123명 · 약 986만 원</b><small>OPEN SQUARE 2026 · 25일간 팀 판매</small><small><a href="#page-07">컨퍼런스 · 8쪽</a> / <a href="#page-09">구독 상품 · 9쪽</a></small></div></div></div>','<a href="mailto:jess0884@gmail.com">jess0884@gmail.com</a> · <a href="https://hanyeonhee.github.io/">hanyeonhee.github.io</a>','2027.01',typ='summary')
# 03 acquisition: product layout and LMS migration as one connected case
left=section('문제 정의',body('기존 홈 팝업에는 한 과정만 노출돼 나머지 상품은 이벤트 메뉴에서 찾아야 했습니다.'))+section('핵심 실행',body('학습자·강사·관리자의 기능·권한을 설계하고 이관 일정 조율과 2회 검수를 담당했습니다. 이관 후 두 과정을 홈 상단에 함께 배치하고 전용 메뉴에서 각 상세 페이지와 지원서로 접근하도록 구성했습니다.'))+section('플랫폼 성과',outcome('3개 기능 모듈 오픈','팀 출시 · 콘텐츠 재생 권한, 운영 현황, 강의 탐색은 확인된 기능 사례')+small('유료 VOD에는 콘텐츠 보호 기술(DRM) 적용.'))+section('상품 기획·운영',body('2025년 12월 개강한 1~5년차 대상 24일·192시간 오프라인 국비 과정을 기획·운영했습니다.')+'<div class="metrics launch-results"><div><b>23명</b><span>2026년 수료</span></div><div><b>4.6 / 5</b><span>수강 만족도</span></div><div><b>2개</b><span>후속 과정 심사 합격</span></div></div>')
right='<h2>플랫폼 홈 화면 변경 전후</h2><div class="migration-compare"><figure><div class="migration-box">'+src(3,1,'기존 홈 팝업 한 과정')+'</div><figcaption><b>BEFORE</b> · 팝업 한 과정 노출</figcaption></figure><figure><div class="migration-box">'+src(3,2,'개선 후 홈 두 과정 비교')+'</div><figcaption><b>AFTER</b> · 홈에서 상품 비교</figcaption></figure></div><div class="migration-path"><span>기존 플랫폼</span><b>→</b><span>이관·권한 설계</span><b>→</b><span>상품 배치 개선</span></div><div class="migration-result"><b>홈에서 과정 비교·전용 메뉴 제공</b><p>한 상품만 안내하던 팝업 대신, 홈 상단과 과정별 전용 메뉴에 상세페이지·지원 경로를 배치했습니다.</p></div>'
page(3,'DUOTONE / OPENPATH · UX/UI 국비 과정',op,'플랫폼 이관 후 홈에서 두 과정을 비교하도록 구성했습니다','2026 · 플랫폼 기능·권한 설계 및 상품 기획',grid(left,right,'migration-layout'),'출처: 오픈패스 실제 상품 페이지 · LMS 이관 검수 현황')
# 04 graph
left=section('분석 목적',body('유입 규모와 지원서 클릭, 실제 지원 건수를 각각 비교했습니다.'))+section('수행 내용',body('Google Analytics 4(GA4) 방문·클릭과 지원서 응답 일자를 대조했습니다.'))+'<h2 class="comparison-title">1차·2차 마감 시점 비교(일별 합계)</h2>'+table([['지표','12/16~17','12/30~31'],['일별 방문자 수 합계','823명','3,346명'],['지원서 클릭','25회','17회'],['실제 지원(전체 경로)','4건','7건']],'data-table compact readable')+section('판단',body('1차 마감(세미나 직후) 대비 2차 마감: 방문 <span class="insight-marker">823→3,346명</span>, 클릭 25→17회, 제출 4→7건. 방문 규모와 지원 행동을 구분해 판단했습니다.'))+small('12/16~31 전체 경로: 방문자 8,244명, 지원 버튼 클릭 72명·93회, 제출 19건. 그래프는 GA4 클릭 기록 시작(12/11)부터 1/1 16시까지, 제출은 12/31까지.')
page(4,'DUOTONE / OPENPATH · UX/UI 국비 과정','2026.12.11~2027.01.01 · 1/1 16:00 중간집계','2차 마감의 일별 방문자 합계는 4배였지만 지원서 클릭은 줄었습니다','8주 완성 실무형 UX/UI 포트폴리오 과정 모집 · 방문자(명), 클릭(회), 제출(건)',grid(left,fig(4,1,'GA4 일별 집계 및 지원서 접수 자료','tall graph'),'data'),'출처: GA4 및 지원서 응답 일시 기준 모집 집계',typ='data')
# 05 creative
left=section('핵심 실행',body('Meta 이미지·영상 광고를 운영하고 광고 형식별 조회당 비용과 GA4 지원서 클릭 비용을 대조했습니다.'))+section('초기·마감 광고 비교',body('12/3~15 초기 광고 → 12/16~1/1 16시 마감 광고'))+table([['Meta 지표','초기','마감'],['상세페이지 조회당 비용','256원','145원'],['광고 클릭률','2.38%','3.38% (+1.00%p)']],'data-table compact readable')+'<div class="data-conclusion ad-observation"><b>분석 결과</b><p>릴스는 상세페이지 조회당 비용이 낮았으나, 지원서 클릭당 비용은 이미지와 비슷했습니다.</p></div>'
def ad_cost_panel(title,rows,max_value):
 return '<div class="ad-cost-panel"><h3>'+title+'</h3>'+''.join(f'<div class="ad-cost-row"><span>{label}</span><div class="ad-cost-bar"><i style="width:{value/max_value*100:.2f}%;background:{color}"></i></div><b>{value:,}원</b></div>' for label,value,color in rows)+'</div>'
right='<h2>마감 광고 형식별 비교(12/16~1/1 16시)</h2><div class="ad-cost-compare">'+ad_cost_panel('상세페이지 조회당 비용',[('릴스',111,'#3159d4'),('이미지',333,'#a7b9e9')],333)+ad_cost_panel('지원서 클릭당 비용',[('릴스',61423,'#3159d4'),('이미지',60190,'#a7b9e9')],61423)+'</div>'+table([['소재','광고비','지원서 클릭'],['릴스 4종','675,655원','11회'],['이미지 7종','361,142원','6회']],'data-table compact readable')+small('1만 원 이상 집행한 소재 비교 · 조회 비용: Meta, 지원서 클릭: GA4 · 1/1 16시 집계.')+'<div class="review-note"><b>재방문 광고(12/25~1/1 16시)</b><p>조회당 350원 · 지원 클릭 12회 · 클릭당 18,125원(광고비 217,504원).</p></div>'

gallery='<div class="creative-gallery"><h2 class="evidence-detail">포트폴리오 과정 영상 사례 (집행 기간 별도)</h2>'+ads_strip([('report-reel-30.jpg','포트폴리오 사례 소개','12/25~30 · 조회당 135원 · 지원서 클릭 6회 · 3초 이상 재생 25.0%'),('report-reel-33.jpg','상반기 채용 대비','12/30~1/1 · 조회당 76원 · 지원서 클릭 4회 · 3초 이상 재생 40.9%')],'gallery-four')+small('재생 비율 분모는 광고 노출 횟수 · 포트폴리오 과정만 집계')+'</div>'
page(5,'DUOTONE / OPENPATH · UX/UI 국비 과정',pd,'포트폴리오 마감 광고: 릴스 조회당 비용은 이미지보다 67% 낮았습니다','지원서 클릭당 비용은 릴스 61,423원 · 이미지 60,190원으로 비슷했습니다',grid(left,right,'compact-creative')+gallery,'출처: Meta Ads·GA4 소재 성과 리포트(2027.01.01 16시 중간집계)',typ='data')
# 06 GA source
# Visual Sankey reference from Maze navigation overview; counts are independently verified GA4 aggregates.
def ga_ribbon(x1,y1,x2,y2,h,color,opacity=.26):
 c=(x1+x2)/2
 return f'<path d="M{x1},{y1:.2f} C{c},{y1:.2f} {c},{y2:.2f} {x2},{y2:.2f} L{x2},{y2+h:.2f} C{c},{y2+h:.2f} {c},{y1+h:.2f} {x1},{y1+h:.2f} Z" fill="{color}" opacity="{opacity}"/>'
def ga_node(x,y,h,color):
 return f'<rect x="{x}" y="{y:.2f}" width="11" height="{h:.2f}" rx="3" fill="{color}"/>'
def ga_text(x,y,t,size=13,weight=500,fill='#36434a'):
 return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}">{html.escape(t)}</text>'
def ga_entry_sankey():
 h=172; ad=h*8378/8628; other=h*250/8628
 return '<svg viewBox="0 0 498 251" role="img" aria-label="전체 바로 진입 8628회, Paid(Meta) 8378회, Organic 250회">'+ga_text(13,23,'전체 바로 진입',14,700)+ga_text(13,44,'8,628회',23,800,'#20242a')+ga_text(242,23,'유입 경로',14,700)+ga_ribbon(24,62,246,62,ad,'#9fb1b4',.38)+ga_ribbon(24,62+ad,246,62+ad+14,other,'#315be0',.46)+ga_node(13,62,h,'#83969a')+ga_node(246,62,ad,'#83969a')+ga_node(246,62+ad+14,other,'#2853c7')+ga_text(265,81,'Paid (Meta)',14,700)+ga_text(265,103,'8,378회 · 97.1%',21,800,'#46575c')+ga_text(265,232,'Organic 250회 · 2.9%',15,800,'#2853c7')+'</svg>'
def ga_click_sankey():
 h=172;a=h*63/93;b=h*30/93;c=h*35/93;d=h*28/93
 return '<svg viewBox="0 0 650 251" role="img" aria-label="전체 지원서 클릭 93회, 바로 진입 63회, 다른 페이지 경유 30회. 바로 진입 중 Paid 35회, Organic 28회">'+ga_text(12,23,'전체 지원서 클릭',14,700)+ga_text(12,44,'93회',23,800,'#20242a')+ga_text(194,23,'경로 구분',14,700)+ga_text(423,23,'바로 진입의 출처',14,700)+ga_ribbon(23,62,194,62,a,'#8ba6e2',.32)+ga_ribbon(23,62+a,194,62+a+14,b,'#b7c1c3',.40)+ga_ribbon(205,62,423,62,c,'#9fb1b4',.40)+ga_ribbon(205,62+c,423,62+c+14,d,'#315be0',.34)+ga_node(12,62,h,'#7b8d90')+ga_node(194,62,a,'#3159d4')+ga_node(194,62+a+14,b,'#9ba7ab')+ga_node(423,62,c,'#83969a')+ga_node(423,62+c+14,d,'#2853c7')+ga_text(211,84,'바로 진입 63회',15,800,'#2f4b8a')+ga_text(211,216,'다른 페이지 경유',13,700)+ga_text(211,237,'30회',19,800,'#53656a')+ga_text(440,81,'Paid 35회',16,800,'#46575c')+ga_text(440,62+c+35,'Organic 28회',16,800,'#2853c7')+'</svg>'
ga_summary='<div class="ga-sankey-summary"><div><h3>분석 목적 및 수행 내용</h3><p>GA4에서 상세페이지에 바로 들어온 방문을 추려 경로별 지원서 클릭을 비교했습니다.</p></div><div><h3>집계 범위</h3><p>바로 진입과 다른 페이지 경유를 구분하고 방문 횟수·클릭 횟수를 각각 집계했습니다.</p></div></div>'
ga_charts='<div class="ga-sankey-charts"><article><h2>01 · 방문 흐름(회)</h2>'+ga_entry_sankey()+'</article><article><h2>02 · 지원서 클릭 흐름(회)</h2>'+ga_click_sankey()+'</article></div>'+small('각 그래프의 선 두께는 해당 집계의 횟수 비중을 나타냅니다. 방문 횟수와 클릭 횟수는 별도 집계로 표시했습니다.')
ga_rates='<div class="ga-sankey-rates"><div><small>Paid 유입 · 35 / 8,378회</small><b>0.4%</b></div><div><small>Organic 유입 · 28 / 250회</small><b><span class="insight-circle">11.2%<svg viewBox="0 0 160 68" preserveAspectRatio="none" aria-hidden="true"><path d="M18 17 C44 1 130 4 145 23 S143 56 108 61 S21 66 9 42 S26 11 54 8" fill="none" stroke="#315be0" stroke-width="2.1" stroke-linecap="round" opacity=".75"/></svg></span></b></div><div><small>Organic 유입 경로</small><p>검색 · 직접 방문 · SNS · AI 답변 · 기타</p><span>유입 경로별 고객 구성이 다를 수 있습니다.</span></div></div>'
page(6,'DUOTONE / OPENPATH · UX/UI 국비 과정','2026.12.16~31 GA4 · 1/1 중간집계','Paid 유입 97.1% · 바로 진입 대비 지원서 클릭 Paid 0.4%, Organic 11.2%','8주 완성 실무형 UX/UI 포트폴리오 과정 모집 · 지원서 클릭 비율 = 클릭 횟수 ÷ 상세페이지 바로 진입 횟수(개인 전환율 아님)',ga_summary+ga_charts+ga_rates,'출처: GA4·Meta Ads 중간집계, 광고 소재 성과 리포트 · 원자료 수치로 재시각화',typ='data')
creative_cases='<div class="compact-role"><b>수행 내용</b> · Meta 광고 소재별 클릭률·조회당 비용, GA4 지원서 클릭을 비교했습니다.</div><div class="creative-evidence"><div><h2>초기 과정 이미지 광고(12/3~15)</h2>'+ads_strip([('report-pf-04.jpg','소수 정원·동료 학습','클릭률 3.68% · 조회당 255원'),('report-pf-02.jpg','8주 포트폴리오 완성','클릭률 3.39% · 조회당 225원'),('report-pf-03.jpg','듀오톤 인턴십 기회','클릭률 3.06% · 조회당 265원'),('report-pf-05.jpg','전문가 강사진','클릭률 2.17% · 조회당 256원')],'ads-four')+'<div class="data-conclusion"><b>상세페이지 방문 대비 지원서 클릭 비율을 비교해 소재별 반응 차이를 확인했습니다.</b><p>소수 정원 소재 0.5% · 전문가 강사진 소재 <span class="insight-marker">1.9%</span> (GA4 상세페이지 방문 대비 지원서 클릭, 두 소재 비교).</p></div></div><div><h2>12/16 세미나 홍보 사례</h2>'+ads_strip([('report-seminar-pf5.jpg','5장 캐러셀','광고 클릭률 2.76% · 조회당 293원'),('report-seminar-pf1.jpg','1장 이미지','광고 클릭률 1.59% · 조회당 238원')],'ads-two')+'<div class="data-conclusion"><b>캐러셀은 광고 클릭률이 높았고, 1장 이미지는 <span class="insight-underline">조회당 비용이 낮았습니다.</span></b></div></div></div>'+small('조회당 비용: Meta 상세페이지 조회당 비용 · 광고 클릭률: 노출 대비 · 지원서 클릭 비용 및 전체 제출과 별도.')
# 07 conference
left=section('문제 발견',body('2025년 설문과 운영 회고에서 실무 사례·도구 시연 선호를 확인했습니다.'))+section('프로그램 기획',body('현업 경험을 중심으로 연사를 직접 섭외하고, 팀과 <b style="white-space:nowrap">연사 7명·패널토크 2회</b>를 구성했습니다. 오늘의집 연사에게 마이페이지 개편과 내부 AI 도구 LOOM 사례를 제안하고, 참가자 사전 질문과 패널토크 질문을 정리했습니다.'))+section('운영 우선순위',body('강연에 집중하고자 라이브 송출과 부스를 제외했습니다. 단계별 얼리버드·다시보기 단독 상품을 공동 기획하고, 동료가 제안한 연사 추천 도서 증정 이벤트를 디자이너와 함께 기획했습니다.'))+'<div class="triple os-photos">'+fig(6,1,'2025 행사 현장')+fig(6,2,'2026 현장 강연')+'<figure><img src="assets/os-book-event.jpg" alt="추천 도서 포장"><figcaption>추천 도서 증정</figcaption></figure></div>'+small('팀 기획 범위: 연사 후보 검토·행사 콘셉트·현장 동선·홍보 제작물')
right='<h2>2025년 설문 결과와 2026년 팀 판매 실적</h2>'+twocol('<div class="soft"><h3>2025</h3><p>디자이너와 AI, 함께하는 변화</p>'+outcome('46명','2025년 설문 응답자')+outcome('3.52 / 5','만족도')+small('실무 사례와 도구 시연 선호')+'</div>','<div class="soft"><h3>2026</h3><p>AI 시대, 디자이너의 관점</p>'+outcome('123명','구매자')+outcome('약 986만 원','판매액')+small('2026년 25일간 팀 판매')+'</div>')+'<div class="os-shorts"><h2>공개된 기획 비하인드 영상</h2><div class="os-video-row"><figure><img src="assets/os-short-concept.jpg" alt="디자인 행사 기획 영상 캡처"><figcaption><a href="https://youtube.com/shorts/wqqVX3EzdGs?si=aUp9FPGd59R7oKJ5">디자인 행사 기획 잡는 법 알려드림</a><small>2023년의 ‘성장’ 콘셉트를 되짚는 행사 기획 이야기</small></figcaption></figure><figure><img src="assets/os-short-meeting.jpg" alt="기획 회의 영상 캡처"><figcaption><a href="https://youtube.com/shorts/diY3zOZM_mA?si=VUCyIcpPl-xnGrO_">원래 기획 회의는 디스전 같은 겁니다</a><small>2026년 10월 행사 준비와 팀 기획 회의의 비하인드</small></figcaption></figure></div><p class="fine">오픈패스 공식 유튜브 · 2026.07.10 공개　|　<a href="https://blog.openpath.kr/open-square-2026-recap">공식 행사 후기</a></p></div>'
page(7,'DUOTONE / OPENPATH · OPEN SQUARE',op,'참가자 의견을 반영해 현업 사례 중심으로 컨퍼런스를 기획했습니다','OPEN SQUARE 2025·2026 · 연간 디자이너 컨퍼런스 · 팀 공동 기획',grid(left,right),'출처: 2025년 만족도 조사·운영 회고, 2026년 팀 판매 집계, 오픈패스 공식 유튜브')
# 08 LMS
left=case_parts('학습자, 강사, 운영팀마다 필요한 기능과 권한이 달랐고 VOD 무단 공유 위험도 있었습니다.','역할에 맞는 이용 환경과 콘텐츠 접근 권한 설계.','학습자·강사·관리자별 기능과 권한을 설계하고, 이관 일정 조율과 두 차례 검수를 담당했습니다.',outcome('LMS 3개 모듈','팀에서 VOD 재생 권한 보호, 운영 현황, 강의 탐색 기능을 오픈했습니다. 유료 VOD에는 콘텐츠 보호 기술(DRM)을 적용했습니다.'))
right=fig(7,1,'검수 진행 현황 대시보드','wide')+section('상품 배치 개선',body('이관 후 상품 배치의 자유도가 높아져 홈에서 여러 과정을 유연하게 노출할 수 있게 되었습니다.'))
page(8,'DUOTONE / OPENPATH · 원격훈련 LMS',op,'LMS 역할별 기능과 권한을 설계하고 정상 동작을 검수했습니다','2026 · 학습자의 이용 경험과 운영 효율 개선',grid(left,right),'출처: LMS 이관 검수 현황')
#09 membership
left=case_parts('개별 VOD 구매 부담을 낮추고 구독자의 이용을 지원했습니다.','구독자가 계속 이용할 수 있는 실무 콘텐츠 제공.','<b>뉴스레터 9회 발송</b>·제목과 발송 시점·대상 조정, AI 세미나 4회 및 디자인시스템 VOD 기획.',outcome('+5.4%p','발송 조건 조정 이후 관찰된 발송별 평균 열람률 변화: 24.1%→29.5%(3~5월 대비 6~11월).'))
right=newsletter_chart()
page(9,'DUOTONE / OPENPATH · VOD 멤버십',op,'뉴스레터 평균 열람률: 3~5월 24.1% → 6~11월 29.5%','2025~2026 · 연간 VOD 구독 혜택과 학습 경험',grid(left.replace('>성과<','>관찰 결과<'),right),'출처: 스티비 2026년 3~11월 발송 통계','<a href="https://hanyeonhee.github.io/portfolio-source/assets/p07-2.png">원본 집계 그래프</a>')
#10 goorm product evolution
evolution=[
('2023 · 운영 과정','goormthon TRAINING','goorm-training-2023-recruit.png','기존 상품 분석·멘토링','기존 과정 구조와 수강생·강사 의견을 분석하고, 풀스택 수강생의 프로젝트 UX를 멘토링했습니다.'),
('2024 · 사업 제안','goorm DEEP DIVE','deepdive-2024-recruit.png','사업 제안·운영','프로덕트 디자이너 교육 과정 사업 제안·운영에 참여하고, 4단계 커리큘럼을 직접 설계했습니다.'),
('2024~2025 · 개설·운영','goorm PROFECT','p09-1.jpeg','신규 심화 과정 제안·설계·운영','국비 훈련 수료생의 실무 프로젝트 경험을 위해 100% 팀 프로젝트 방식의 풀스택·클라우드 심화 과정을 제안하고 커리큘럼 설계와 운영을 담당했습니다.')
]
evo='<div class="evolution-flow">'+''.join(f'<article><div class="evo-top"><small>{n}</small><h2>{title}</h2></div><div class="evo-img"><img src="assets/{img}" alt="{title} 공식 모집 이미지"></div><h3>{key}</h3><p>{desc}</p></article>' for n,title,img,key,desc in evolution)+'</div><section class="mentor-strip"><div class="mentor-label"><small>goormthon TRAINING</small><b>별도 멘토링 사례</b><span>실제 학생 피드백 사례</span></div><article><div class="mentor-card-head"><span>01</span><h3>정보구조(IA) 피드백</h3></div><p>사용자 플로우로 설명한 구조가 정보구조도(IA)에 해당한다고 피드백했습니다.</p></article><article><div class="mentor-card-head"><span>02</span><h3>모바일 로그인 UX 피드백</h3></div><p>오류 팝업 대신 입력창 아래 오류 메시지를 표시하도록 제안했습니다.</p></article></section>'
page(10,'goorm · 교육 상품 기획',go,'기존 수강 경험을 바탕으로 신규 교육 과정의 커리큘럼을 설계했습니다','기존 과정 분석·멘토링 → 신규 상품 제안·커리큘럼 설계 및 운영',evo,'출처: 구름 공식 블로그 · 공식 모집 자료 · 멘토링 기록(학생 정보 제외)',typ='data')
#11 profect
left=case_parts('수료생 의견을 살펴보고 실무 팀 프로젝트 경험이 더 필요하다고 판단했습니다.','수료생이 실무 프로젝트를 경험할 수 있는 심화 과정 설계.','강의 대신 100% 팀 프로젝트로 진행하는 풀스택·클라우드 과정을 제안하고 커리큘럼과 운영을 전담했습니다.',body('두 달간 팀 프로젝트 중심의 심화 과정을 개설했습니다.'))+steps(['수료생 의견','실무형 과정 설계','개설·운영'])
right='<div class="pair posters">'+fig(9,1,'PROFECT 커리큘럼 소개')+fig(9,2,'PROFECT 공식 모집 자료')+'</div>'
page(11,'goorm · PROFECT',go,'수료생의 의견에서 출발한 100% 팀 프로젝트 과정','2024~2025 · 풀스택·클라우드 엔지니어링 · 약 2개월 오프라인',grid(left,right),'출처: PROFECT 공식 모집 자료',links(9,['과정 안내']))
#12 hackathon
left=case_parts('일반형 코딩 문제를 함수형으로 바꾸는 데 건당 약 20분이 걸렸습니다.','함수형 문제 수요를 파악하고 변환 작업을 자동화하는 도구 기획.','설문을 제안·작성하고 자동 변환 도구를 공동 기획·UI 디자인했습니다. 알고리즘 스터디 참여자·개발자 50여 명 중 <b>81.3%가 함수형 문제를 선호</b>했습니다.',outcome('약 20분 → 1분 내외','기존 수작업과 팀 시제품의 건당 변환 시간 비교 · 5개 팀 중 1위'))+steps(['수요 설문','공동 기획·UI 설계','팀 프로토타입 검증'])
right='<h2>실제 해커톤 발표 자료</h2><div class="purmi-slide-grid purmi-evidence"><article><img src="assets/purmi-user-friendly.jpg" alt="User friendly 발표 장표"><h3>사용자 의견을 반영한 설계</h3><p>콘텐츠 제작자가 체크박스로 작업을 선택·실행하고 진행률을 확인하도록 설계했습니다.</p></article><article><img src="assets/purmi-goorm-friendly.jpg" alt="Goorm friendly 발표 장표"><h3>기존 서비스와 일관된 디자인</h3><p>구름 디자인시스템의 컴포넌트를 활용해 신규 기능을 설계했습니다.</p></article></div>'+small('2023 구름 사내 해커톤 · 푸르미 팀 발표')
page(12,'goorm · 업무 자동화 · 푸르미',go,'코딩 문제 변환 시제품: 건당 약 20분에서 1분 내외로','2023 · 기획·UI 디자인 · 4인 팀 · 사내 해커톤 1위',grid(left,right),'출처: <a href="https://tech.goorm.io/9oormthon-raid-spring-%EC%82%AC%EB%82%B4-%ED%95%B4%EC%BB%A4%ED%86%A4-%ED%9B%84%EA%B8%B0-%ED%91%B8%EB%A5%B4%EB%AF%B8%EB%A5%BC-%EB%A7%8C%EB%93%A0-%EB%84%A4-%EB%AA%85%EC%9D%98-%EA%B5%AC%EB%A5%B4/">구름 기술 블로그(설문·발표 자료)</a> · 팀 수상',links(10,['시연 및 기술 블로그'])+'　<a href="https://www.oreilly.com/radar/what-is-lean-ux/">Lean UX</a>')
#13 gps
left=case_parts('사업제안서 작성이 특정 시기에 몰리고 내용이 반복됐습니다.','과업 지시서부터 사업제안서와 발표 자료를 만드는 화면 구성.','<b>Vapor 디자인 시스템</b>으로 UX·UI를 설계하고 시제품과 시안을 대조·수정했습니다.',outcome('약 20시간','3인 팀의 시제품 개발 시간 · 해커톤 3위.'))+'<h3 class="evidence-detail">주요 기능 요약</h3>'+steps(['과업 지시서<br>업로드','정보 추출','목차 생성·편집','사업제안서 작성','발표 자료 제작'])
right='<h2>GPS 시제품 화면</h2>'+fig(11,1,'사업제안서 생성 화면','wide')
page(13,'goorm · 업무 자동화 · GPS',go,'3인 팀이 약 20시간 동안 사업제안서 생성 시제품을 개발했습니다','2024 · UX·UI 디자인 · 3인 팀 · 사내 해커톤 3위',grid(left,right),'출처: <a href="https://tech.goorm.io/%EA%B5%AC%EB%A6%84-%EC%82%AC%EB%82%B4-%ED%95%B4%EC%BB%A4%ED%86%A4-9oormthonraid-summer%EA%B0%80-%EC%9A%B0%EB%A6%AC%EC%97%90%EA%B2%8C-%EB%82%A8%EA%B8%B4-%EA%B2%83/">구름 공식 프로젝트 회고</a>',links(11,['프로토타입','Vapor GDS']))
#14 okky
left=section('기획 목적',body('개발자 커뮤니티 회원이 관심을 보이는 주제를 행사와 콘텐츠로 구성했습니다.'))+section('담당 업무',body('월간 세미나와 유료 OKKYCON을 기획·운영하고 뉴스레터·인터뷰·홍보물과 세션 영상을 제작했습니다.'))+section('제작 결과',outcome('14편','제작 세션 영상 · 수록 콘텐츠 사례 2021~2022'))+'<div class="okky-kpi"><div><b>700여 명</b><span>OKKYCON 2021 신청자</span></div><div><b>8명</b><span>초청 연사</span></div></div><p class="fine">팀 성과</p>'
okky_speakers=['한빛미디어 · 박태웅','네오위즈 · 홍영기','우아한형제들 · 박재성','SAP · 김영욱','라인플러스 · 김영재','번개장터 · 이동주','쏘카 · 김상우','당근마켓 · 정창훈']
right='<section class="okky-evidence"><h2>행사 및 콘텐츠 제작 자료</h2><div class="okky-main"><figure><img src="assets/okkycon2021-ticket.jpg" alt="2021 OKKYCON 공식 행사 배너"><figcaption>OKKYCON 2021 공식 행사 배너</figcaption></figure><figure><img src="assets/okky-newsletter-interview.jpg" alt="OKKY 뉴스레터 인터뷰"><figcaption>OKKY 뉴스레터 · 엔지니어 인터뷰</figcaption></figure></div><h2>주요 연사 및 실제 공개 세션</h2><div class="okky-speakers">'+''.join(f'<figure><img src="assets/okkycon2021-speaker-{i:02}.jpg" alt="{label} 세션"><figcaption>{label}</figcaption></figure>' for i,label in enumerate(okky_speakers,1))+'</div></section>'
page(14,'eBrain / OKKY · 개발자 커뮤니티','2020.10~2022.04 | 콘텐츠 에디터 (프리랜서)','OKKY 개발자 세미나·컨퍼런스 기획과 세션 영상 제작','개발자 커뮤니티 OKKY · 월간 세미나 및 OKKYCON 2021 「협업의 기술」',grid(left,right),'출처: <a href="https://okky.kr/articles/926634">OKKYCON 2021 공식 행사</a> · <a href="https://www.youtube.com/playlist?list=PLhSAACiXcoKL4Jupof50JNmQi7_VI1-ne">전체 세션 영상 재생목록</a> · 수록 사례 2021~2022',links(12,['OKKYCON 2021','OKKY']))
#15 Muse
left=section('기획 목적',body('대화나 글로 일기를 남기고 감정에 맞는 음악을 추천받는 앱을 기획했습니다.'))+section('PM 역할과 결정',body('하단 메뉴를 제외하고 <b>일기 작성과 음악 추천</b>의 이용 흐름에 집중했습니다. 팀 아이디어와 회의를 정리했습니다.'))+section('팀 결과',body('Google Gemini API Developer Competition에 출품하고 앱·서버 소스코드를 공개했습니다.'))+steps(['대화·글로<br>일기 작성','감정에 맞는<br>음악 추천','기록과 음악으로<br>하루 돌아보기'])
right='<div class="muse-evidence"><h2>실제 서비스 화면</h2>'+fig(13,1,'Muse Diary 기록 시작 화면과 일기 카드 보기','wide')+'</div>'
page(15,'SIDE PROJECT · MUSE DIARY','PM · 팀 프로젝트','일기 작성과 음악 추천에 집중한 앱 기능을 기획했습니다','2024 · AI 일기 및 감정 기반 음악 추천 앱 · Google Gemini API Developer Competition',grid(left,right),'출처: <a href="https://jyami.tistory.com/160">팀원 프로젝트 회고</a> · <a href="https://github.com/geminiApiDevKorea/diary_flutter">앱 소스코드</a> · <a href="https://github.com/geminiApiDevKorea/gem-api">서버 소스코드</a>',links(13,['프로젝트 회고','GitHub 소스코드']))
#16 two project summary
a='<div class="casecol"><h2>PROJECT 09 · 당근채찍</h2>'+section('서비스 개요',body('청년의 소비 습관을 개선하는 챌린지·가계부 앱'))+section('핵심 실행',body('개인 역할: 서비스 UI·UX 디자인'))+section('팀 성과',outcome('과학기술정보통신부 장관상','마이 핀테크 서비스 해커톤 대상 · 학생 부문 1위(2022).'))+'<div class="pair mini-pics">'+fig(14,1,'홈·챌린지 UI')+fig(14,2,'기간별 가계부 UI')+'</div>'+small('Behance 공개 이미지')+'</div>'
b='<div class="casecol"><h2>PROJECT 10 · merging (머징)</h2>'+section('서비스 개요',body('커밋과 커뮤니티로 개발자가 꾸준히 성장하도록 돕는 앱'))+section('핵심 실행',body('개인 역할: Apple Developer Academy @POSTECH 1기에서 iOS·Android·Web 기획·디자인 참여'))+section('팀 성과',outcome('App Store ‘오늘의 앱’ 선정','2022년 팀 프로젝트'))+'<div class="triple mini-pics">'+fig(14,3,'App Store 공개 이미지')+fig(14,4,'')+fig(14,5,'')+'</div></div>'
page(16,'SIDE PROJECTS · 당근채찍 / merging','2022 · 팀 프로젝트','과기정통부 장관상과 App Store ‘오늘의 앱’','핀테크 서비스 디자인, 개발자 커뮤니티 앱 기획·디자인',twocol(a,b),'팀 프로젝트 · UI/UX 기획 및 디자인',links(14,['당근채찍 디자인','App Store','선정 소식']),typ='summary')
#17 research LLM
left=section('연구 질문',body('AI에 더 구체적으로 요청하면 UX 조사 결과를 더 믿을 수 있을까?'))+section('검증 설계',outcome('108개 결과물','6개 설계·분석 과업 × 3개 모델 × 2개 요청 방식 × 3회 반복.')+steps(['같은 입력 자료','짧은 지시 / 구체적 지시','과업별 4개 기준<br>총 24개']))+section('사람 평가',body('실제 자료 P2 결과물 17개에서 선별한 30문장을 원문과 대조. 11/14 13시 기준 제출 46건 중 확인 문항 통과 25건.'))+'<div class="research-callout"><b>원자료 94명 → AI 답변 92명</b><p>수치가 원문과 다른 문장도 있었습니다. 이 오류를 틀렸다고 판단한 횟수는 25회 중 22회였습니다.</p></div>'+small('2026.11.14 중간 평가')
right='<h2>01 · LLM 예비 채점 평균</h2>'+chart_pair(bars_panel('사용성 테스트 근거 추적',[('짧은 지시',3.00,'3.00',SECONDARY),('구체적인 지시',4.67,'4.67',COBALT)],5,'0~5점'),bars_panel('설문 수치 정확성',[('짧은 지시',2.11,'2.11',SECONDARY),('구체적인 지시',2.22,'2.22',COBALT)],5,'0~5점'),'근거 추적 +1.67점 · 수치 정확성 +0.11점')+'<h2 class="evidence-detail">02 · 원자료를 보여줘도 놓친 AI 오류</h2>'+human_detection_chart()+small('선별 오류 문장별 판정 횟수')
page(17,'RESEARCH · 02','탐색 연구 · 2026.11.14 중간 평가','구체적인 지시로 근거 제시는 개선됐지만 수치는 별도 검증이 필요했습니다','대화형 LLM UX 조사 설계·분석 | 짧은 지시와 구체적인 지시 비교',grid(left,right),'출처: 소논문 · 연구 중간 평가',links(15,['소논문 공개본','장표 공개본'])+'　'+link(18,'사용성 테스트')+'　<a href="https://obssr.od.nih.gov/sites/g/files/mnhszr296/files/Design-Decisions-in-Research.pdf#page=3">NIH 연구 과정</a>',typ='data')
#18 research: usability test separated
research_left=section('연구 질문',body('주문 확인 화면에 도달한 사용자는 결제 예정 금액을 정확히 이해했을까?'))+section('실험 조건',body('Maze에서 쿠폰 직접 적용과 가격 인하 자동 반영 시안을 비교했습니다. 전체 기록 27건·동의 응답 25건. 2026.11.09 기준.'))+section('금액 문항 결과',table([['평가 항목','쿠폰 적용','자동 할인'],['금액 정답(116,100원)','7명 중 1명','6명 중 4명'],['최저가 ‘모르겠다’','7명 중 4명','6명 중 5명']],'data-table readable'))+section('실험 설계',body('금액 문항 응답자 7명·6명 기준. 고정 순서로 Figma 시안을 테스트하고 조건별 응답을 비교했습니다.'))
research_right='<h2>Figma에서 설계한 두 가지 결제 조건</h2><div class="ut-condition"><article><h3>쿠폰 직접 적용</h3><div class="ut-pair"><figure><img src="assets/ut-coupon-cart.png" alt="쿠폰 적용 전 장바구니"><figcaption>적용 전</figcaption></figure><figure><img src="assets/ut-coupon-applied.png" alt="쿠폰 적용 후 장바구니"><figcaption>적용 후</figcaption></figure></div></article><article><h3>가격 인하 자동 반영</h3><div class="ut-pair"><figure><img src="assets/ut-auto-cart.png" alt="자동 할인 장바구니"><figcaption>장바구니</figcaption></figure><figure><img src="assets/ut-auto-checkout.png" alt="자동 할인 주문 확인"><figcaption>주문 확인</figcaption></figure></div></article></div>'+small('Maze 사용성 테스트에 사용한 Figma 시안 · 결제 예정 금액 116,100원, 실제 결제 없음.')+small('2027.01.01 Maze 공개 리포트 열람 기준: 과업 응답 B-1 8건·B-2 7건, 보고 성공률 모두 100%. 왼쪽은 11/9 연구 집계이며 시점이 다릅니다.')
merged_ux='<article class="research-side"><div class="study-heading"><small>01 · 사용성 테스트</small><h2>화면에는 도달했지만 금액 이해는 달랐습니다</h2></div><p class="study-copy">쿠폰 직접 적용과 가격 인하 자동 반영을 고정 순서로 비교했습니다. 2026.11.09 전체 기록 27건·동의 25건.</p>'+research_right.split('<h2>Figma에서 설계한 두 가지 결제 조건</h2>')[1].split("+small")[0].split('<p class="fine">')[0].split('<small>')[0]+'<table class="data-table readable study-results"><thead><tr><th>금액 문항 (11/9 기준)</th><th>쿠폰 직접 적용</th><th>자동 할인</th></tr></thead><tbody><tr><td>금액 정답 (116,100원)</td><td>1 / 7명</td><td><strong>4 / 6명</strong></td></tr><tr><td>최저가 모르겠다</td><td>4 / 7명</td><td>5 / 6명</td></tr></tbody></table>'+small('Figma 시안(실제 결제 없음) · 11/9 Maze 화면 도달 100%(성공률 분모 미확인). 2027.01.01~02 별도 Maze 과업 집계: B-1 8건·B-2 7건, 화면 도달 100%. 소표본·고정 순서·비대응 비교로 인과 효과는 판단하지 않았습니다.')+'</article>'
page(18,'RESEARCH · UX 리서치와 AI 검증','2026.11 · 두 독립 연구','결제 UX 사용성 테스트와 AI 조사 결과 검증','탐색 연구 · 결제 화면 사용성 테스트 / LLM 조사 과업 평가','MERGED_RESEARCH_PLACEHOLDER','출처: <a href="https://hanyeonhee.github.io/ux-research-slides.pdf#page=21">사용성 연구 장표</a> · <a href="https://app.maze.co/report/KvfkdsII2nqYq6uxNviSpMeSyVD2GA4v/intro">Maze 리포트</a> · <a href="https://www.figma.com/file/Gvzmx4ckPjZy4m8HiLuLPe?node-id=246%3A2">Figma 시안</a> · <a href="https://hanyeonhee.github.io/ux-research-slides.pdf#page=22">사람 평가</a> · <a href="https://hanyeonhee.github.io/ux-research-paper.pdf">연구 보고서</a>',typ='data')

def ai_score_panel(label,short,long,delta):
    return f'<article class="ai-score"><div class="ai-score-label"><b>{label}</b><strong>+{delta}점</strong></div><div class="ai-score-row"><span>짧은 지시</span><div class="ai-track"><i style="width:{float(short)*20}%;background:#a7b9e9"></i></div><b>{short}</b></div><div class="ai-score-row"><span>구체적 지시</span><div class="ai-track"><i style="width:{float(long)*20}%;background:#2853c7"></i></div><b>{long}</b></div></article>'
def ai_error_row(name,found,total):
    return f'<div class="ai-error-row"><span>{name}</span><div class="ai-track"><i style="width:{100*found/total:.1f}%;background:#2853c7"></i></div><b>{found} / {total}회</b></div>'
ai_left=section('실험 1 · 자동 예비 채점',body('LLM에 UX 설계·분석 6개 과업 × 3개 모델 × 2개 요청 × 3회 반복(108개 결과물)을 생성하게 했습니다. 별도 LLM으로 24개 기준을 예비 채점했습니다.'))+'<h2>예비 채점 평균 · 5점 만점</h2>'+ai_score_panel('사용성 테스트 근거 추적','3.00','4.67','1.67')+ai_score_panel('설문 수치 정확성','2.11','2.22','0.11')+small('3개 모델·6개 과업의 예비 채점 결과.')
ai_right=section('실험 3 · 사람의 원자료 대조',body('실제 조사 자료로 만든 결과물 54개 중 구체적 지시 결과물 17개에서 30문장을 선별해 사람이 원문과 대조했습니다.'))+'<h2>오류 종류별 발견 횟수 / 전체 판정 횟수</h2><div class="ai-errors">'+''.join(ai_error_row(*x) for x in [('원문과 직접 대조되는 수치 오류',22,25),('근거 없는 추정',7,12),('맥락 오독',2,12),('집계 오류',5,16)])+'</div><div class="ai-example"><div><small>원자료</small><strong>94명</strong></div><span class="ai-example-arrow">→</span><div><small>AI 보고</small><strong>92명</strong></div><p>직접 비교할 수 있는 수치 오류 종류에 대한 총 25회 판정 중 22회가 오류를 발견했습니다. 판정 횟수 기준입니다.</p></div>'+small('11/14 13시 중간: 제출 46건 중 확인 문항 통과 25건.')
merged_ai='<article class="research-side"><div class="study-heading"><small>02 · AI 조사 결과 검증</small><h2>실험 1 · 제작 자료 기반 LLM 예비 채점</h2></div><p class="study-copy">6과업 × 3모델 × 2지시 × 3회 = 108개 결과물, 별도 LLM으로 24개 기준 예비 채점(5점 만점).</p><div class="study-score-grid">'+ai_score_panel('사용성 테스트 근거 추적','3.00','4.67','1.67')+ai_score_panel('설문 수치 정확성','2.11','2.22','0.11')+'</div><p class="study-copy study-human"><b>실험 3 · 실제 자료 재입력 및 사람 평가</b><br>54개 결과물 중 구체적 지시 결과물 17개·30문장을 선별해 원문과 대조했습니다.</p><p class="study-copy ai-denominator">오류 발견 횟수 / 해당 오류 문장에 대한 전체 판정 횟수</p><div class="ai-errors">'+''.join(ai_error_row(*x) for x in [('원문 수치 오류 발견(사람 판정)',22,25),('근거 없는 추정',7,12),('맥락 오독',2,12),('집계 오류',5,16)])+'</div><div class="study-ai-example"><b>원자료 94명 → AI 보고 92명</b><span>오류 문장에 대한 전체 판정 25회 중 22회 ‘틀림’ 선택</span></div>'+small('11/14 13시 중간 평가 · 제출 46건 중 확인 문항 통과 25건.')+'</article>'
P[-1]=P[-1].replace('MERGED_RESEARCH_PLACEHOLDER','<div class="research-merged">'+merged_ux+merged_ai+'</div>')

#19 Kakao channel: actual received messages supplied by user. Crop ad cards only.
left=section('고객 접점',body('오픈패스 카카오톡 채널로 컨퍼런스 얼리버드, 무료 세미나, 국비 과정 모집을 안내했습니다.'))
right=section('메시지 구성',body('행사·세미나는 신청 버튼, 과정 모집 캐러셀은 과정·세미나 소개 및 상세 안내 버튼을 구성했습니다.'))
rows=[('kakao-sent-1.jpg','9/18 · OPEN SQUARE','발송 1,716회 · 총 열람 906회 · 클릭 107회'),('kakao-sent-2.jpg','11/19 · Physical AI 세미나','발송 1,738회 · 총 열람 868회 · 클릭 92회'),('kakao-sent-3.jpg','12/15 · 포트폴리오 세미나','발송 1,722회 · 총 열람 745회 · 클릭 71회'),('kakao-sent-4.jpg','12/29 · 포트폴리오 과정','발송 1,718회 · 총 열람 748회 · 클릭 21회'),('kakao-sent-5.jpg','12/29 · 디자인시스템','발송 1,709회 · 총 열람 601회 · 클릭 51회')]
def sent_group(title,items,concise=False):
 if concise: items=[(name,label,desc.split(' · ')[-1]) for name,label,desc in items]
 def render_card(name,label,desc):
  front=f'<img src="assets/{name}" alt="{html.escape(label)}">'
  if name in ("kakao-sent-4.jpg","kakao-sent-5.jpg"):
   next_name=name.replace(".jpg","-next.jpg")
   photo=f'<div class="sent-photo carousel-photo">{front}<img class="carousel-next" src="assets/{next_name}" alt="실제 두 번째 카드 일부"></div>'
  else:
   photo=f'<div class="sent-photo">{front}</div>'
  return f'<figure>{photo}<figcaption><b>{html.escape(label)}</b><br>{html.escape(desc)}</figcaption></figure>'
 return '<div class="sent-group"><h2>'+title+'</h2><div class="sent-row">'+''.join(render_card(*item) for item in items)+'</div></div>'
content=grid(left,right)+'<div class="kakao-sent-gallery">'+sent_group('행사·세미나 단일 카드',rows[:3])+sent_group('과정 모집 캐러셀',rows[3:])+'</div>'+small('카카오톡 채널 메시지별 발송·총 열람·클릭 집계')
page(19,'DUOTONE / OPENPATH · 카카오톡 채널 운영','2026.09~12 · 실제 발송 광고','메시지 목적에 맞춰 카카오톡 광고를 구성·발송했습니다','오픈스퀘어·무료 세미나·국비 과정 모집 | 광고 메시지 사례',content,'출처: 오픈패스 채널 수신 화면 및 메시지 상세통계',link(5,'4 · Meta 광고 분석')+'　'+link(20,'6 · 채널 성과'),typ='data')
#20 Channel statistics: exact values from user-shared monthly and profile analytics.
def cohort_table():
 rows=[('7월',2,[100,100,100,100,100,100]),('8월',8,[100,100,100,87,87]),('9월',22,[100,100,95,90]),('10월',22,[100,100,95]),('11월',6,[83,66]),('12월',6,[100])]
 result='<table class="retention-table"><thead><tr><th>추가월</th><th>추가</th>'+''.join(f'<th>{i}개월차</th>' for i in range(6))+'</tr></thead><tbody>'
 for month,n,values in rows:
  result+=f'<tr><td>{month}</td><td>{n}명</td>'+''.join(f'<td style="background:{"#a7b9e9" if v==100 else "#d6e0f2" if v>=95 else "#d6e0f2" if v>=87 else "#e5ebf7" if v>=80 else "#f2f5fb"};color:#2853c7;font-weight:650">{v}%</td>' for v in values)+''.join('<td class="unavailable"></td>' for v in range(6-len(values)))+'</tr>'
 return result+'</tbody></table>'
def card_bars():
 rows=[('첫 카드',12,38),('후속 카드 2~6장',9,13)]
 cells=[]
 for label,p,d in rows:
  values=[]
  for j,v in enumerate((p,d)):
   col=['#a7b9e9','#3159d4'][j]
   values.append(f'<td><div class="click-cell"><div class="click-bar"><i style="width:{v/38*100:.1f}%;background:{col}"></i></div><b>{v}</b></div></td>')
  cells.append('<tr><th scope="row">'+label+'</th>'+''.join(values)+'</tr>')
 return '<table class="click-comparison"><thead><tr><th>카드 위치</th><th>포트폴리오</th><th>디자인시스템</th></tr></thead><tbody>'+''.join(cells)+'</tbody></table>'
channel_kpis='<h2 class="monthly-label">12월 채널 메시지 전체 집계</h2><div class="channel-kpis"><div><small>12월 발송</small><b>5,149회</b><span>메시지 3건</span></div><div class="primary"><small>총 열람</small><b>2,094회</b><span>12월 전체 집계</span></div><div><small>클릭</small><b>143회</b><span>채널 메시지 합계</span></div></div>'
left='<h2>12/29 두 과정 캐러셀의 카드별 클릭</h2><div class="two first-card-visual"><figure><div class="first-banner"><img src="assets/kakao-card-4-banner.jpg" alt="포트폴리오 첫 카드의 대표 이미지"></div><figcaption><b>포트폴리오</b> · 메시지 전체 클릭 21회</figcaption></figure><figure><div class="first-banner"><img src="assets/kakao-card-5-banner.jpg" alt="디자인시스템 첫 카드의 대표 이미지"></div><figcaption><b>디자인시스템</b> · 메시지 전체 클릭 51회</figcaption></figure></div>'+small('두 과정의 메시지 전체 클릭과 카드 위치별 클릭은 횟수 기준입니다.')+card_bars()
def channel_metric_cell(label,value,scale,fill):
 return f'<td><div class="channel-value"><span>{label}</span><b>{value:,}회</b></div><div class="click-bar"><i style="width:{value/scale*100:.2f}%;background:{fill}"></i></div></td>'
channel_totals='<table class="click-comparison channel-metrics-table"><thead><tr><th>집계 항목</th><th>첫 장</th><th>후속 카드</th></tr></thead><tbody><tr><th scope="row">카드 조회<br><small>0~1,600회</small></th>'+channel_metric_cell('첫 장',1536,1600,COBALT)+channel_metric_cell('두 번째 장',192,1600,SECONDARY)+'</tr><tr><th scope="row">카드 클릭<br><small>0~72회</small></th>'+channel_metric_cell('첫 장',50,72,COBALT)+channel_metric_cell('2~6장',22,72,SECONDARY)+'</tr></tbody></table>'
right='<h2>카드 조회와 클릭의 차이</h2>'+channel_totals+small('12/29 두 과정 캐러셀 합산')+'<div class="channel-insight"><small>분석 결과</small><b>첫 카드 클릭 50회 / 전체 72회</b><p>첫 장 조회 1,536회, 두 번째 장 192회로 87.5% 줄었습니다. 첫 카드에 노출과 클릭이 집중됐습니다.</p></div>'+small('12월 총열람 2,094회·클릭 143회는 채널 메시지 3건 전체 집계입니다.')

merged_channel='<div class="channel-merged">'+channel_kpis+'<p class="channel-role"><b>수행 내용</b> · 고객 특성에 맞춰 <b>컨퍼런스 얼리버드 · 단기 세미나 신청 · 중장기 교육 과정 상세 안내</b>로 메시지와 버튼을 구성했습니다.</p><div class="channel-creatives">'+sent_group('행사·세미나 단일 카드',rows[:3],True)+sent_group('과정 모집 캐러셀',rows[3:],True)+'</div><div class="channel-bottom"><section><h2>12/29 과정별 카드 클릭</h2>'+card_bars()+'</section><section><h2>카드 조회와 클릭</h2>'+channel_totals+'</section><section class="channel-insight"><small>분석 결과 · 12/29 두 캐러셀</small><b>첫 카드 클릭 <span class="insight-marker">69.4%</span> (50 / 72회)</b><p>첫 장 조회 1,536회, 두 번째 장 192회(-87.5%). 조회와 클릭 모두 첫 카드에 집중됐습니다.</p></section></div></div>'
page(19,'DUOTONE / OPENPATH · 카카오톡 채널 운영','2026.09~12 · 카카오톡 채널 관리자','상품별 고객 특성에 맞춰 메시지를 설계하고 반응을 비교했습니다','컨퍼런스·중장기 교육·일회성 세미나 | 12/29 두 캐러셀 첫 카드 클릭 비중 69.4%',merged_channel,'출처: 오픈패스 채널 수신 화면 및 카카오톡 채널 관리자 상세통계',typ='data')
P[-2]=P[-1]

# 21 goorm public/partner business and product demonstrations
edu_cases=[
('2022.12 · 사업 개시','디지털새싹','swcamp.jpg','초·중·고 SW·AI 교육 운영','교사 및 한국과학창의재단과 협업해 교육사업을 운영하고, 교사용 콘텐츠 해설 가이드를 제작했습니다.','구름 캠프 공식 모집 자료','https://blog.goorm.io/swcamp/'),
('2023.08 · 제휴 과정 출시','goormEDU ROUTE','route.jpg','플랫폼 운영·ROUTE 홍보 상품 기획','온라인 강의 기획·검수를 담당하고, 유데미·인프런 등 여러 강좌를 묶어 수강하는 ROUTE의 홍보 상품을 기획했습니다.','유데미·인프런 연계 과정','https://blog.goorm.io/udemyinflearnroute/'),
('2024.09 · 박람회 시연','AI 디지털교과서','aidt-demo-2024.jpg','사업 제안·영문 번역·국내 제품 시연','사업 제안에 참여하고 Bett UK 시연용 프로토타입을 영문 번역했습니다. 에듀테크 코리아 페어에서 제품을 시연하고 해외 관람객에게 영어로 설명했습니다. Arcade로 시연 가이드를 제작했습니다.','에듀테크 코리아 페어 현장','https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/169540/view?mno=&pageIndex=249'),
('2024.11 · 박람회 시연','SW 동행 프로젝트','sw-donghaeng-demo-2024.jpg','청소년 SW·AI 교육 플랫폼 시연','대한민국 SW교육 페스티벌 구름 부스에서 SW 동행 프로젝트의 교육 플랫폼을 시연했습니다.','대한민국 SW교육 페스티벌 현장','https://www.software.kr/festival/www/2024/board/intro.do')]
edu_cards='<div class="edu-cases">'+''.join(f'<article><figure><div class="edu-image"><img src="assets/{img}" alt="{title}"></div><figcaption>{caption}</figcaption></figure><div class="edu-content"><div class="edu-heading"><small>{n}</small><h2>{title}</h2></div><h3>{role}</h3><p>{desc}</p></div></article>' for n,title,img,role,desc,caption,link in edu_cases)+'</div>'
page(21,'goorm · 공공·제휴 사업과 AI 플랫폼',go,'공공 교육사업 운영·제휴 과정 홍보·제품 시연을 담당했습니다','초·중·고 SW·AI 교육 · AI 디지털교과서 · 온라인 강의 플랫폼',edu_cards,'출처: '+ ' · '.join(f'<a href="{v[6]}">{lbl}</a>' for v,lbl in zip(edu_cases,['디지털새싹 공식 모집','ROUTE 제휴 과정','에듀테크 코리아 페어','SW교육 페스티벌']))+' · 현장 사진',typ='data')
page(22,'DUOTONE / OPENPATH · UX/UI 국비 과정','2026.12.03~15 및 12/16','광고 클릭과 지원 행동을 분리해 소재 반응을 비교했습니다','초기 모집 이미지 광고 · 세미나 홍보 소재(별도 기간·대상)',creative_cases,'출처: GA4·Meta Ads 광고 소재 성과 리포트',typ='data')
page(23,'RESEARCH 02 · AI 조사 결과 검증','탐색 연구 · 2026.11.14 중간 평가','구체적인 지시에서 근거 추적 점수는 높아졌지만 수치 정확성 차이는 작았습니다','UX 조사 과업 수행 평가 · AI 예비 채점과 사람 평가(별도 실험)',grid(ai_left,ai_right,'data'),'출처: <a href="https://hanyeonhee.github.io/ux-research-slides.pdf#page=22">사람 평가 원자료</a> · <a href="https://hanyeonhee.github.io/ux-research-paper.pdf">연구 보고서</a>',typ='data')
assert len(P)==23
P=[P[k-1] for k in ORDER]
P[0]=P[0].replace("<header>",'<svg class="cover-art" viewBox="0 0 103.5 553.5" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="핵심 역량별 페이지 인덱스"><path d="M103.2 0V553.5" stroke="#e0e7f0" stroke-width=".65"/><text x="8" y="32" font-family="Pretendard,sans-serif" font-size="18.5" font-weight="700" fill="#2853c7">Portfolio</text><text x="8" y="57" font-family="Pretendard,sans-serif" font-size="20.5" font-weight="700" fill="#2853c7">2027</text><text x="8" y="153" font-family="Pretendard,sans-serif" font-size="9.4" font-weight="700" fill="#2853c7">CORE EXPERTISE</text><a href="#page-10" aria-label="교육 상품 기획, P 10"><path d="M0 176L6 170H99V200H0Z" fill="#f2f6fd"/><path d="M0 176H6V170Z" fill="#dce7fa"/><text x="8" y="188.8" font-family="Pretendard,sans-serif" font-weight="650" font-size="8.6" fill="#2853c7">교육 상품 기획</text><text x="92" y="188.8" font-family="Pretendard,sans-serif" font-size="7.8" font-weight="600" fill="#63789d" text-anchor="end">P 10</text></a><a href="#page-03" aria-label="플랫폼 기획, P 02"><path d="M0 219L6 213H99V243H0Z" fill="#f2f6fd"/><path d="M0 219H6V213Z" fill="#dce7fa"/><text x="8" y="231.8" font-family="Pretendard,sans-serif" font-weight="650" font-size="8.6" fill="#2853c7">플랫폼 기획</text><text x="92" y="231.8" font-family="Pretendard,sans-serif" font-size="7.8" font-weight="600" fill="#63789d" text-anchor="end">P 02</text></a><a href="#page-07" aria-label="사업 기획·운영, P 08"><path d="M0 262L6 256H99V286H0Z" fill="#f2f6fd"/><path d="M0 262H6V256Z" fill="#dce7fa"/><text x="8" y="274.8" font-family="Pretendard,sans-serif" font-weight="650" font-size="8.6" fill="#2853c7">사업 기획·운영</text><text x="92" y="274.8" font-family="Pretendard,sans-serif" font-size="7.8" font-weight="600" fill="#63789d" text-anchor="end">P 08</text></a><a href="#page-06" aria-label="고객 데이터 분석, P 04"><path d="M0 305L6 299H99V329H0Z" fill="#f2f6fd"/><path d="M0 305H6V299Z" fill="#dce7fa"/><text x="8" y="317.8" font-family="Pretendard,sans-serif" font-weight="650" font-size="8.6" fill="#2853c7">고객 데이터 분석</text><text x="92" y="317.8" font-family="Pretendard,sans-serif" font-size="7.8" font-weight="600" fill="#63789d" text-anchor="end">P 04</text></a><a href="#page-18" aria-label="UX 리서치, P 14"><path d="M0 348L6 342H99V372H0Z" fill="#f2f6fd"/><path d="M0 348H6V342Z" fill="#dce7fa"/><text x="8" y="360.8" font-family="Pretendard,sans-serif" font-weight="650" font-size="8.6" fill="#2853c7">UX 리서치</text><text x="92" y="360.8" font-family="Pretendard,sans-serif" font-size="7.8" font-weight="600" fill="#63789d" text-anchor="end">P 14</text></a><a href="#page-14" aria-label="커뮤니티 운영, P 15"><path d="M0 391L6 385H99V415H0Z" fill="#f2f6fd"/><path d="M0 391H6V385Z" fill="#dce7fa"/><text x="8" y="403.8" font-family="Pretendard,sans-serif" font-weight="650" font-size="8.6" fill="#2853c7">커뮤니티 운영</text><text x="92" y="403.8" font-family="Pretendard,sans-serif" font-size="7.8" font-weight="600" fill="#63789d" text-anchor="end">P 15</text></a></svg>'+"<header>",1)
assert len(P)==len(ORDER)
css='''@font-face{font-family:Pretendard;src:url(assets/Pretendard-Regular.ttf) format("truetype");font-weight:400;font-display:block}
:root{--blue:#3159d4;--ink:#253248;--text:#253248;--muted:#55606b;--line:#d6e0f2;--soft:#f2f5fb}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#e5ebf7;color:var(--ink);font:16px/1.45 Pretendard,"Noto Sans KR",sans-serif;word-break:keep-all} main{margin:0 auto;padding:16px 0}
.sheet{width:1280px;height:720px;margin:0 auto 20px;background:white;padding:37px 54px 52px;position:relative;overflow:hidden;break-after:page}
.sheet:last-child{break-after:auto}header{display:flex;justify-content:space-between;align-items:center;color:var(--blue);font-weight:700;letter-spacing:.05em;font-size:14px}
header span+span{color:var(--muted);font-weight:400;letter-spacing:0}
h1,h2,h3,p,figure{margin:0}h1{font-size:34px;letter-spacing:-.045em;line-height:1.20;margin:16px 0 4px;font-weight:800}h2{font-size:21px;letter-spacing:-.025em;line-height:1.3;margin:0 0 7px}h3{font-size:14px;letter-spacing:.015em;color:var(--blue);font-weight:750;margin:0 0 4px}
.sub{font-size:16px;color:var(--muted);margin-bottom:17px}.content{min-width:0}.grid{display:grid;grid-template-columns:minmax(0,445px) minmax(0,1fr);column-gap:36px;align-items:start}
.grid.data{grid-template-columns:minmax(0,310px) minmax(0,1fr)}.grid>div,.two>div{min-width:0}.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}.part{margin-bottom:13px}.part p{margin-bottom:4px;color:var(--text)}.fine{font-size:13px;line-height:1.40;color:var(--muted);margin:6px 0}
.soft{background:var(--soft);border-left:3px solid var(--blue);padding:14px 17px;margin-top:12px}.soft .part:last-child{margin-bottom:0}.metrics{display:flex;align-items:center;gap:24px;margin-top:5px}.metrics>div{flex:1}.metrics .arrow{flex:0;color:var(--blue)}.metrics b,.metric{color:var(--blue);font-size:35px;line-height:1.14;letter-spacing:-.04em;font-weight:800;display:block}.metrics span,.outcome p{font-size:14px;color:var(--text);display:block;margin-top:4px}.metrics.line b{font-size:29px}.metric{font-size:34px}.outcome{padding:9px 0 7px;border-top:1px solid var(--line)}.outcome + .outcome{margin-top:9px}
img{display:block;max-width:100%;width:100%;height:auto;object-fit:contain}figure{margin-top:10px}figure img{max-height:365px}figcaption{color:var(--muted);font-size:12px;line-height:1.3;margin-top:5px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px}.triple{display:grid;grid-template-columns:repeat(3,1fr);gap:13px}.thumbs figure img{height:105px;object-fit:contain;object-position:left center}.posters figure img{height:390px}#page-03 .forecast img{height:260px}#page-03 .part{margin-bottom:6px}#page-03 .thumbs img{height:110px}#page-03 .soft{padding:11px 14px;margin-top:8px}#page-03 .metrics.line b{font-size:25px}#page-03 .metrics b{font-size:31px}#page-03 figure{margin-top:6px}.wide img{height:355px}.graph img{width:auto;height:470px;max-height:470px;margin:0 auto}.graph figcaption{text-align:center}.phones figure img{height:365px}.mini-pics figure img{height:180px}.casecol{padding:12px 0 0;border-top:1px solid var(--line)}.casecol .outcome .metric{font-size:26px}.casecol .part{margin-bottom:8px}.casecol .mini-pics{margin-top:0}.casecol .mini-pics figure{margin-top:0}
.steps{display:flex;gap:7px;margin:12px 0}.steps>div{flex:1;background:#f2f5fb;border-bottom:1px solid #a7b9e9;padding:8px;line-height:1.3;font-size:13px}.steps small{display:block;color:var(--blue);font-size:10px;font-weight:700;margin-bottom:2px}
table{border-collapse:collapse;width:100%;font-size:14px;margin:7px 0 10px;line-height:1.38}td,th{padding:7px 5px;border-bottom:1px solid var(--line);text-align:right}td:first-child,th:first-child{text-align:left}th{color:var(--muted);font-weight:600}strong,b{font-weight:750}table strong{color:var(--blue)}.data-table{font-size:19px;margin:12px 0 14px}.data-table td,.data-table th{padding:12px 9px}.data-table.big{font-size:23px}.data-table.big td,.data-table.big th{padding:18px 12px}.profilecol>h2{color:var(--blue);border-bottom:1px solid var(--blue);padding-bottom:10px}.profilecol h3{font-size:20px;color:var(--ink);margin-top:27px}.profilecol p{font-size:16px}.profilecol p.fine{font-size:14px}#page-02 .profilecol h3{margin-top:15px}#page-02 .profilecol p{line-height:1.35}#page-02 .profilecol p.fine{margin:3px 0}.profile-evidence{margin-top:24px;border-top:1px solid var(--line);padding-top:11px}.profile-evidence>h2{font-size:18px;margin-bottom:11px}.pillars{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.pillars>div{border-top:2px solid var(--blue);padding-top:8px}.pillars h3{font-size:14px}.pillars p{font-size:14px;line-height:1.4;color:var(--text);margin:4px 0 7px}.pillars b{display:block;font-size:17px;color:var(--ink);line-height:1.3;letter-spacing:-.02em}.pillars small{font-size:12px;color:var(--muted);display:block;margin-top:4px;line-height:1.45}.pillars p{min-height:2.8em}
footer{position:absolute;bottom:19px;left:54px;right:54px;display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:16px;color:var(--muted);font-size:11px;line-height:1.30}.refs{text-align:right}a{color:var(--blue);text-decoration:underline;text-decoration-thickness:.7px;text-underline-offset:2px}a:focus{outline:2px solid var(--blue)}.cover{background:#f2f5fb}.cover-inner{margin:100px 0 0 22px}.cover-inner h1{font-size:66px;line-height:1.02;margin-bottom:40px}.cover-inner h1 span{color:var(--blue)}.cover-inner h2{font-size:31px}.cover-inner p{font-size:18px;margin-bottom:18px}
@page{size:960pt 540pt;margin:0}@media print{html,body{background:white}main{padding:0}.sheet{margin:0;print-color-adjust:exact;-webkit-print-color-adjust:exact}}
@media screen and (max-width:1279px){main{width:100%;overflow-x:auto}.sheet{margin:0 0 20px}}

/* Standard 16:9 canvas with a separate, static left journey map. Main content width remains unchanged. */
.sheet{width:1440px;height:810px;padding:42px 134px 52px}.sheet.has-rail{padding-left:212px;padding-right:56px}
.sheet#page-01{padding-left:186px;padding-right:134px;background:linear-gradient(to right,#fff 0,#fff 170px,#f6f9ff 170px,#f6f9ff 100%)}.sheet#page-01 footer{left:186px;right:134px}.sheet:not(.has-rail) footer{left:134px;right:134px}.has-rail footer{left:212px;right:56px;bottom:24px}.sheet:not(.has-rail) footer{bottom:24px}
.journey-rail{position:absolute;left:32px;top:42px;bottom:30px;width:154px;border-right:1px solid var(--line);padding-right:16px;display:flex;flex-direction:column;color:var(--ink)}
.rail-code{font-size:13px;letter-spacing:-.02em;font-weight:800;color:var(--blue);line-height:1.1}.rail-action{font-size:20px;letter-spacing:-.03em;font-weight:700;margin-top:8px;line-height:1.10}.rail-label{font-size:13px;line-height:1.45;color:var(--text);font-weight:500;margin:8px 0 4px;word-break:keep-all}.action-nav{display:flex;gap:3px;margin-top:10px}.action-nav a{display:flex;justify-content:center;align-items:center;width:19px;height:19px;border:1px solid #d6e0f2;border-radius:50%;text-decoration:none;color:#6d7b8d;font-size:12px;line-height:1}.action-nav a.sel{background:#3159d4;border-color:#3159d4;color:#fff;font-weight:700}
.rail-divider{height:1px;background:var(--line);margin:21px 0 15px}.journey-title{font-size:11px;font-weight:700;color:var(--muted);letter-spacing:.025em}.journey-caption{font-size:11px;color:var(--muted);margin:4px 0 14px;line-height:1.3}.journey-list{display:block}.funnel-graphic,.process-graphic{display:block;width:100%;height:auto;overflow:visible;font-family:Pretendard,"Noto Sans KR",sans-serif;letter-spacing:0}.journey-stage{padding:7px 9px;background:#f2f5fb;border-left:2px solid transparent;min-height:49px;border-radius:2px;color:#667180}.journey-stage b{display:block;font-size:14px;line-height:1.1}.journey-stage small{display:block;font-size:10px;line-height:1.15;margin-top:3px}.journey-stage.on{background:#f2f5fb;border-left-color:var(--blue);color:#2853c7}.journey-stage.on b{font-weight:800}.journey-stage.on small{color:#2853c7}.outside{font-size:11px;font-weight:650;color:#435168;border-bottom:1px solid var(--line);padding:5px 0;margin-top:12px}.journey-note{font-size:12px;line-height:1.55;margin-top:17px;color:var(--text);font-weight:500}.journey-legend{font-size:10.5px;line-height:1.55;color:var(--muted);margin-top:auto;padding-top:10px}.legend-dot{display:inline-block;width:6px;height:6px;background:#2853c7;border-radius:50%;margin-right:5px;vertical-align:1px}.sheet .part h3{letter-spacing:-.005em}.wide img{height:400px;max-height:400px}.graph img{height:525px;max-height:525px}.posters figure img{height:445px;max-height:445px}.phones figure img{height:420px;max-height:420px}.mini-pics figure img{height:210px;max-height:210px}#page-03 .forecast img{height:320px;max-height:320px}#page-03 .thumbs img{height:125px}

.ads-row{display:grid;grid-template-columns:1fr 1fr;gap:13px;margin:5px 0 10px}.ads-row figure{margin:0;min-width:0}.ads-row figure img{height:158px;max-height:158px;width:auto;max-width:100%;object-fit:contain;object-position:left center}.ads-row figcaption{font-size:11.5px!important;line-height:1.35!important}.ads-row figcaption b{font-size:12px;color:#435168}
 #page-05 .research-callout{margin-top:10px;padding:10px 14px}
.ads-four{grid-template-columns:repeat(4,minmax(0,1fr));gap:11px}.ads-four figure img{height:130px;max-height:130px}.ads-four figcaption{font-size:11.5px!important}.ads-four figcaption b{font-size:12.5px}.creative-gallery{border-top:1px solid #d6e0f2;margin-top:6px}.creative-gallery .evidence-detail{margin-top:8px!important;margin-bottom:5px}.gallery-four{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin:0 0 4px}.gallery-four figure{display:grid;grid-template-columns:132px minmax(0,1fr);gap:12px;align-items:center}.gallery-four figure img{box-sizing:border-box;width:132px;height:140.34px;max-width:132px;max-height:140.34px;object-fit:contain;object-position:center;background:#fff;border:0;border-radius:4px}.gallery-four figcaption{margin:0!important;align-self:center;line-height:1.55!important}.gallery-four figcaption b{display:block;min-height:17px;margin-bottom:3px;line-height:1.3}.gallery-four figcaption br{display:none}.gallery-four .ad-detail{display:block;font-size:12px;line-height:1.55;white-space:nowrap}.gallery-four figcaption b{font-size:13px;margin-bottom:7px}.creative-gallery p.fine{margin:2px 0!important;font-size:11.5px!important}
.grid.compact-creative{grid-template-columns:minmax(0,445px) minmax(0,1fr);column-gap:36px}.compact-creative .part{margin-bottom:6px!important}.compact-creative .chart-pair{margin-top:5px}.compact-creative .chart-panel svg{max-height:150px}.compact-creative .data-table.compact td,.compact-creative .data-table.compact th{padding:6px 5px!important}.compact-creative .evidence-detail{margin-top:8px!important}.compact-creative .chart-caption{margin:3px 0 7px!important}
 #page-06 .chart-panel svg{max-height:145px}#page-06 .chart-pair{margin-top:6px!important;margin-bottom:2px!important}#page-06 .data-table.compact th,#page-06 .data-table.compact td{padding:5px 6px!important}#page-06 .chart-caption{margin:3px 0 7px!important}#page-06 .evidence-detail{margin-top:9px!important}
 #page-19 .grid .part{margin-bottom:9px}.kakao-sent-gallery{display:grid;grid-template-columns:3fr 2fr;gap:22px;margin-top:9px;align-items:start}.sent-group h2{font-size:17px;margin:0 0 9px;color:#253248}.sent-row{display:flex;gap:12px;align-items:start}.sent-row figure{flex:1;min-width:0;margin:0}.sent-photo{height:245px;display:flex;justify-content:center;align-items:center}.sent-photo img{display:block;object-fit:contain;object-position:center;width:auto;height:auto;max-width:100%;max-height:245px;border-radius:0;clip-path:none}.sent-group:last-child .sent-photo{height:323px}.sent-group:last-child .sent-photo img{max-height:323px;border-radius:0;clip-path:none}.kakao-sent-gallery figcaption{font-size:13px;line-height:1.4;margin-top:10px}.kakao-sent-gallery figcaption b{font-size:13px;color:#253248}.kakao-sent-gallery + .fine{margin-top:10px!important}
 #page-20 .grid .part{margin-bottom:12px}.retention-table{font-size:13px;line-height:1.3;margin:12px 0 8px;border-collapse:separate;border-spacing:2px}.retention-table th,.retention-table td{padding:9px 5px;text-align:center;border:0;white-space:nowrap}.retention-table th{background:#f2f5fb}.retention-table td.unavailable{background:#f2f5fb;color:#a7b9e9}.retention-table td:first-child,.retention-table td:nth-child(2){background:#f2f5fb;color:#435168}.retention-table+ .fine{margin-bottom:18px!important}
 /* One editorial hierarchy for the full-project and analytical page families. */
.grid.data,.grid.case{grid-template-columns:minmax(0,445px) minmax(0,1fr);column-gap:36px}.sheet.has-rail h1{font-size:32px;line-height:1.20;letter-spacing:-.04em;margin-top:16px;margin-bottom:5px}.sheet.has-rail .sub{font-size:16px;line-height:1.4;margin-bottom:20px}.sheet.has-rail header{font-size:13px;letter-spacing:.035em}.sheet.has-rail header span+span{font-size:12px}.sheet .part{margin-bottom:15px}.sheet .part h3{font-size:14px;line-height:1.3;color:#435168;font-weight:700;letter-spacing:0;margin-bottom:5px}.sheet .part.execution h3{color:var(--blue)}.sheet .part p{font-size:16px;line-height:1.5;color:#253248}.sheet h2{font-size:20px;line-height:1.35;letter-spacing:-.025em}.sheet figcaption,.chart-caption{font-size:12px;line-height:1.45;color:#63738b}.sheet p.fine{font-size:12.5px;line-height:1.45;color:#63738b}.sheet footer{font-size:11px;line-height:1.35}.sheet .metrics b,.sheet .metric{font-size:32px;line-height:1.15;font-weight:750}.sheet .outcome p,.sheet .metrics span{font-size:14px}.sheet .steps small{color:#2853c7}.sheet .steps>div{border-bottom:1px solid #d6e0f2;background:#f2f5fb;font-size:13px}.sheet .data-table.compact{font-size:14px;line-height:1.3;margin:8px 0 14px}.sheet .data-table.compact td,.sheet .data-table.compact th{padding:9px 6px}.sheet .data-table.compact th{background:#f2f5fb}.sheet .data-table.compact td:first-child,.sheet .data-table.compact th:first-child{white-space:normal}.chart-pair{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin:15px 0 4px;align-items:start}.chart-panel{min-width:0}.evidence-svg{display:block;width:100%;height:auto;font-family:Pretendard,"Noto Sans KR",sans-serif}.chart-caption{margin:6px 0 14px}.evidence-detail{margin-top:16px!important;font-size:17px!important;color:#253248}.vector-figure{margin-top:6px}.research-callout{border-left:2px solid var(--blue);background:#f2f5fb;padding:14px 16px;margin-top:22px;font-size:16px;color:#435168}.research-callout p{font-size:14px;margin-top:6px;line-height:1.4;color:#435168}.count-diagram{margin:5px 0 0}.sheet #page-07 .thumbs figure img,#page-07 .thumbs figure img{height:145px;max-height:145px}#page-03 .part{margin-bottom:9px}#page-06 .part{margin-bottom:11px}#page-06 .part p{font-size:15.5px}#page-18 .part{margin-bottom:10px}#page-18 .part p{font-size:15.5px}#page-18 .count-diagram svg{max-height:134px}#page-04 .graph img{width:100%;height:505px;max-height:505px;object-fit:contain}.sheet .profilecol h3{font-size:19px}.sheet .pillars h3{font-size:14px;color:var(--blue)}
@page{size:1080pt 607.5pt;margin:0}@media screen and (max-width:1439px){main{width:100%;overflow-x:auto}.sheet{margin:0 0 20px}}
#page-04 .graph img{height:auto!important;max-height:none!important;width:100%!important;clip-path:none;margin-top:0;margin-bottom:0}.sheet.has-rail h1{letter-spacing:-.018em}.funnel-graphic text,.process-graphic text{letter-spacing:.16px}.rail-label,.journey-note{letter-spacing:.05px}.sent-row figcaption{font-size:11.9px!important;letter-spacing:0}.first-card-visual figure{margin:2px 0 12px}.first-card-visual .first-banner{width:190px;height:142px;overflow:hidden;margin:auto;border-radius:10px}.first-card-visual img{height:auto;width:190px;max-height:none;object-fit:contain;clip-path:none}.first-card-visual figcaption{text-align:center}.product-evolution{display:grid;grid-template-columns:1fr 1fr;gap:14px}.product-evolution figure{margin:0}.product-evolution img{height:175px;object-fit:contain;background:#f2f5fb;border:1px solid #e5ebf7}.product-evolution figcaption{font-size:12px}.curriculum-visual{height:175px;background:#f2f5fb;border:1px solid #e5ebf7;display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:11px}.curriculum-visual b{grid-column:span 2;font-size:14px;color:#3159d4}.curriculum-visual div{background:white;border-left:2px solid #3159d4;display:flex;align-items:center;padding:6px;font-size:13px;color:#435168}#page-20 .retention-table th,#page-20 .retention-table td{padding:6px 4px}#page-20 .grid .part{margin-bottom:9px}#page-20 .first-card-visual figure{margin-bottom:4px}.action-nav a{width:18px;height:18px;font-size:11px}
.channel-kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:0 0 24px;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:13px 0 12px}.channel-kpis>div{border-right:1px solid var(--line);padding:0 15px 0 6px;display:grid;grid-template-columns:1fr auto;align-items:end}.channel-kpis>div:last-child{border:0}.channel-kpis small{font-size:13px;font-weight:700;color:#435168;grid-column:span 2}.channel-kpis b{font-size:30px;line-height:1.2;letter-spacing:-.02em;color:#435168}.channel-kpis .primary b{color:var(--blue)}.channel-kpis span{font-size:12px;color:#63738b;align-self:center}.grid.channel-layout{grid-template-columns:minmax(0,530px) minmax(0,1fr);gap:33px}.channel-layout .first-card-visual{gap:16px;margin:4px 0 11px}.channel-layout .first-card-visual .first-banner{width:180px;height:135px}.channel-layout .first-card-visual img{width:180px;height:auto}.channel-layout .first-card-visual figcaption{text-align:center;margin-top:5px}.channel-layout svg{max-height:126px}.channel-layout .retention-table{font-size:12px;margin:8px 0 4px}.channel-layout .retention-table th,.channel-layout .retention-table td{padding:8px 3px!important}.channel-insight{background:#f2f5fb;border-left:2px solid var(--blue);padding:10px 13px;margin-top:8px;color:#435168;font-size:15px}.channel-insight p{font-size:13px;line-height:1.45;margin-top:4px}.channel-audience{margin-top:15px;padding:13px 0;border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.channel-audience h2{grid-column:span 3;margin:0}.channel-audience div{display:flex;flex-direction:column;gap:3px}.channel-audience b{font-size:22px;color:#3159d4}.channel-audience span{font-size:12px;color:#435168}

.grid.migration-layout{grid-template-columns:minmax(0,425px) minmax(0,1fr);gap:36px}.migration-compare{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:13px 0 18px}.migration-compare figure{margin:0!important;min-width:0}.migration-box{height:248px;background:#f2f5fb;border:1px solid #d6e0f2;padding:8px;display:flex;align-items:center;justify-content:center}.migration-box img{width:100%;height:100%;max-height:none;object-fit:contain}.migration-compare figcaption{font-size:13px;color:#435168;margin-top:8px;text-align:left}.migration-compare figcaption b{letter-spacing:.02em;color:#3159d4}.migration-path{display:flex;align-items:center;gap:10px;padding:12px 0;border-top:1px solid var(--line)}.migration-path span{flex:1;background:#f2f5fb;padding:12px 10px;color:#435168;font-size:15px;text-align:center;font-weight:700}.migration-path b{color:#3159d4;font-size:22px}.migration-result{background:#f2f5fb;border-left:2px solid var(--blue);padding:12px 15px;margin-top:9px;color:#435168}.migration-result p{font-size:14px;line-height:1.45;margin-top:4px}.launch-results{gap:16px}.launch-results b{font-size:26px!important}

.evolution-flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:15px;margin:22px 0 17px}.evolution-flow article{min-width:0;padding:14px 12px;border-top:2px solid #3159d4;background:#f2f5fb}.evo-top small{display:block;color:#3159d4;font-weight:700;font-size:12px;letter-spacing:.04em}.evo-top h2{font-size:18px;margin:5px 0 12px;letter-spacing:-.01em;white-space:nowrap}.evo-img{height:265px;display:flex;align-items:center;justify-content:center;background:white;padding:7px;border:1px solid #d6e0f2}.evo-img img{height:100%;width:100%;object-fit:contain}.evolution-flow h3{margin:13px 0 5px;font-size:14px;color:#3159d4}.evolution-flow p{font-size:14px;line-height:1.45;color:#253248}.evo-summary{border-left:3px solid #3159d4;background:#f2f5fb;padding:12px 16px;display:flex;gap:14px;align-items:center;color:#435168}.evo-summary b{white-space:nowrap}.evo-summary span{font-size:15px}

.project-links{font-size:13px;color:#63738b;text-align:right;margin:8px 0 0}.project-links a,.okky-evidence a,.okky-kpi+p a{color:#3159d4;text-decoration:underline;text-underline-offset:2px}.okky-evidence{min-width:0}.okky-main{display:grid;grid-template-columns:2.25fr 1fr;gap:12px;align-items:stretch;margin-bottom:12px}.okky-main figure{margin:0;background:#f2f5fb;border:1px solid #d6e0f2;padding:7px;min-width:0}.okky-main img{height:158px;max-height:158px;object-fit:contain;background:#fff}.okky-main figcaption{font-size:11px;line-height:1.25}.okky-evidence h2{font-size:17px!important;margin:9px 0 7px}.okky-speakers{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.okky-speakers figure{margin:0;min-width:0;background:#f2f5fb;border:1px solid #d6e0f2;padding:5px}.okky-speakers img{width:100%;height:auto;aspect-ratio:16/9;object-fit:contain;background:#fff}.okky-speakers figcaption{font-size:10.5px!important;line-height:1.25;margin-top:5px;color:#435168;white-space:nowrap}.okky-playlist{text-align:right;margin-top:7px}.okky-kpi{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}.okky-kpi>div{padding:10px;background:#f2f5fb;border-top:2px solid #3159d4}.okky-kpi b{display:block;font-size:23px;color:#3159d4}.okky-kpi span{display:block;font-size:12px;color:#435168}.mentor-strip{display:grid;grid-template-columns:1fr 1.55fr 1.55fr;gap:10px;padding:12px 14px;align-items:stretch;background:#f2f5fb;border-left:3px solid #3159d4;margin-top:8px}.mentor-label{display:flex;flex-direction:column;justify-content:center;min-width:0}.mentor-label small{font-size:11px;font-weight:700;color:#3159d4}.mentor-label b{font-size:17px;line-height:1.35;color:#435168;margin:3px 0 7px}.mentor-label span{font-size:11.5px;line-height:1.4;color:#63738b}.mentor-strip article{background:#fff;border:1px solid #d6e0f2;padding:10px 12px;min-width:0}.mentor-card-head{display:flex;gap:8px;align-items:center}.mentor-card-head span{background:#f2f5fb;color:#3159d4;font-size:11px;font-weight:700;padding:3px 6px;border-radius:3px}.mentor-card-head h3{font-size:14px!important;line-height:1.3;color:#435168;margin:0}.mentor-strip p{font-size:13.7px;line-height:1.42;margin:6px 0 0;color:#253248}.evolution-flow{margin-bottom:9px;grid-template-columns:repeat(3,minmax(0,1fr))!important}.pillars a{color:#3159d4;text-decoration:underline;text-underline-offset:2px}.pillars h3{font-size:17px!important}.evolution-flow .evo-img{height:220px}.purmi-journey{display:grid;grid-template-columns:minmax(0,2.08fr) 45px minmax(0,1fr);align-items:stretch;gap:9px;margin-top:16px}.purmi-hack,.purmi-share{background:#f2f5fb;border-top:2px solid #3159d4;padding:14px;min-width:0}.purmi-kicker{display:flex;align-items:center;justify-content:space-between;gap:8px;color:#3159d4;font-size:12px;font-weight:700;line-height:1.3}.purmi-kicker b{color:#3159d4;background:#f2f5fb;border-radius:3px;padding:3px 7px;font-size:12px;white-space:nowrap}.purmi-hack h2,.purmi-share h2{font-size:21px!important;line-height:1.25;margin:8px 0 10px}.purmi-summary{display:grid;grid-template-columns:1.05fr 1fr;gap:12px;margin-bottom:13px}.purmi-summary>div{background:#fff;border:1px solid #d6e0f2;padding:9px 10px;min-width:0}.purmi-summary small{font-size:12px;color:#3159d4;font-weight:700;display:block;margin-bottom:5px}.purmi-summary p{font-size:13.5px;line-height:1.4;color:#253248;margin:0}.purmi-summary .purmi-stat{font-size:12px;color:#435168;margin-top:7px;font-weight:600}.purmi-metric b{font-size:21px;line-height:1.18;letter-spacing:-.04em;color:#3159d4;display:block;white-space:nowrap;margin:3px 0 7px}.purmi-mini{display:grid;grid-template-columns:24px 1fr 32px;gap:5px;align-items:center;font-size:10.5px;line-height:1.2;color:#435168}.purmi-mini i{display:block;height:7px;background:#a7b9e9;border-radius:2px}.purmi-mini i:nth-of-type(2){background:#3159d4;width:5%;min-width:7px}.purmi-slide-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}.purmi-slide-grid article{min-width:0;background:#fff;border:1px solid #d6e0f2;padding:8px}.purmi-slide-grid img{height:232px;max-height:232px;object-fit:contain;background:#f2f5fb}.purmi-slide-grid h3,.purmi-share h3{font-size:15px;color:#3159d4;line-height:1.3;margin:8px 0 4px}.purmi-slide-grid p,.purmi-share p{font-size:13.5px;line-height:1.42;margin:0;color:#253248}.purmi-arrow{display:flex;flex-direction:column;justify-content:center;align-items:center;gap:4px;color:#3159d4}.purmi-arrow svg{width:43px;height:32px}.purmi-evidence img{display:block;width:100%;height:auto;max-height:none;aspect-ratio:621/525;object-fit:contain;object-position:center;background:#fff}.purmi-evidence article{padding:8px 8px 10px}.purmi-evidence{margin:10px 0 8px}.purmi-arrow span{font-size:10px;white-space:nowrap;color:#63738b;font-weight:600}.purmi-share>img{width:100%;height:300px;object-fit:contain;background:#fff;border:1px solid #d6e0f2;padding:4px}.purmi-share h3{font-size:18px;margin-top:13px}.purmi-share p{font-size:15px;line-height:1.5}.merged-studies{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:20px}.merged-study{border-top:2px solid #3159d4;background:#f2f5fb;padding:17px 19px;min-width:0}.merged-study>small{font-size:13px;font-weight:700;color:#3159d4}.merged-study h2{font-size:21px;line-height:1.24;margin:6px 0 10px}.merged-study>p{font-size:15px;line-height:1.5;color:#253248}.merged-table{margin:12px 0 10px!important;font-size:14px!important;table-layout:fixed}.merged-table th,.merged-table td{padding:9px 6px!important;border:1px solid #d6e0f2!important;background:#fff}.merged-table th{background:#e5ebf7!important}.merged-table th:first-child{width:46%}.merged-table td:nth-child(n+2),.merged-table th:nth-child(n+2){text-align:center}.merged-proto{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.merged-proto figure{margin:0}.merged-proto img{height:182px;object-fit:contain}.merged-study .merged-note{font-size:12px;color:#63738b;line-height:1.4;margin-top:8px}.merged-study .research-callout{margin-top:15px}.merged-study .research-callout p{font-size:14px}.edu-cases{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:15px 18px;margin:23px 0 0}.edu-cases article{min-width:0;background:#f2f5fb;border-top:2px solid #3159d4;padding:13px;display:grid;grid-template-columns:44% 1fr;gap:14px;align-items:start}.edu-heading{margin:0 0 8px}.edu-heading small{font-size:12px;color:#3159d4;font-weight:700}.edu-heading h2{font-size:20px;margin-top:4px;line-height:1.25}.edu-cases figure{margin:0;min-width:0}.edu-image{height:191px;background:white;border:1px solid #d6e0f2;display:flex;align-items:center;justify-content:center;padding:3px}.edu-image img{width:100%;height:100%;max-height:none;object-fit:contain}.edu-cases figcaption{font-size:10.5px;line-height:1.4;color:#63738b;margin:5px 0 0}.edu-cases figcaption a{color:#63738b;text-decoration:underline}.edu-cases h3{font-size:14px;color:#3159d4;margin:0 0 5px}.edu-cases p{font-size:15.2px;line-height:1.48;color:#253248;margin:0}.click-comparison{width:100%;border:1px solid #d6e0f2;border-collapse:separate;border-spacing:0;font-size:12.5px;table-layout:fixed;margin:9px 0 10px}.click-comparison th,.click-comparison td{padding:8px 9px;border-bottom:1px solid #d6e0f2;border-right:1px solid #d6e0f2;vertical-align:middle}.click-comparison th:last-child,.click-comparison td:last-child{border-right:0}.click-comparison tbody tr:last-child th,.click-comparison tbody tr:last-child td{border-bottom:0}.click-comparison thead th{background:#e5ebf7;text-align:center;color:#435168}.click-comparison thead th:first-child{width:26%;text-align:left}.click-comparison tbody th{background:#f2f5fb;color:#435168;text-align:left;font-weight:600}.click-comparison td{background:#fff}.click-cell{display:flex;align-items:center;gap:5px}.click-bar{flex:1;height:8px;background:#f2f5fb}.click-bar i{height:100%;display:block}.click-cell b{width:22px;flex-shrink:0;text-align:right;color:#2853c7}.channel-layout .fine{margin:2px 0!important;font-size:11.5px!important}.ads-four figcaption b{font-size:13px;line-height:1.35}


.readable{font-size:14px!important;line-height:1.32}.readable th,.readable td{padding:9px 7px!important}.readable th{background:#e5ebf7!important;color:#435168}.comparison-title{font-size:17px!important;margin:9px 0 6px}.review-note{background:#f2f5fb;border-left:2px solid #3159d4;padding:9px 12px;margin:8px 0}.review-note b{color:#435168;font-size:14px}.review-note p{font-size:13px;line-height:1.4;margin:4px 0 0}.monthly-label{font-size:15px!important;color:#435168;margin:0 0 6px!important}.sheet .merged-study .merged-note{font-size:13px!important;line-height:1.5}.error-detail{border-top:1px solid #d6e0f2;padding-top:8px;margin-top:12px}.error-detail h3{font-size:15px!important;color:#435168;margin:0 0 7px}.error-detail>div{display:grid;grid-template-columns:repeat(3,1fr);gap:5px}.error-detail span{background:white;padding:8px;font-size:13px;color:#435168}.error-detail b{display:block;font-size:18px;color:#3159d4;margin-top:3px}.merged-study .research-callout p{font-size:14px!important}.merged-study .research-callout{margin-top:9px;padding:10px 12px}.merged-study .research-callout p{font-size:13px;line-height:1.4}.sheet .pillars small{display:block}.all-source a,.sheet footer a{color:#3159d4;text-decoration:underline}.sheet .compact-creative .part{margin-bottom:8px}.sheet .compact-creative .part p{font-size:14px;line-height:1.4}.sheet .compact-creative h2{font-size:17px}

/* White / charcoal / fresh blue, neutral supporting panels. */
:root{--blue:#2853c7;--ink:#182232;--text:#303849;--muted:#59687f;--line:#dce3ef;--soft:#f2f5fb}
.sheet h1{color:#182232;font-size:35px;letter-spacing:-.032em}
.sheet.has-rail h1{font-size:34px;letter-spacing:-.025em}
.sheet header{color:#2853c7}
.sheet .part h3{color:#40516b;font-weight:750}.sheet .part.execution h3{color:#2853c7}
.outcome .metric,.metrics b,.pillars b,.channel-kpis .primary b{color:#2853c7}
.sheet .soft,.sheet .steps>div,.sheet .review-note,.sheet .channel-insight,.sheet .migration-result,.sheet .mentor-strip,.sheet .edu-cases article,.sheet .evolution-flow article{background:#f4f6fb;border-radius:0}
.sheet .readable th,.sheet .data-table th,.sheet .click-comparison th{background:#edf1f9;color:#313e53}
.sheet .readable td,.sheet .data-table td{border-bottom-color:#e1e5ef}
.sheet .readable strong{color:#2853c7}
.sheet .rail-code,.sheet .journey-title{color:#2853c7}
.sheet .rail-action{color:#253248}
.sheet .rail-label,.sheet .journey-note{color:#596a82}
.sheet .funnel-graphic,.sheet .process-graphic{max-width:130px}
.sheet .fine,.sheet small,.sheet footer,.sheet figcaption{color:#63728a}
.sheet .pillars>div{border-top:2px solid #315be0}
.sheet .pillars h3{font-size:17px;color:#2853c7}
.sheet .pillars a{color:#2853c7;text-decoration:underline}
.scope-bridge{margin:25px 0 0;padding:18px 0;border-top:1px solid #dce3ef;border-bottom:1px solid #dce3ef;display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:center;text-align:center;gap:20px}
.scope-bridge small{font-size:14px;display:block}.scope-bridge b{color:#2853c7;display:block;font-size:36px;font-weight:800;line-height:1.2;margin:6px 0}.scope-bridge i{font-style:normal;color:#717a92;font-size:27px}
.creative-evidence{display:grid;grid-template-columns:2fr 1fr;gap:25px;margin-top:8px}.creative-evidence>div+div{border-left:1px solid #dce3ef;padding-left:20px}.creative-evidence h2{font-size:19px;color:#253248;margin:0 0 12px}.creative-evidence .ads-row{display:grid;gap:12px;align-items:start}.creative-evidence .ads-four{grid-template-columns:repeat(4,minmax(0,1fr))}.creative-evidence .ads-two{grid-template-columns:repeat(2,minmax(0,1fr))}
.creative-evidence .ads-row img{display:block;width:100%;height:230px;max-height:230px;object-fit:contain;background:#fff}.creative-evidence figcaption{font-size:13px!important}.creative-evidence figcaption b{font-size:15px;line-height:1.3}.creative-evidence+.fine{margin-top:12px}
.data-conclusion{padding:13px 0;margin:18px 0 8px;border-top:1px solid #b9c7e2;border-bottom:1px solid #dfe5f1}.data-conclusion b{font-size:16px;font-weight:750;color:#2853c7}.data-conclusion p{font-size:14px;line-height:1.45;margin-top:5px;color:#303849}
.research-proto{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;align-items:start}.research-proto figure{margin:0;text-align:center;min-width:0}.research-proto img{width:100%;height:390px;object-fit:contain;background:#f6f6f6}.research-proto figcaption{font-size:13px;margin:8px 0}

/* Editorial rules: charcoal titles, clear evidence and restrained blue cues. */
:root{--ink:#20242a;--text:#30363c;--muted:#56636c;--line:#dbe3f2;--soft:#f6f7f7;--accent:#315be0;--blue:#2853c7}
body{background:#eef0f1}
.sheet h1,.sheet.has-rail h1{color:#20242a;font-weight:800;letter-spacing:-.025em}
.sheet header{color:#525d65;font-weight:700}
.sheet header span:first-child{display:flex;align-items:center;gap:8px}
.sheet header span:first-child::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--accent)}
.sheet .part h3,.sheet .part.execution h3{color:#35404a;font-size:14px;font-weight:750}
.sheet .part p{color:#30363c;line-height:1.5}
.sheet .rail-code,.sheet .journey-title{color:#46525a}
.sheet .rail-action{color:#20242a}.sheet .rail-label,.sheet .journey-note{color:#626c75}
.sheet .action-nav a.sel{background:#2853c7;border-color:#2853c7;color:white}
.sheet .profilecol>h2{color:#20242a;border-bottom-color:#ccd4d7}
.sheet .pillars>div{border-top:2px solid #315be0}
.sheet .pillars h3{color:#30363c}.sheet .pillars b,.sheet .outcome .metric,.sheet .metrics b{color:#2853c7}
.sheet .soft,.sheet .steps>div,.sheet .review-note,.sheet .channel-insight,.sheet .migration-result,.sheet .mentor-strip,.sheet .edu-cases article,.sheet .evolution-flow article{background:#f6f7f7}
.sheet .review-note,.sheet .soft,.sheet .migration-result,.sheet .mentor-strip,.sheet .evolution-flow article{border-left-color:#c3d1ea}
.sheet .edu-cases article,.sheet .evolution-flow article{border-top-color:#caced7}
.sheet .readable th,.sheet .data-table th,.sheet .click-comparison th{background:#eef1f2;color:#37414a}
.sheet .readable td,.sheet .data-table td{border-bottom-color:#e1e5e7}
.sheet a,.sheet .pillars a,.sheet .project-links a{color:#284a9d;text-decoration-thickness:.7px}
.sheet .fine,.sheet small,.sheet footer,.sheet figcaption{color:#59656e}
.sheet p.fine{font-size:13.2px;line-height:1.45}
.sheet footer{font-size:11.5px}
.sheet:nth-child(4) .readable,.sheet:nth-child(6) .readable,.sheet:nth-child(8) .readable,.sheet:nth-child(15) .readable,.sheet:nth-child(16) .readable{font-size:15px!important;line-height:1.4}
.sheet:nth-child(4) .readable td,.sheet:nth-child(4) .readable th,.sheet:nth-child(15) .readable td,.sheet:nth-child(15) .readable th,.sheet:nth-child(16) .readable td,.sheet:nth-child(16) .readable th{padding:10px 8px!important}
.sheet:nth-child(5) .creative-evidence figcaption{font-size:13.4px!important;line-height:1.45!important}
.sheet:nth-child(5) .creative-evidence .ads-row{gap:14px}
.sheet:nth-child(7) .sent-row figcaption{font-size:12.5px!important;line-height:1.4!important}
.sheet:nth-child(8) .click-comparison th,.sheet:nth-child(8) .click-comparison td{border-bottom:1px solid #dbe3f2}
.sheet:nth-child(15) .research-proto figcaption{font-size:13.5px;line-height:1.4}
.sheet:nth-child(16) .data-conclusion{border-color:#dbe3f2}

.ai-score{margin:12px 0 16px;padding:12px 14px;border:1px solid #dbe3f2;border-radius:2px}
.ai-score-label{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:9px;font-size:15px;color:#30363c}
.ai-score-label strong{color:#2853c7;font-size:24px;line-height:1.15;white-space:nowrap}
.ai-score-row{display:grid;grid-template-columns:82px 1fr 40px;gap:9px;align-items:center;margin:9px 0;font-size:13px}
.ai-score-row b,.ai-error-row b{text-align:right;font-variant-numeric:tabular-nums}
.ai-track{background:#e8edf8;height:10px;border-radius:2px;overflow:hidden}
.ai-track i{height:100%;display:block;border-radius:2px}
.ai-errors{border-top:1px solid #dbe3f2;margin-top:9px}
.ai-error-row{display:grid;grid-template-columns:224px minmax(0,1fr) 75px;align-items:center;gap:12px;font-size:14px;padding:15px 0;border-bottom:1px solid #dbe3f2}
.ai-error-row:first-child b{color:#2853c7;font-weight:800}.ai-error-row .ai-track{height:13px}
.ai-example{margin:16px 0 5px;border-left:3px solid #315be0;background:#f5f5f7;padding:13px 15px;display:grid;grid-template-columns:auto auto auto 1fr;gap:10px;align-items:center}
.ai-example small{font-size:11px;display:block}.ai-example strong{display:block;font-size:26px;line-height:1.2;color:#22282d;white-space:nowrap}.ai-example div:nth-of-type(2) strong{color:#2853c7}
.ai-example-arrow{font-size:20px;color:#59656e;font-weight:750}.ai-example p{font-size:13px;line-height:1.4;border-left:1px solid #dbe3f2;padding-left:12px}
.sheet:nth-child(16) h1{font-size:31px}

.grid.ga-flow{grid-template-columns:minmax(0,365px) minmax(0,1fr);gap:35px}
.ga-scope{margin:20px 0;padding:18px 0;border-top:1px solid #dbe3f2;border-bottom:1px solid #dbe3f2}
.ga-scope h2{font-size:23px;margin-bottom:12px}
.ga-scope-bar{height:48px;display:flex;border-radius:3px;overflow:hidden}
.ga-scope-bar span{background:#2853c7;color:#fff;display:grid;place-items:center;font-size:22px;font-weight:750}
.ga-scope-bar span+span{background:#dce5f4;color:#363b49}
.ga-scope-legend{display:flex;justify-content:space-between;gap:10px;font-size:12px;margin-top:8px;color:#53636a}
.ga-route-pair{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:10px 0 3px}
.ga-route-card{border:1px solid #dbe3f2;padding:13px 14px 14px;background:#fff}
.ga-route-card h3{color:#35404a;font-size:16px;margin:0 0 10px}
.ga-route-stat{display:flex;gap:12px;align-items:center;justify-content:space-between}
.ga-route-stat span small{display:block;font-size:12px}.ga-route-stat b{font-size:22px;font-weight:800;white-space:nowrap}
.ga-route-stat i{font-style:normal;font-size:20px;color:#6b748c}
.ga-rate{display:grid;grid-template-columns:auto 1fr;align-items:center;gap:13px;padding-top:11px;margin-top:10px;border-top:1px solid #dbe3f2}
.ga-rate>b{font-size:32px;line-height:1;color:#58656c;white-space:nowrap}
.ga-route-card:nth-child(2) .ga-rate>b{color:#2853c7}
.ga-rate-track{height:13px;border-radius:2px;background:#e9eaee;overflow:hidden}.ga-rate-track i{display:block;height:100%}
.ga-breakdown{margin-top:8px;border-top:1px solid #dbe3f2}
.ga-breakdown-head,.ga-breakdown-row{display:grid;grid-template-columns:1.45fr 1fr 1fr 1fr;gap:12px;padding:9px 8px;border-bottom:1px solid #dbe3f2;font-size:14px;align-items:center}
.ga-breakdown-head{background:#eef1f2;font-weight:700;color:#39434b}
.ga-breakdown-row span:not(:first-child),.ga-breakdown-head span:not(:first-child),.ga-breakdown-row b{text-align:right}
.ga-breakdown-row b{color:#2853c7}
.sheet:nth-child(4) h1{font-size:31px}
.ut-condition{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:15px;margin-top:9px}
.ut-condition article{min-width:0;border-top:2px solid #caced7;padding-top:7px}.ut-condition article+article{border-top-color:#315be0}
.ut-condition h3{font-size:15px;color:#30363c;text-align:center;margin-bottom:7px}
.ut-pair{display:grid;grid-template-columns:1fr 1fr;gap:7px}.ut-pair figure{margin:0;min-width:0}
.ut-pair figure img{height:auto;width:100%;max-height:360px;object-fit:contain;border:1px solid #dbe3f2;object-position:top}
.ut-pair figcaption{text-align:center;font-size:12px}

.ga-sankey-summary{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:16px;margin:0 0 20px}.ga-sankey-summary>div{min-width:0;padding:0 14px}
.ga-sankey-summary h3{font-size:15px;color:#35404a;margin:0 0 5px}.ga-sankey-summary p{font-size:15px;line-height:1.43;color:#30363c}
.ga-sankey-charts{display:grid;grid-template-columns:.9fr 1.1fr;gap:16px}
.ga-sankey-charts article{border:1px solid #dbe3f2;padding:12px 13px 8px;min-width:0;border-radius:5px}
.ga-sankey-charts h2{font-size:18px;margin:0 0 4px}
.ga-sankey-charts svg{display:block;width:100%;height:auto;max-height:285px;overflow:visible;letter-spacing:0}
.ga-sankey-charts+.fine{margin-top:8px}
.ga-sankey-rates{display:grid;grid-template-columns:1fr 1fr 2.25fr;gap:12px;border-top:1px solid #dbe3f2;padding-top:14px;margin-top:17px}
.ga-sankey-rates>div{min-width:0;padding-right:10px}.ga-sankey-rates>div+div{border-left:1px solid #dbe3f2;padding-left:15px}.ga-sankey-rates small{display:block;font-size:13px;font-weight:700;color:#53636a}
.ga-sankey-rates b{display:block;font-size:36px;line-height:1.2;color:#59676e}.ga-sankey-rates>div:nth-child(2) b{color:#2853c7}
.ga-sankey-rates p{font-size:14px;color:#30363c;line-height:1.45;margin-top:5px}.ga-sankey-rates span{display:block;font-size:12px;color:#59656e;margin-top:3px}

.sheet:nth-child(3) .graph img{display:block;width:100%;height:auto;max-height:500px!important;object-fit:contain;clip-path:none;margin:0!important}
.sheet:nth-child(3) .graph{margin-top:0!important}
.channel-layout .first-card-visual .first-banner{width:180px;height:auto;overflow:visible;border-radius:0}
.channel-layout .first-card-visual img{width:180px;height:auto;object-fit:contain;clip-path:none}

/* Evidence alignment: image, caption and related source links share the left edge. */
.sheet .grid .wide img{object-position:left center}
.muse-evidence{width:100%;margin:0}
.muse-evidence figure{margin:0}
.muse-evidence figure img{width:100%;height:auto;max-height:420px;object-fit:contain;object-position:left top}
.muse-evidence figcaption{margin-top:7px;text-align:left}
.muse-evidence .project-links{text-align:left;margin-top:9px}
.sheet .project-links{text-align:left}
.sheet .okky-playlist{text-align:left}

.sheet figcaption{font-size:12px;line-height:1.4;text-align:left;color:#59656e}
.sheet footer a{font-size:inherit;text-decoration:underline;text-underline-offset:2px}
.okky-main img{object-position:center center}
.okky-main figure figcaption{margin-top:6px}
.okky-evidence>h2:first-child{margin:0 0 7px!important}
.sheet .ut-pair figcaption,.sheet .first-card-visual figcaption,.sheet .research-proto figcaption{text-align:center}

.sheet:nth-child(8) .channel-layout .chart-pair{border:1px solid #dbe3f2;gap:0;padding:0;align-items:stretch;background:#fff}
.sheet:nth-child(8) .channel-layout .chart-panel{padding:10px 12px 6px;min-width:0}
.sheet:nth-child(8) .channel-layout .chart-panel+.chart-panel{border-left:1px solid #dbe3f2}
.sheet:nth-child(8) .channel-layout .chart-pair .chart-panel svg{width:100%;max-height:128px}

.compact-role{font-size:14px;line-height:1.4;color:#46535b;margin:0 0 12px}
.compact-role b{font-size:14px;color:#30363c}
.cover-art{position:absolute;left:32px;top:42px;bottom:30px;width:138px;height:calc(100% - 72px);display:block;pointer-events:none}.cover-art a{pointer-events:auto;text-decoration:none}.cover-art a text{text-decoration:none}.sheet#page-01 header span:first-child{visibility:hidden}
/* Revised detailed presentation: consistent table treatments, unboxed mentoring, clipped screenshot corner matte. */
.kakao-sent-gallery .sent-row .sent-photo img{border-radius:11px!important}
.channel-layout .first-card-visual .first-banner img{border-radius:9px 9px 0 0}
.channel-layout .click-comparison thead th{background:#e5ebf7!important}.channel-layout .click-comparison tbody th{background:#f2f5fb!important}
.channel-layout .channel-metrics-table{margin:12px 0 8px;table-layout:fixed;font-size:14px}
.channel-layout .channel-metrics-table thead th:first-child{width:25%}
.channel-layout .channel-metrics-table td,.channel-layout .channel-metrics-table tbody th{padding:16px 11px;vertical-align:middle}
.channel-layout .channel-metrics-table th small{font-size:11px;font-weight:400}
.channel-value{display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:9px;font-size:13px}
.channel-value b{font-size:14px;color:#2853c7;white-space:nowrap}
.channel-layout .channel-metrics-table .click-bar{height:10px}
.channel-layout .channel-insight{margin:22px 0 9px;padding:14px 15px;background:#f2f5fb!important}
.channel-layout .channel-insight small{display:block;margin:0 0 5px;color:#2853c7;font-size:12px;font-weight:700}
.channel-layout .channel-insight b{display:block;font-size:20px;color:#2853c7}
.channel-layout .channel-insight p{font-size:15px;line-height:1.5;margin-top:7px}
.sheet .mentor-strip{background:white;border-left:0;border-top:1px solid #dbe3f2;padding:13px 0 0;gap:12px;margin-top:10px}
.sheet .mentor-strip article{border:0;border-left:1px solid #dbe3f2;padding:4px 12px 4px 15px}
.research-merged{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}
.research-side{min-width:0;display:flex;flex-direction:column;gap:8px}
.research-side+article{padding-left:20px;border-left:1px solid #dbe3f2}
.study-heading{border-top:2px solid #3159d4;padding-top:9px}
.study-heading small{color:#2853c7;font-size:12px;font-weight:750}
.study-heading h2{font-size:19px!important;margin:4px 0 0;line-height:1.25}
.study-copy{font-size:13px!important;line-height:1.4;margin:0!important}
.research-merged .ut-condition{margin:0;gap:8px}
.research-merged .ut-condition article{padding:7px 7px 5px}
.research-merged .ut-condition h3{font-size:12px;margin:0 0 5px}
.research-merged .ut-pair{gap:5px}
.research-merged .ut-pair img{height:184px!important;width:100%;object-fit:contain}
.research-merged .ut-pair figcaption{font-size:10px;margin:3px 0 0}
.research-merged .study-results{margin:0!important;font-size:12px!important;table-layout:fixed}
.research-merged .study-results th,.research-merged .study-results td{padding:6px 5px!important}
.research-merged .study-results th:first-child{width:43%}
.research-merged .fine{font-size:11px!important;line-height:1.4;margin:0!important}
.study-score-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.study-score-grid .ai-score{padding:8px;margin:0}
.study-score-grid .ai-score-label{display:block;font-size:12px;margin-bottom:5px}
.study-score-grid .ai-score-label strong{display:block;font-size:20px;margin-top:5px}
.study-score-grid .ai-score-row{grid-template-columns:58px 1fr 28px;gap:4px;font-size:10px;margin:7px 0}
.study-score-grid .ai-track{height:7px}
.research-merged .ai-errors{padding:6px 8px;margin:0}
.research-merged .ai-error-row{font-size:11.5px;grid-template-columns:1.35fr 1fr 69px;gap:5px;padding:6px 0}
.study-ai-example{border-left:2px solid #3159d4;background:#f2f5fb;padding:8px 11px;display:grid;gap:3px}
.study-ai-example b{font-size:15px;color:#2853c7}
.study-ai-example span{font-size:11px;color:#435168}

.channel-merged .channel-kpis{margin:0 0 9px;padding:7px 0 8px}
.channel-merged .monthly-label{margin:0 0 3px!important;font-size:13px!important}
.channel-merged .channel-kpis b{font-size:27px}
.channel-role{font-size:14px;color:#435168;margin:0 0 8px}
.channel-creatives{display:grid;grid-template-columns:3fr 2fr;gap:20px;margin:4px 0 12px}
.channel-creatives .sent-group h2{font-size:16px;margin:0 0 5px}
.channel-creatives .sent-row{gap:12px}
.channel-creatives .sent-photo,.channel-creatives .sent-group:last-child .sent-photo{height:209px;align-items:center}
.channel-creatives .sent-photo img,.channel-creatives .sent-group:last-child .sent-photo img{max-height:209px!important;max-width:100%;border-radius:9px!important;clip-path:inset(1.4px 1.4px 1.8px round 9px)!important}
.channel-creatives .sent-row figcaption{font-size:11px!important;line-height:1.3;margin:3px 0 0}
.channel-creatives .carousel-photo{isolation:isolate;gap:0;padding-right:0}
.channel-creatives .carousel-photo>img:first-child{position:relative;z-index:2;flex-shrink:0}
.channel-creatives .carousel-photo>img.carousel-next{position:relative;z-index:1;flex-shrink:0;height:188px!important;width:auto!important;max-height:188px!important;max-width:44px!important;margin-left:-5px;border-radius:6px 3px 3px 6px!important;clip-path:inset(1px 0px 1px 1px round 6px 3px 3px 6px)!important}

.channel-bottom{display:grid;grid-template-columns:1.03fr 1.08fr .88fr;gap:20px;align-items:start}
.channel-bottom h2{font-size:16px;margin:0 0 4px}
.channel-bottom .click-comparison{margin:4px 0 0;font-size:11.3px}
.channel-bottom .click-comparison th,.channel-bottom .click-comparison td{padding:6px 6px!important}.channel-bottom .click-comparison tbody tr{height:43px}
.channel-bottom .click-comparison thead th{background:#e5ebf7!important}
.channel-bottom .click-comparison tbody th{background:#f2f5fb!important}
.channel-bottom .channel-value{font-size:10.5px;margin-bottom:4px;gap:3px}
.channel-bottom .channel-value b{font-size:11.6px}
.channel-bottom .channel-metrics-table th small{font-size:9px}
.channel-bottom .channel-metrics-table .click-bar{height:7px}
.channel-bottom .channel-insight{margin:23px 0 0;padding:12px 13px;background:#f2f5fb!important}
.channel-bottom .channel-insight small{display:block;color:#2853c7;font-size:11px;font-weight:700;margin-bottom:4px}
.channel-bottom .channel-insight b{display:block;font-size:15px;color:#2853c7;line-height:1.3}
.channel-bottom .channel-insight p{font-size:12px;line-height:1.45;margin:4px 0 0}

/* Purposeful editorial accents. Single marks near key observations, never on every number. */
.insight-marker{background:linear-gradient(transparent 48%,rgba(49,91,224,.28) 48%,rgba(49,91,224,.28) 94%,transparent 94%);box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 1px}
.insight-underline{text-decoration:underline;text-decoration-color:#315be0;text-decoration-thickness:2px;text-underline-offset:3px}
.ga-sankey-rates .insight-circle{display:inline-block;position:relative;color:#2853c7;font-size:inherit;line-height:inherit;margin:0;padding:0 7px}
.insight-circle svg{position:absolute;top:-7px;left:-8px;width:calc(100% + 16px);height:calc(100% + 13px);pointer-events:none;overflow:visible}

.channel-creatives .sent-row figcaption{text-align:center}
.sheet .steps{gap:16px}
.sheet .steps>div{position:relative}
.sheet .steps>div:not(:last-child)::after{content:"→";position:absolute;right:-15px;top:50%;transform:translateY(-50%);font-size:15px;font-weight:700;color:#6488df}
.conference-bridge{display:grid;grid-template-columns:1fr 38px 1fr;gap:8px;align-items:center;margin-top:15px;border-top:1px solid #dbe3f2;padding:13px 0;font-size:13px;color:#59656e}
.conference-bridge b{display:block;color:#2853c7;font-size:15px;margin-top:4px}
.conference-bridge .flow-arrow{text-align:center;font-size:28px;color:#8aa4e3}
.ad-cost-compare{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}
.ad-cost-panel{border:1px solid #dbe3f2;padding:9px 10px;background:#fff}
.ad-cost-panel h3{font-size:12px!important;color:#253248!important;margin-bottom:7px}
.ad-cost-row{display:grid;grid-template-columns:36px 1fr 63px;gap:5px;align-items:center;margin:8px 0;font-size:11px}
.ad-cost-row b{text-align:right;color:#2853c7;font-size:12px;white-space:nowrap}
.ad-cost-bar{height:9px;background:#edf2fc}
.ad-cost-bar i{display:block;height:100%}

.research-merged .fine{font-size:12px!important;line-height:1.46!important}.ai-denominator{font-weight:650;color:#53647d}.ad-observation{margin-top:20px!important}

/* Role-only left rail labels; preserve numbered internal navigation. */
.sheet .rail-action{font-size:17px;line-height:1.38;font-weight:740;letter-spacing:-.025em;word-break:keep-all;margin-top:10px;min-height:47px;color:#20242a}.sheet .action-nav{margin-top:12px;gap:3px}.sheet .action-nav a{width:18px;height:18px;border:1px solid #d6e0f2;background:#fff;border-radius:50%;font-size:11px;color:#6d7b8d}.sheet .action-nav a.sel{background:#2853c7;border-color:#2853c7;color:#fff;font-weight:750}.sheet .rail-divider{margin-top:19px}
'''
css+='\n#page-07 .os-photos{gap:12px;margin-top:10px}\n#page-07 .os-photos figure{margin:0;min-width:0}\n#page-07 .os-photos img{height:130px;max-height:130px;width:100%;object-fit:contain;object-position:center;background:#f5f6f8}\n#page-07 .os-photos figcaption{font-size:12px}\n#page-07 .os-shorts{margin-top:18px;border-top:1px solid #dbe3f2;padding-top:12px}\n#page-07 .os-shorts h2{font-size:18px;margin-bottom:7px}\n#page-07 .os-video-row{display:grid;grid-template-columns:1fr 1fr;gap:20px}\n#page-07 .os-video-row figure{display:grid;grid-template-columns:76px minmax(0,1fr);align-items:center;gap:12px;margin:0}\n#page-07 .os-video-row img{width:76px;height:105px;object-fit:cover;border:1px solid #e5ebf7}\n#page-07 .os-video-row figcaption{margin:0;font-size:14px;line-height:1.45}\n#page-07 .os-video-row figcaption a{font-weight:650}\n#page-07 .os-video-row small{display:block;margin-top:6px;font-size:12px;color:#63738b}\n#page-07 .os-shorts .fine{margin:8px 0 0}\n'
doc='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>한연희 | PM 포트폴리오</title><style>'+css+'</style></head><body><main>'+''.join(P)+'</main></body></html>'
doc=re.sub(r'page-(\d{2})(?!\d)',lambda m:f'page-{NEW_NUM.get(int(m.group(1)),int(m.group(1))):02}',doc)
Path('portfolio.html').write_text(doc)
