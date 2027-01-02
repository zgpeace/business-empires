"""Publish the narrative manuscript. BOOK.md is edited by hand, never regenerated."""
from pathlib import Path
from html import escape as esc
import re, json, subprocess
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
PDF='business-empires-stories.pdf'
CHAPTERS='history/civilization/book/book.json'
TITLES=['把机器运出去','头一辆车，第一家店','隔着一堵墙说话','谁在屏幕的另一边','病床边的选择']
# Short jacket copy, kept outside the narrative.
HOOKS=[
'博尔顿和瓦特靠替矿主省煤分成。可在合伙之前，瓦特已经把机器装船，连对方肯不肯收货也没把握。',
'洛克菲勒的公司连油桶的塞子都要查。一个油商的女儿决心查查这家公司，给她牵线的却是马克·吐温。',
'装上乔治·西屋的发电机，瀑布的力量就能送到城里。等着试车的电车公司，为什么还留着烧煤的机器？',
'福特把一副底盘的装配时间缩到九十三分钟。可要筹钱开车厂，他先得在跑马场上追上一位冠军。',
'丰田喜一郎办的汽车厂，后来给工人留了一根能叫停生产线的绳子。一位美国老师傅不敢拉。',
'山姆·沃尔顿靠研究同行，把折扣店开遍了美国小镇。他最早学做买卖的地方，就在自己店铺的马路对面。',
'迪伊·霍克想让不同银行的卡在同一家店里都能用。偏有银行在机器上装了根钢钉，专门挡住对手的卡。',
'迪士尼兄弟让银幕上的角色替玩具厂招揽了顾客。轮到自己缺钱，哥哥请弟弟放一场只有一位客人的电影。',
'贝尔和沃森想让人隔着墙就能说话。贝尔明明听清了五个数，怎么偏说这一次不能算数？',
'霍顿家的玻璃厂后来接到六万英里的光纤订单。可最初让研究员凯克冲出实验室的玻璃丝，只有二十九米长。',
'弗林特将几家企业合并，办起了IBM的前身。半个世纪后，IBM还得想办法让三拨卖电脑的同事别在顾客门口打架。',
'张忠谋让没工厂的小公司也有机会造芯片。有个等不到回音的人写信来告状，他拨了回去。接电话的是黄仁勋。',
'飞利浦和ASM合办的光刻机厂，后来请买家一起出钱做研究。等了十几年，工程师拿着一部手机上了台。',
'乔布斯和伙伴们做的电脑，让小出版社在桌前就能排书。可他自己桌上的公司报告，却渐渐不再送来了。',
'安迪·贾西带队把网上存储和计算做成了按用量收费的生意。一家照片网站的程序突然替老板租来两百五十台电脑。',
'哈萨比斯和同伴创办的DeepMind加入谷歌后，参加了一场没人能上网查到答案的考试。',
'约翰·舒尔曼和同事请人试用ChatGPT，先收到满屏的对话截图。几个月后，一位律师也把截图交给了法官。',
'辉瑞的两位表兄弟靠卖驱虫药起家。近百年后，厂里一位老员工提议用一座制冰厂帮忙解决青霉素短缺的难题。',
'基因泰克和罗氏把一种新药送到各地。可当初，一位医生想请芭芭拉来试一试，她却只想去墨西哥度假。',
'因美纳接下了替英国公共医疗项目读出遗传信息的生意。顺着机器的来历往回找，会找到剑桥的一家酒馆。']
def dimensions(path):
    # Supply the actual size before download so that links deep into the book
    # stay in place even with a slow connection.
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
    return re.sub(r'\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+|credits\.md|README\.md|CITY\.md|BUSINESS-CIVILIZATION\.md|#[a-z0-9-]+)\)',
        lambda m:'<a href="'+(m[2].replace('.md','.html') if m[2].endswith('.md') else m[2])+'">'+m[1]+'</a>',esc(s))
def company_intro(body, number):
    """Read the opening blockquote, leaving figure captions in the story alone."""
    intro, lead, story = body.split('\n\n', 2)
    fields = []
    for paragraph in intro.split('\n>\n'):
        pair = re.fullmatch(r'> \*\*([^*]+)\*\*　(.+)', paragraph)
        if not pair:
            raise ValueError(f'Chapter {number}: malformed company introduction')
        fields.append(pair.groups())
    assert len(fields)==4 and fields[1][0] in ('创办人','创办者','创办经过'),number
    assert [key for key,_ in fields[2:]]==['企业文化','影响'],number
    assert all(re.search(r'〔\d+〕',value) for _,value in fields[1:]),number
    assert lead and not lead.startswith(('#','!','>')) and story.startswith('### '),number
    return fields,lead,story

