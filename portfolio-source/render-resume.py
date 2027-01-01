"""Render the repository-root index.html to its matching resume.pdf."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,base64
root=Path(__file__).resolve().parent.parent
font=Path(__file__).resolve().parent/'assets/Pretendard-Regular.ttf'
css="@font-face{font-family:Pretendard;font-weight:400;font-display:block;src:url(data:font/ttf;base64,"+base64.b64encode(font.read_bytes()).decode()+") format('truetype')}"
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1000,'height':1500})
 page.route('**/pretendard.min.css',lambda route:route.fulfill(status=200,content_type='text/css',body=css))
 page.goto((root/'index.html').as_uri(),wait_until='networkidle',timeout=30000)
 page.evaluate('document.fonts.ready')
 page.emulate_media(media='print')
 for v in page.locator('.sheet').evaluate_all('nodes=>nodes.map(n=>({h:n.clientHeight,s:n.scrollHeight}))'):
  assert v['s'] <= v['h']+1,v
 page.pdf(path=str(root/'resume.pdf'),print_background=True,prefer_css_page_size=True)
 b.close()
