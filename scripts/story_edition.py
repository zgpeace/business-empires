"""Publish the narrative manuscript. BOOK.md is edited by hand, never regenerated."""
from pathlib import Path
from html import escape as esc
import re, json
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
PDF='business-empires-stories.pdf'
CHAPTERS='history/civilization/book/book.json'
TITLES=['把机器运出去','头一辆车，第一家店','隔着一堵墙说话','谁在屏幕的另一边','病床边的选择']
# Short jacket copy, kept outside the narrative.
HOOKS=[
'能让矿井少烧煤的人，先得把自家的账结清。十三只箱子上了船，他还留在苏格兰。',
'父亲劝她别碰洛克菲勒。她却在马克·吐温的引荐下，坐进了标准石油高管的客厅。',
'水电已经送到了城里。电车公司还留着烧煤的机器，等着最后一次试验。',
'新手福特追在冠军身后，车上还挂着一个人。九个月以前，他的汽车厂倒闭了。',
'一颗螺栓拧歪了。美国工人弗格森学了半辈子怎样让生产线别停。现在，丰田交给他一根绳子。',
'在自己的杂货店找不到老板？过马路去对手店里找找看。',
'为了让对手的信用卡放不进自己的机器，有家银行装上了一根钢钉。',
'电影的钱花光了。沃尔特不得不把连画面都没填满的片子，放给决定借不借钱的银行家看。',
'隔着墙，贝尔听见了五个数。他在笔记本上解释了为什么这一次不能算数。',
'实验室外，走廊上空无一人。凯克急着找个人，告诉他刚才光从哪里回来了。',
'同一家公司的三位推销员，能给同一位顾客添多大的麻烦？',
'新竹收到一封告状信。张忠谋照着号码打过去，接电话的人叫黄仁勋。',
'当年被客户追着问交货日期的工程师，如今手里有了一部可以举给他们看的手机。',
'车还停在楼下。董事长照常来上班，桌上的公司报告却不再送来了。',
'两百五十台电脑，一家照片网站。老板给闯祸的程序换了个名字。',
'谷歌买下一支研究队伍，参加一场把正确答案藏起来的考试。',
'两位律师得给一位法官寄信。附件是他本人从没写过的判决。',
'在街角药房买到它以前，病人的家人得先去求波士顿的一位医生。',
'她想去墨西哥度假。那位加州医生却又打来电话，请她再考虑一次。',
'四个人在酒馆里开会。许多年后，人们还在看其中一个人当年的日程簿。']
def dimensions(path):
    # Supply the actual size before download so that links deep into the book
    # stay in place even with a slow connection. This build uses the stdlib only.
    if path.endswith('.svg'):
        canvas=ET.parse(ROOT/path).getroot()
        return int(canvas.attrib['width']),int(canvas.attrib['height'])
    with (ROOT/path).open('rb') as f:
        if f.read(2)!=b'\xff\xd8': raise ValueError(path)
        while f.read(1)==b'\xff':
            code=f.read(1)
            while code==b'\xff':code=f.read(1)
            size=int.from_bytes(f.read(2),'big')
            if code in (b'\xc0',b'\xc1',b'\xc2'):
                f.read(1)
                h=int.from_bytes(f.read(2),'big')
                w=int.from_bytes(f.read(2),'big')
                if h and w:return w,h
                break
            if size<2 or code==b'\xda':break
            f.seek(size-2,1)
    raise ValueError('No frame header in '+path)
def inline(s):
    return re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+|credits.md|README.md|#[a-z0-9-]+)\)',
        lambda m:'<a href="'+(m[2].replace('.md','.html') if m[2].endswith('.md') else m[2])+'">'+m[1]+'</a>',esc(s))
