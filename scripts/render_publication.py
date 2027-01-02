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
    wide=page.locator('.wide-plate img')
    assert wide.count()==18
    ratios=wide.evaluate_all("""els=>els.map(e=>({src:e.getAttribute('src'),natural:e.naturalWidth/e.naturalHeight,shown:e.getBoundingClientRect().width/e.getBoundingClientRect().height}))""")
    assert all(abs(x['natural']-1200/430)<.01 and abs(x['shown']-x['natural'])<.1 for x in ratios),ratios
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
    # Validate actual text bounding boxes in each SVG. The print-page test above
    # separately verifies its placement at the full width.
    from generate_book_refinement import get_plates
    plate_page=browser.new_page(viewport={'width':1200,'height':430})
    plate_page.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    for k,x in get_plates().items():
        plate_page.goto(base+x['image'],wait_until='load')
        plate_page.evaluate('document.fonts.ready')
        clipped=plate_page.evaluate("""[...document.querySelectorAll('text')].flatMap(t=>{const b=t.getBBox();return b.x<0||b.y<0||b.x+b.width>1200||b.y+b.height>430?[{text:t.textContent,x:b.x,y:b.y,w:b.width,h:b.height}]:[]})""")
        assert not clipped,(k,clipped)
    plate_page.close()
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


def narrative_pages(pdf):
    # Chromium prints named link destinations. Follow its page tree, never hard-code
    # a chapter number or infer positions from CSS scrolling distances.
    kids={n:re.findall(rb'(\d+) 0 R',k) for n,k in
          re.findall(rb'(\d+) 0 obj\s*<<\s*/Type /Pages\b[^<>]*?/Kids\s*\[([^]]+)\]',pdf)}
    root=re.search(rb'/Type /Catalog\s*/Pages (\d+) 0 R',pdf)
    assert root and root[1] in kids, 'Unexpected Chromium page tree'
    def leaves(ref):
        if ref not in kids:
            yield ref
        else:
            for item in kids[ref]:yield from leaves(item)
    pages={ref:index for index,ref in enumerate(leaves(root[1]),1)}
    assert len(pages)==len(re.findall(rb'/Type\s*/Page\b',pdf))
    dest={name.decode():pages[ref] for name,ref in re.findall(
        rb'/(chapter-\d+|conclusion|plate-\d+|plates|technology|tech-[a-z0-9]+|opening|origin-[a-z0-9-]+|money-evolution|enterprise|world|corridors|ecosystem|seaways)\s*\[\s*(\d+) 0 R /XYZ',pdf)}
    assert len(dest)==82,dest
    return dest