def read():
    ms=(ROOT/'BOOK.md').read_text()
    chapter_text,rest=ms.split('<a name="conclusion"></a>')
    close,notes=rest.split('<a name="sources"></a>')
    chapters=re.split(r'<a name="chapter-(\d+)"></a>\s+## \d+　',chapter_text)[1:]
    notes=notes.split('<a name="notes-tech"></a>')[0]+'<a name="notes-1"></a>'+notes.split('<a name="notes-1"></a>')[1]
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
        company_intro(body,n)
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
def introduction(n):
    text=(ROOT/'BOOK.md').read_text()
    start,end,stop=('technology','opening',0) if n=='tech' else ('enterprise','chapter-1',1)
    front=text.split(f'<a name="{start}"></a>')[1].split(f'<a name="{end}"></a>')[0].strip()
    title,body=front.split('\n\n',1)
    title=title.split('　',1)[1]
    body=re.sub(r'<a name="(?:world|corridors|seaways|ecosystem|breakfast|bakery|partners)"></a>\s+','',body)
    refs=text.split(f'<a name="notes-{n}"></a>')[1].split(f'<a name="notes-{stop}"></a>')[0].strip().split('\n\n',1)[1]
    sources=re.findall(r'^〔(\d+)〕',refs,re.M)
    assert list(map(int,sources))==list(range(1,len(sources)+1))
    assert set(sources)==set(re.findall(r'〔(\d+)〕',body)) and sources
    return dict(n=n,title=title,body=body,company='技术与生活' if n=='tech' else '全球商业全景',refs=refs)

# Print the standalone chapter from the same source. Keep its inline evidence,
# links, diagrams and original captions alongside their respective scenes.
def civilization():
    md=(ROOT/'BUSINESS-CIVILIZATION.md').read_text()
    html=subprocess.run(['pandoc','--from=gfm+raw_html','--to=html5','--wrap=none'],
                        input=md,text=True,capture_output=True,check=True).stdout
    html=re.sub(r'href="BOOK\.md#','href="#',html)
    html=re.sub(r'href="([^":?#]+)\.md(?=[#"])',r'href="\1.html',html)
    html=re.sub(r'<h1[^>]*>(.*?)</h1>',r'<h2>\1</h2>',html)
    html=re.sub(r'(?:<p>)?<a id="(origin-[a-z0-9-]+|money-evolution)"></a>(?:</p>)?\s*<h2[^>]*>',
                r'<h2 id="\1" class="epoch">',html)
    html=html.replace('<p><strong>证据','<p class="evidence"><strong>证据')
    pics=[]
    def figure(match):
        attrs,caption=match.groups()
        path=re.search(r'src="([^"]+)"',attrs)[1]
        alt=re.search(r'alt="([^"]+)"',attrs)[1]
        w,h=dimensions(path)
        pics.append(path)
        overview=Path(path).stem in {'origins','civilization-resilience','money-evolution',
                                    'money-mechanism','war-trade-evidence','money-inclusion'}
        kind='historic overview' if overview else 'historic'
        return (f'<figure class="{kind}" id="history-img-{len(pics):02}">'
                f'<a class="art" href="{path}" aria-label="放大图像 · {alt}">'
                f'<img src="{path}" width="{w}" height="{h}" loading="lazy" alt="{alt}"></a>'
                f'<figcaption>{caption or alt}</figcaption></figure>')
    html=re.sub(r'<p>\s*<img\b([^>]*)>\s*</p>(?:\s*<p>(<em>.*?</em>.*?)</p>)?',figure,html)
    html=re.sub(r'</figcaption></figure>\s*<p>(<a [^>]*>原始详图</a>)</p>',
                r'　\1</figcaption></figure>',html)
    assert len(pics)==md.count('![') and pics
    anchors=re.findall(r'<h2 id="([^"]+)" class="epoch">',html)
    return ('<section id="opening" class="story history"><div class="overline">第二部　/　商业文明史'
            '　<a href="BUSINESS-CIVILIZATION.html">单独阅读序章 ↗</a></div>'+html+
            '<div class="tail"><a href="#enterprise">进入第三部 →</a><a href="#contents">目录 ↑</a></div></section>'),anchors