def read():
    ms=(ROOT/'BOOK.md').read_text()
    chapter_text,rest=ms.split('<a name="conclusion"></a>')
    close,notes=rest.split('<a name="sources"></a>')
    chapters=re.split(r'<a name="chapter-(\d+)"></a>\s+## \d+　',chapter_text)[1:]
    notes=notes.split('<a name="notes-0"></a>')[0]+'<a name="notes-1"></a>'+notes.split('<a name="notes-1"></a>')[1]
    ref_chunks=re.split(r'<a name="notes-(\d+)"></a>\s+### \d+　',notes)
    about=ref_chunks.pop(0).strip().split('\n\n')
    assert len(chapters)==len(ref_chunks)==40
    base=[c for p in json.loads((ROOT/CHAPTERS).read_text())['parts'] for c in p['chapters']]
    records=[]
    for n,c in enumerate(base,1):
        k=(n-1)*2
        assert n==c['number']==int(chapters[k])==int(ref_chunks[k])
        name,body=chapters[k+1].strip().split('\n\n',1)
        note,refs=ref_chunks[k+1].strip().split('\n\n',1)
        assert name==note and '备选路线' not in body and '读者思考' not in body
        sources=re.findall(r'^〔(\d+)〕',refs,re.M)
        assert list(map(int,sources))==list(range(1,len(sources)+1)),(n,sources)
        assert set(sources)==set(re.findall(r'〔(\d+)〕',body)) and len(sources)>=3,n
        pics=re.findall(r'!\[.*?\]\(([^)]+)\)',body)
        assert pics and all((ROOT/image).is_file() for image in pics),n
        plate=f'history/civilization/book/narratives/plates/{n:02}.svg'
        assert pics.count(plate)==1,n
        cover=next(path for path in pics if path.endswith('.jpg'))
        topic=ET.parse(ROOT/plate).getroot()[0].text
        records.append(dict(n=n,title=name,body=body,refs=refs,plate=plate,topic=topic,cover=cover,slug=c['slug'],company=c['short'],teaser=HOOKS[n-1]))
    return records,close.strip().split('\n\n'),about
def manifest(edition):
    rows,_,_=read()
    for group,title in zip(edition['parts'],TITLES,strict=True):
        group['storyTitle']=title
        for chapter in group['chapters']:
            r=rows[chapter['number']-1]
            chapter['narrative']={k:r[k] for k in ('title','cover','teaser')}
            assert chapter['slug']==r['slug']
# Each item pairs an industry role with a choice that outlasts the individual.
LENSES=[
'鼓风的机器，换来更好的汽缸','炼油厂把生意做到了运输线上','电线先架好，再等下一批顾客','车卖到哪儿，备件跟到哪儿',
'让一个工人的难题传回供应商','每天低价，顾客就不必挤在周末','银行要联手，商户也得点头','一部电影，养活银幕外的生意',
'电话多一户，谁能接上这张网','拉出第一根光纤，还得交出几万英里','客户换机器，程序跟着走','替别人造芯片，也替客户扛风险',
'买家与供应商一起出钱做研究','集中人手，也会让伙伴丢掉饭碗','出租电脑之后，谁负责通报故障','给工程师时间，试试自己的主意',
'软件能借来本领，使用者仍要查证','对手之间也能分享进展','药品要走得远，检查也得跟得上','卖出仪器，还得常年供应耗材']
def opening():
    text=(ROOT/'BOOK.md').read_text()
    front=text.split('<a name="opening"></a>')[1].split('<a name="chapter-1"></a>')[0].strip()
    title,body=front.split('\n\n',1)
    title=title.split('　',1)[1]
    body=re.sub(r'<a name="(?:world|corridors|seaways|ecosystem|breakfast|bakery|partners)"></a>\s+','',body)
    refs=text.split('<a name="notes-0"></a>')[1].split('<a name="notes-1"></a>')[0].strip().split('\n\n',1)[1]
    sources=re.findall(r'^〔(\d+)〕',refs,re.M)
    assert list(map(int,sources))==list(range(1,len(sources)+1)) and len(sources)>=22
    assert set(sources)==set(re.findall(r'〔(\d+)〕',body))
    return dict(n=0,title=title,body=body,company='写在前面',refs=refs)
