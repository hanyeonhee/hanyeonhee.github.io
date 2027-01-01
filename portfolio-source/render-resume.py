from playwright.sync_api import sync_playwright
from pathlib import Path
import os
html=Path('index.html').read_text().replace('<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">','<style>@font-face{font-family:Pretendard;src:url(Pretendard-Regular.ttf) format("truetype");font-weight:100 900;}</style>')
Path('index-local.html').write_text(html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1000,'height':1500})
 page.goto(Path('index-local.html').resolve().as_uri(),wait_until='load')
 page.evaluate('document.fonts.ready')
 page.emulate_media(media='print')
 print(page.evaluate("Array.from(document.querySelectorAll('.sheet')).map(x=>({height:x.getBoundingClientRect().height,footer:x.querySelector('footer').getBoundingClientRect().bottom-x.getBoundingClientRect().top,section:x.querySelector('section').getBoundingClientRect().bottom-x.getBoundingClientRect().top}))"))
 page.pdf(path='resume.pdf',print_background=True,prefer_css_page_size=True)
 b.close()