def front_contents(tech,anchors):
    topics=re.findall(r'^### (\d\d)　([^　]+)　',tech['body'],re.M)
    assert len(topics)==8
    labels=['钱的三种用处','谷物记账','亚述商队','古埃及远航','青铜时代的断裂','铸币','罗马之后','海上丝路',
            '北宋交子','赚钱与信仰','复式记账','宗教改革','合股远航','银行券','南海泡沫','富兰克林',
            '蒸汽机与铁路','证券市场','第一次世界大战','二战与重建','风险投资','黄金与法币','电子支付','云计算与人工智能']
    def pairs(items):
        return '<div class="pair-list">'+''.join(f'<a href="#{key}">{esc(title)}</a>' for key,title in items)+'</div>'
    return ('<h3><a href="#technology">一　哪些技术改变了普通人的一生？</a></h3>'+
            pairs([('tech-'+n,title) for n,title in topics]+[('tech-ai','人工智能坐在哪一排？')])+
            '<h3><a href="#opening">二　商业文明史</a></h3>'+pairs(zip(anchors,labels,strict=True)))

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
    book=json.loads((ROOT/CHAPTERS).read_text())
    parts={c['number']:title for part,title in zip(book['parts'],TITLES,strict=True) for c in part['chapters']}
    history,anchors=civilization()
    tech=introduction('tech')
    contents=front_contents(tech,anchors)
    records=[tech,introduction(0),*rows]
    for r in records:
        n=r['n']; name=esc(r['title']); co=esc(r['company']); count={}
        if n in parts:
            target=f'chapter-{n}'
            badge=f'{n:02}'
            overline=f'第 {n:02} 章　/　{esc(parts[n])}'
            toc.append(f'<li><a href="#{target}"><span>{badge}</span><b>{name}</b><small>{co}</small></a></li>')
        elif n=='tech':
            target,badge,overline='technology','一','第一部　/　技术与生活'
        else:
            target,badge,overline='enterprise','三','第三部　/　商业帝国'
        ref_label=f'第{n}章' if n in parts else f'第{badge}部'
        if n in parts:tiles.append(f'<li><a href="#plate-{n}"><img class="diagram" loading="lazy" src="{r["plate"]}" alt=""><img class="print-scene" loading="lazy" src="{r["cover"]}" alt=""><span>{n:02}　{co}　·　{LENSES[n-1]}</span><b>{esc(r["topic"])}</b></a></li>')
        seq=0
        chap=[f'<section class="story" id="{target}"><div class="overline">{overline}</div><h2>{name}</h2>']
        def ref(m):
            x=m[1]; count[x]=count.get(x,0)+1
            return f'<sup id="back-{n}-{x}-{count[x]}"><a href="#note-{n}-{x}" aria-label="{ref_label}注{x}">{x}</a></sup>'
        # Keep the last few paragraphs of a scene together when printing.
        story=r['body']
        if n in parts:
            fields,lead,story=company_intro(story,n)
            company,subtitle=map(esc,fields[0])
            chap.append(f'<div class="company-intro" role="group" aria-labelledby="company-{n}">'
                        f'<div id="company-{n}" class="company-title"><strong>{company}</strong> <span>{subtitle}</span></div><dl>')
            for label,value in fields[1:]:
                copy=re.sub(r'〔(\d+)〕',ref,esc(value))
                chap.append(f'<div><dt>{esc(label)}</dt><dd>{copy}</dd></div>')
            chap.append('</dl></div><p class="story-lead">'+esc(lead)+'</p>')
        lines=story.split('\n\n')
        start=max(len(lines)-4,1+max((i for i,line in enumerate(lines) if line.startswith(('### ','> '))),default=-1))
        for i,line in enumerate(lines):
            if i==start: chap.append('<div class="ending">')
            if line.startswith('### '):
                attr=''
                if n=='tech':
                    if re.match(r'### \d\d　',line): attr=f' id="tech-{line[4:6]}"'
                    elif line.startswith('### 人工智能'):attr=' id="tech-ai"'
                chap.append(f'<h3{attr}>'+esc(line[4:])+'</h3>')
            elif line.startswith('!['):
                alt,path=re.fullmatch(r'!\[(.*)\]\(([^)]+)\)',line).groups()
                plate=path.endswith('.svg')
                if not plate: seq+=1
                stem=Path(path).stem
                ident=f'scene-{n}-{seq}'
                if plate:
                    if not n: ident=trade_anchors.get(stem,stem)
                    else: ident=f'plate-{n}' if n in parts and stem==f'{n:02}' else stem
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
        if n=='tech':chapters.append(history)
        block=[f'<section class="notes" id="notes-{n}"><h3><a href="#{target}">{badge}　{name}</a></h3>']
        for line in r['refs'].strip().split('\n\n'):
            if line.startswith('[回到'):continue
            m=re.match(r'〔(\d+)〕(.*)',line,re.S)
            if m:
                x=m[1]
                jumps=' '.join(f'<a aria-label="回到{ref_label}引用{x}第{j}处" href="#back-{n}-{x}-{j}">↩{j if count[x]>1 else ""}</a>' for j in range(1,count[x]+1))
                block.append(f'<p id="note-{n}-{x}"><b>〔{x}〕</b>{inline(m[2])} <span class="jumps">{jumps}</span></p>')
            else:block.append('<p>'+inline(line)+'</p>')
        notes.append(''.join(block)+'</section>')
    after='<section id="conclusion" class="story"><h2>'+esc(closing[0][3:])+'</h2>'+''.join(f'<p>{esc(p)}</p>' for p in closing[1:])+'</section>'
    credit='<div id="sources"><h2>史料与图像</h2>'+''.join(f'<p>{inline(p)}</p>' for p in about[1:])+'</div>'
    css=(ROOT/'site/reader.css').read_text()
    viewer=(ROOT/'site/reader.js').read_text()
    top=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>图解商业帝国 · 技术、商业文明史与二十个企业故事</title><style>{css}</style></head>