def build(out):
    rows,closing,about=read()
    chapters=[];notes=[];toc=[];tiles=[]
    trade_anchors={'panorama':'world','system':'ecosystem','world':'breakfast'}
    trade_nav=('<div class="trade-nav"><a href="#world">地区与总量</a><a href="#corridors">买卖双方</a>'
               '<a href="#ecosystem">行业分工</a><a href="#seaways">海上通道</a><a href="#networks">企业关系</a></div>')
    industry=json.loads((ROOT/'history/civilization/book/narratives/ecosystems.json').read_text())
    assert len(industry)==len(rows)
    pathways=''.join(f'<a href="#impact-{i}"><span>{i:02}　{esc(d["company"])}</span><b>{esc(d["act"])}</b></a>' for i,d in enumerate(industry,1))
    network_index='<section id="networks"><h2>企业改变了谁的生意？</h2><div>'+pathways+'</div></section>'
    order_links=''.join(f'<a href="#impact-{i}">{esc(industry[i-1]["company"])}</a>' for i in (6,4,7,9,10,11,15,13,12,3))
    for r in [opening(),*rows]:
        n=r['n']; name=esc(r['title']); co=esc(r['company']); count={}
        target=f'chapter-{n}' if n else 'opening'
        badge=f'{n:02}' if n else '序'
        overline=f'第 {n:02} 章　/　{co}' if n else '序章　/　商业与生活'
        toc.append(f'<li><a href="#{target}"><span>{badge}</span><b>{name}</b><small>{co}</small></a></li>')
        if n:tiles.append(f'<li><a href="#plate-{n}"><img class="diagram" loading="lazy" src="{r["plate"]}" alt=""><img class="print-scene" loading="lazy" src="{r["cover"]}" alt=""><span>{n:02}　{co}　·　{LENSES[n-1]}</span><b>{esc(r["topic"])}</b></a></li>')
        seq=0
        chap=[f'<section class="story" id="{target}"><div class="overline">{overline}</div><h2>{name}</h2>']
        def ref(m):
            x=m[1]; count[x]=count.get(x,0)+1
            return f'<sup id="back-{n}-{x}-{count[x]}"><a href="#note-{n}-{x}" aria-label="第{n}章注{x}">{x}</a></sup>'
        # Keep the last few paragraphs of a scene together when printing.
        lines=r['body'].split('\n\n')
        start=max(len(lines)-4,1+max((i for i,line in enumerate(lines) if line.startswith(('### ','> '))),default=-1))
        for i,line in enumerate(lines):
            if i==start: chap.append('<div class="ending">')
            if line.startswith('### '):chap.append('<h3>'+esc(line[4:])+'</h3>')
            elif line.startswith('!['):
                alt,path=re.fullmatch(r'!\[(.*)\]\(([^)]+)\)',line).groups()
                plate=path.endswith('.svg')
                if not plate: seq+=1
                stem=Path(path).stem
                ident=f'scene-{n}-{seq}'
                if plate:
                    if not n: ident=trade_anchors.get(stem,stem)
                    else: ident=f'plate-{n}' if stem==f'{n:02}' else stem
                    if ident.startswith('impact-'):assert ident==f'impact-{n}'
                elif not n:
                    ident={'toaster':'scene-0-1','fish':'scene-0-2'}.get(stem,stem)
                if ident=='world':chap.append(trade_nav)
                kind='plate' if plate else 'scene'
                w,h=dimensions(path)
                chap.append(f'<figure id="{ident}" class="{kind}"><a class="art" href="{esc(path)}" aria-label="放大图像 · {esc(alt)}"><img width="{w}" height="{h}" loading="lazy" src="{esc(path)}" alt="{esc(alt)}"></a>')
            elif line.startswith('> '):
                cap=re.sub(r'〔(\d+)〕',ref,esc(line[2:]))
                if ident=='ecosystem':cap+='<div class="trade-nav">'+order_links+'</div>'
                chap.append('<figcaption>'+cap+'</figcaption></figure>')
            else:chap.append('<p>'+re.sub(r'〔(\d+)〕',ref,esc(line))+'</p>')
        if start<len(lines): chap.append('</div>')
        chapters.append(''.join(chap)+f'<div class="tail"><a href="#notes-{n}">本章史料</a><a href="#contents">目录 ↑</a></div></section>')
        block=[f'<section class="notes" id="notes-{n}"><h3><a href="#{target}">{badge}　{name}</a></h3>']
        for line in r['refs'].strip().split('\n\n'):
            if line.startswith('[回到'):continue
            m=re.match(r'〔(\d+)〕(.*)',line,re.S)
            if m:
                x=m[1]
                jumps=' '.join(f'<a aria-label="回到第{n}章引用{x}第{j}处" href="#back-{n}-{x}-{j}">↩{j if count[x]>1 else ""}</a>' for j in range(1,count[x]+1))
                block.append(f'<p id="note-{n}-{x}"><b>〔{x}〕</b>{inline(m[2])} <span class="jumps">{jumps}</span></p>')
            else:block.append('<p>'+inline(line)+'</p>')
        notes.append(''.join(block)+'</section>')
    after='<section id="conclusion" class="story"><h2>'+esc(closing[0][3:])+'</h2>'+''.join(f'<p>{esc(p)}</p>' for p in closing[1:])+'</section>'
    credit='<div id="sources"><h2>史料与图像</h2>'+''.join(f'<p>{inline(p)}</p>' for p in about[1:])+'</div>'
    css=(ROOT/'site/reader.css').read_text()
    viewer=(ROOT/'site/reader.js').read_text()
    top=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>图解商业帝国 · 从蒸汽机到人工智能</title><style>{css}</style></head>
