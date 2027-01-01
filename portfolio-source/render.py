"""Render the actual editable HTML and verify one landscape PDF page per section."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
from playwright.sync_api import sync_playwright
import fitz
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':720})
 page.goto(Path('portfolio.html').resolve().as_uri(),wait_until='networkidle',timeout=30000)
 page.evaluate('document.fonts.ready')
 page.emulate_media(media='print')
 result=page.locator('.sheet').evaluate_all('nodes=>nodes.map(n=>({id:n.id,bottom:n.querySelector(".content")?.getBoundingClientRect().bottom,footer:n.querySelector("footer").getBoundingClientRect().top,scroll:n.scrollHeight,client:n.clientHeight}))')
 print(result)
 for v in result:
  if v['bottom'] is not None: assert v['bottom'] <= v['footer']-6,(v['id'],v)
 titles=page.locator('.sheet h1').all_inner_texts()
 codes=page.locator('.sheet').evaluate_all('nodes=>nodes.map(n=>({code:n.querySelector(".rail-code")?.innerText||"",action:n.querySelector(".rail-action")?.innerText||""}))')
 page.pdf(path='portfolio.pdf',print_background=True,prefer_css_page_size=True)
 browser.close()
with fitz.open('portfolio.pdf') as doc:
 assert len(doc)==len(titles)
 toc=[]
 for i,title in enumerate(titles):
  n=i+1; t=' '.join(title.split()); c=codes[i]['code']; a=codes[i]['action']
  if n==2: toc.append([1,'PROJECT 01 · UX/UI 국비 과정',2])
  if 2<=n<=7: toc.append([2,f'{a} · {t}',n])
  elif n==1: toc.append([1,f'{n:02}. {t}',n])
  else: toc.append([1,f'{c} · {t}',n])
 doc.set_toc(toc)
 doc.saveIncr()
