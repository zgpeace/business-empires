"""Render and validate the print proof in the same Chromium used by site smoke tests."""
from pathlib import Path
import re

def validate_and_render(browser, base, out):
    page=browser.new_page(viewport={'width':1100,'height':1100})
    page.set_default_timeout(180000)
    page.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    page.goto(base+'PRINT.html',wait_until='load')
    page.emulate_media(media='print')
    page.evaluate('document.fonts.ready')
    images=page.evaluate("Promise.all([...document.images].map(i=>i.decode().then(()=>null).catch(()=>i.getAttribute('src'))))")
    assert not any(images), images
    count=page.locator('.sheet').count()
    assert count==300,count
    for klass in ('chapter-opening','mechanism','decision'):
        assert page.locator('.sheet.'+klass).count()==20,klass
    for klass,expected in {'exp-origin':23,'exp-people':20,'exp-growth':20,'exp-product':60,'exp-market':20,'exp-employee':20,'exp-profile':43,'exp-profiles-toc':2}.items():
        assert page.locator('.sheet.'+klass).count()==expected,klass
    assert page.locator('.sheet[id^=notes-]').count()==10
    broken=page.evaluate("""[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)""")
    assert not broken,broken
    overflow=page.evaluate("""[...document.querySelectorAll('.sheet')].flatMap(e=>{
      const content=e.querySelector('.sheet-content'),footer=e.querySelector('.footer');
      const b=content.getBoundingClientRect(),f=footer.getBoundingClientRect();
      let boxes=[...content.querySelectorAll('*')].filter(el=>getComputedStyle(el).display!=='none').map(el=>el.getBoundingClientRect());
      const right=Math.max(...boxes.map(box=>box.right));
      const bottom=Math.max(...boxes.map(box=>box.bottom));
      if(right>b.right+1 || bottom>f.top-3) return [{id:e.id, horizontal:Math.round(right-b.right), vertical:Math.round(bottom-f.top)}];
      return [];
    })""")
    assert not overflow,overflow
    pdf=Path(out)/'business-empires-print.pdf'
    path_bytes=page.pdf(path=str(pdf),prefer_css_page_size=True,print_background=True,display_header_footer=False)
    pdf_count=len(re.findall(rb'/Type\s*/Page\b',path_bytes))
    assert pdf_count==count,(pdf_count,count)
    assert pdf.stat().st_size>100000, pdf.stat().st_size
    page.close()
    mobile=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    mobile.set_default_timeout(180000)
    mobile.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    mobile.goto(base+'PRINT.html#toc',wait_until='load')
    assert mobile.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
    mobile.locator('#toc-2 a[href="#chapter-15"]').click()
    assert mobile.locator('#chapter-15').is_visible()
    assert mobile.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
    mobile.close()
    print(f'PASS: print proof, {count} pages; all {len(images)} image instances loaded; no content overlaps footer, no broken anchors; PDF {pdf.stat().st_size} bytes, mobile reading verified.')