<body><nav aria-label="阅读"><div><a href="index.html">图解商业帝国</a><a href="#contents">目录</a><a href="#plates">看图</a><a href="#sources">史料</a><a href="{PDF}" download>PDF ↓</a></div></nav>
<main><article class="prose">
<header class="cover"><h1>图解商业帝国</h1>
<p>从一杯干净的水到一张跨海的照片，谁让陌生人一起做成了这些事？</p>
<img src="history/civilization/book/narratives/art/cover.jpg" width="1122" height="1402" alt="两个时代的手艺人隔桌相望，背后是飞轮，桌上是晶圆。跨时代想象画。">
<div class="begin"><a href="#technology">一　技术与生活</a><a href="#opening">二　商业文明史</a><a href="#enterprise">三　企业故事</a><a href="#world">全球商业全景　→</a><a href="#networks">产业关系图　→</a></div></header>
<section id="contents"><h2><a href="#plates" class="index-link">图解索引</a>目录</h2>{contents}<div class="company-index"><h2><a href="#enterprise">三　企业和它改变的生活</a></h2><div class="contents-maps"><a href="#world">全球全景</a>　<a href="#corridors">贸易流向</a>　<a href="#ecosystem">行业分工</a>　<a href="#seaways">海运</a></div><ol>{''.join(toc)}<li><a href="#conclusion"><span>终</span><b>回到鸭塘边</b></a></li></ol></div></section>'''
    atlas=('<section id="plates"><h2>从一张图读起</h2>'
           '<p><a href="#world">全球商业全景</a>　<a href="#networks">企业产业关系图</a>　<a href="#bakery">面包店的账期</a>　<a href="#partners">芯片伙伴</a></p><p>每幅图都能放大。点标题回到事情发生的那一刻。</p>'
           '<ul>'+''.join(tiles[:10])+'</ul>'
           '<h2 class="continuation">从一张图读起</h2><ul>'+''.join(tiles[10:])+'</ul>'
           '<a href="#contents">回到目录 ↑</a></section>')
    lightbox=f'''<dialog id="viewer" aria-label="看图"><div class="viewerbar"><button type="button" class="close">关闭</button><output aria-live="polite"></output><button type="button" class="zoom">放大</button></div>
<div class="frame"><img src="{rows[0]['cover']}" alt=""></div><div class="caption"></div><div class="viewerbar"><button type="button" class="prev">上一幅</button><a class="return" href="#contents">到这段故事</a><button type="button" class="next">下一幅</button></div></dialog><script>{viewer}</script>'''
    back='<footer><a href="#contents">回到目录</a><a href="PRINT.html">300页资料册</a><a href="index.html#featured">63家企业档案</a></footer>'
    (out/'BOOK.html').write_text(top+''.join(chapters)+after+credit+''.join(notes)+network_index+atlas+back+'</article></main>'+lightbox+'</body></html>')
    print('Story edition:',len(rows),'chapters,',sum(len(re.findall(r"^〔",r["refs"],re.M)) for r in records),'notes')
if __name__=='__main__':build(ROOT)