<body><nav aria-label="阅读"><div><a href="index.html">图解商业帝国</a><a href="#contents">目录</a><a href="#plates">看图</a><a href="#sources">史料</a><a href="{PDF}" download>PDF ↓</a></div></nav>
<main><article class="prose">
<header class="cover"><h1>图解商业帝国</h1>
<p>从一块面包到一枚芯片，谁让陌生人愿意合作？</p>
<img src="history/civilization/book/narratives/art/cover.jpg" width="1122" height="1402" alt="两个时代的手艺人隔桌相望，背后是飞轮，桌上是晶圆。跨时代想象画。">
<div class="begin"><a href="#opening">从序章读起　→</a><a href="#world">全球商业全景　→</a><a href="#networks">产业关系图　→</a></div></header>
<section id="contents"><h2><a href="#plates" class="index-link">图解索引</a>目录</h2><div class="contents-maps"><a href="#world">全球全景</a>　<a href="#corridors">贸易流向</a>　<a href="#ecosystem">行业分工</a>　<a href="#seaways">海运</a></div><ol>{''.join(toc)}<li><a href="#conclusion"><span>终</span><b>回到鸭塘边</b></a></li></ol></section>'''
    atlas=('<section id="plates"><h2>从一张图读起</h2>'
           '<p><a href="#world">全球商业全景</a>　<a href="#networks">企业产业关系图</a>　<a href="#bakery">面包店的账期</a>　<a href="#partners">芯片伙伴</a></p><p>每幅图都能放大。点标题回到事情发生的那一刻。</p>'
           '<ul>'+''.join(tiles[:10])+'</ul>'
           '<h2 class="continuation">从一张图读起</h2><ul>'+''.join(tiles[10:])+'</ul>'
           '<a href="#contents">回到目录 ↑</a></section>')
    lightbox=f'''<dialog id="viewer" aria-label="看图"><div class="viewerbar"><button type="button" class="close">关闭</button><output aria-live="polite"></output><button type="button" class="zoom">放大</button></div>
<div class="frame"><img src="{rows[0]['cover']}" alt=""></div><div class="caption"></div><div class="viewerbar"><button type="button" class="prev">上一幅</button><a class="return" href="#contents">到这段故事</a><button type="button" class="next">下一幅</button></div></dialog><script>{viewer}</script>'''
    back='<footer><a href="#contents">回到目录</a><a href="PRINT.html">300页资料册</a><a href="index.html#featured">63家企业档案</a></footer>'
    (out/'BOOK.html').write_text(top+''.join(chapters)+after+credit+''.join(notes)+network_index+atlas+back+'</article></main>'+lightbox+'</body></html>')
    print('Story edition:',len(rows),'chapters,',sum(len(re.findall(r"^〔",r["refs"],re.M)) for r in [opening(),*rows]),'notes')
if __name__=='__main__':build(ROOT)