def validate_story_reader(browser, base, out):
    from story_edition import PDF
    page=browser.new_page(viewport={'width':1024,'height':780})
    page.set_default_timeout(120000)
    page.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    page.goto(base+'BOOK.html',wait_until='load')
    page.evaluate('document.fonts.ready')
    page.evaluate("Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode()}))")
    assert page.locator("section.story[id^=chapter-]").count()==20
    assert page.locator("section.story figure img").count()>=132
    assert page.locator("section.story figure.plate").count()==51
    assert page.locator("#opening .epoch").count()==24
    assert page.locator("#opening figure .art img").count()==38
    assert page.locator("#technology figure").count()==9
    assert page.locator("#opening table").count()==5
    assert page.locator("#opening .overview").count()==6
    assert page.locator("#opening .evidence").count()>=23
    assert page.locator("#notes-tech a[href$='.jpg']").count()>=1
    assert page.locator("#notes-tech a").evaluate_all(
        "(links)=>links.every(a=>a.href.split('(').length===a.href.split(')').length)")
    assert page.locator("#plates li").count()==20
    assert page.locator("#networks a").count()==20
    assert page.locator("#ecosystem figcaption a[href^='#impact-']").count()==10
    assert page.evaluate("new Set([...document.querySelectorAll('[id]')].map(x=>x.id)).size === document.querySelectorAll('[id]').length")
    for i in range(1,21):
        chapter=page.locator(f"#chapter-{i}")
        assert chapter.locator(f"figure#impact-{i} img").count()==1
        assert chapter.locator("h2 + .company-intro + .story-lead + h3").count()==1
        assert chapter.locator(".company-intro dt").all_text_contents()[1:]==["企业文化","影响"]
        assert chapter.locator(".company-intro dd:has(sup a)").count()==3
    assert page.locator(".story[id^=chapter-]").evaluate_all(
        "(els)=>els.every(e=>e.querySelector('figure.scene') && e.querySelectorAll('figure.plate').length===2)")
    assert page.locator(".story:not(#conclusion):not(:has(figure))").count()==0
    assert page.locator(".notes").count()==22
    assert page.locator(".notes p[id]").count()>=100
    links=page.evaluate("""[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)""")
    assert not links,links
    assert '](http' not in page.locator("article").inner_text()
    for width in (360,390,900):
        page.set_viewport_size({'width':width,'height':844})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
    page.set_viewport_size({'width':375,'height':812})
    page.locator('.begin a[href="#opening"]').click()
    assert page.url.endswith('#opening')
    page.locator('#opening .art').first.click()
    assert page.locator('#viewer .return').get_attribute('href')=='#history-img-01'
    page.keyboard.press('Escape')
    page.locator('.begin a[href="#world"]').click()
    assert page.url.endswith('#world')
    page.locator('#world .art').click()
    assert page.locator('#viewer .return').get_attribute('href')=='#world'
    page.keyboard.press('Escape')
    page.locator('nav a[href="#plates"]').click()
    page.locator('#plates a[href="#plate-4"]').click()
    assert page.url.endswith('#plate-4')
    page.locator('#plate-4 .art').click()
    assert page.locator('#viewer').is_visible()
    page.locator('#viewer .zoom').click()
    assert page.locator('.frame.enlarged').evaluate('(el)=>el.scrollWidth>el.clientWidth')
    page.locator('#viewer .next').click()
    page.keyboard.press('ArrowLeft')
    assert page.locator('#viewer .return').get_attribute('href')=='#plate-4'
    page.keyboard.press('Escape')
    assert not page.locator('#viewer').is_visible()
    page.set_viewport_size({'width':900,'height':844})
    page.locator('#contents a[href="#chapter-14"]').click()
    assert page.url.endswith('#chapter-14')
    page.locator('#chapter-14 sup a').first.click()
    assert '#note-14-' in page.url
    page.locator('.notes p:target .jumps a').first.click()
    assert '#back-14-' in page.url
    page.emulate_media(media="print")
    page.evaluate("""document.querySelectorAll('#sources a,.story a:not([href^="#"])').forEach(a=>{
      if (a.origin===location.origin) a.href='https://zgpeace.github.io/business-empires'+a.pathname+a.hash;
    })""")
    target=Path(out)/PDF
    # Render once to paginate, then set page numbers in the reserved TOC column.
    proof=page.pdf(prefer_css_page_size=True,print_background=True,outline=True,tagged=True)
    folios=narrative_pages(proof)
    page.evaluate("""(folios)=>document.querySelectorAll('#contents a,#plates li a').forEach(a=>{
        if (!folios[a.hash.slice(1)]) throw new Error('Missing folio '+a.hash)
        a.dataset.page=String(folios[a.hash.substring(1)])
    })""",folios)
    raw=page.pdf(path=str(target),prefer_css_page_size=True,print_background=True,outline=True,tagged=True)
    assert narrative_pages(raw)==folios,'The contents page changed after folios were added'
    pages=len(re.findall(rb'/Type\s*/Page\b',raw))
    assert folios['technology']<=folios['tech-01']<folios['tech-ai']<folios['opening']
    assert folios['opening']<folios['money-evolution']<folios['origin-modern']<folios['enterprise']<folios['world']<=folios['corridors']<=folios['ecosystem']<=folios['seaways']<folios['chapter-1']
    assert pages==folios['plates']+1,'Each half of the illustrated index must fit on one page'
    for i in range(1,21):
        assert folios[f'chapter-{i}']<=folios[f'plate-{i}']<folios[f'chapter-{i+1}' if i<20 else 'conclusion']
    assert pages>20 and target.stat().st_size>100000,(pages,len(raw))
    print(f'PASS: narrative PDF {pages} pages, {target.stat().st_size} bytes; 20 stories, {page.locator(".story figure").count()} illustrations, {page.locator(".notes p[id]").count()} notes. Inline references and mobile reader checked.')
    page.close()
