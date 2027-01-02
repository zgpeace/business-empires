"""Curated 300-page reading edition. Each spread reuses a named research source.

No external runtime assets, no invented company metrics. The abridging function
chooses complete clauses and links the unabridged file; selected evidence is
not a replacement for the underlying source or its date / scope.
"""
from pathlib import Path
import json,re,os
from html import escape
from generate_book_refinement import get_turns, get_plates

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'history/civilization/book'
DATA=json.loads((ROOT/'history/civilization50.json').read_text())
CLASSIC=json.loads((ROOT/'history/civilization/deep/classic-stories.json').read_text())
F={c['slug']:c for g in DATA['groups'] for c in g['companies']}
E={c['slug']:c for c in DATA['portfolio']['extensions']}
R={r['slug']:r for r in DATA['ranking']['rows']}
S={s['slug']:s for s in CLASSIC['stories']+DATA['selection']['newStories']}
ED={}
for l in (DIR/'expanded-editorial.txt').read_text().splitlines():
    if l and not l.startswith('#'):
        slug,comment,growth,products=l.split('|');ED[slug]={'comment':comment,'growth':growth,'products':products.split(',')}
assert len(ED)==20
TURNS=get_turns()
PLATES=get_plates()
SITE='https://zgpeace.github.io/business-empires/'
def esc(x):return escape(str(x),quote=True)
def p(s,cls=''):return f'<p class="{cls}">{esc(s)}</p>' if s else ''
def h(s):return f'<h2>{esc(s)}</h2>'
def a(s,url):return f'<a href="{esc(url)}">{esc(s)}</a>'
def path_html(path):return path.replace('.md','.html')
def block(label,s):return h(label)+p(s) if s else ''
def fig(path,caption,cls='expanded-image'):
    return f'<figure class="{cls}"><img src="{esc(path)}" alt="{esc(caption)}"><figcaption>{esc(caption)}</figcaption></figure>'
def read(path):
    return (ROOT/path.split('#')[0]).read_text() if path and (ROOT/path.split('#')[0]).is_file() else ''
def norm(s):
    s=re.sub(r'!\[[^\]]*\]\([^)]*\)','',s)
    s=re.sub(r'<[^>]*>','',s)
    s=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',s)
    return re.sub(r'\s+',' ',s.replace('**','').replace('*','').replace('`','')).strip()
def weight(s):return sum(1 if ord(ch)>127 else .55 for ch in s)
def abridge(s,limit):
    """Retain a contiguous sequence of whole sentences / clauses, not isolated numbers."""
    s=norm(s)
    if weight(s)<=limit:return s
    units=re.findall(r'[^。！？；]+[。！？；]?|[。！？；]',s)
    out=''
    for u in units:
        if weight(out+u)>limit:break
        out+=u
    if out:
        return out.rstrip('；')+('。' if out.endswith('；') else '')
    # A very long first sentence is kept only when no sensible shorter clause exists.
    # Use comma-separated clauses, preserving a marker that further context is in the linked original.
    m=re.split(r'(?<=[，、：])',s)
    out=''
    for u in m:
        if weight(out+u)>limit:break
        out+=u
    return out.rstrip('，、：')+'……（详见原文）' if out else '详见原文所列完整数据及口径。'
def refs(t):
    seen=set();out=[]
    for label,url in re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',t):
        if url not in seen and not label.lower().startswith('http'):
            out.append((norm(label),url));seen.add(url)
    return out
def evidence(pairs,full_label,full_path,limit=2):
    links=[a(abridge(label,35),url) for label,url in pairs[:limit]]
    if full_path:links.append(a(full_label,path_html(full_path)))
    return '<p class="source-strip"><b>查证与完整故事：</b>'+' · '.join(links)+'</p>'
def fields(s):
    out={}
    for line in s.splitlines():
        m=re.match(r'^\s*(?:- )?\*\*([^*]+?)[：:]\*\*\s*(.*)',line)
        if m and m[2]:out[m[1].strip()]=m[2].strip()
    return out
def get_field(d,*keys):
    for key in keys:
        for k,v in d.items():
            if k==key or k.startswith(key):return v
    return ''
def section(t,heading):
    m=re.search(r'^([#]{2,4}) '+re.escape(heading)+r'[^\n]*\n(.*?)(?=^#{2,'+str(4)+r'} |\Z)',t,re.M|re.S)
    return m[2].strip() if m else ''
def headed(t):
    return [(m[1],m[2].strip()) for m in re.finditer(r'^#{2,4} ([^\n]+)\n(.*?)(?=^#{2,4} |\Z)',t,re.M|re.S)]
def origin_pages(page):
    titles=['泥板上的第一笔财富','商队出发前先记账','女法老的远洋贸易','青铜时代的断裂','铸币怎样降低交换成本','罗马之后，陶器为何变少','海洋贸易与泉州港','交子：比铁钱更轻的信用','中世纪：赚钱是罪吗？','复式记账：让账本能核查','宗教改革与日常工作','远洋公司、股份与殖民','银行券：承诺如何流通','南海泡沫：价格不是价值','富兰克林：勤勉与财富','发明怎样进入工厂','证券市场与公开规则','第一次世界大战与贸易断裂','第二次世界大战与制度重建','风险投资：资金与不确定性','黄金、法币与购买力','数字支付：钱在哪里？','从服务器到人工智能']
    text=read('BUSINESS-CIVILIZATION.md')
    entries=list(re.finditer(r'^## (\d\d)｜([^\n]+)\n([\s\S]*?)(?=^## |\Z)',text,re.M))
    assert len(entries)==23
    for i,m in enumerate(entries,1):
        raw=m[3]; d=fields(raw); first=next(iter(re.finditer(r'!\[([^\]]*)\]\(([^)]+)\)',raw)))
        # opening paragraphs, after illustration provenance, before the dilemma.
        opening=[]
        for para in raw[:raw.find('**问题与选择：**')].split('\n\n'):
            if para and not para.lstrip().startswith(('**','!','*','<','[','|','-')):opening.append(para)
        story=abridge(' '.join(opening),210)
        choice=abridge(get_field(d,'问题与选择'),145)
        value=abridge(get_field(d,'为什么重要'),100)
        risk=abridge(get_field(d,'另一面与不确定性'),155)
        source=refs(get_field(d,'证据与延伸'))
        assert story and choice and value and risk and source,(i,d.keys())
        meta=m[2].split('：',1)[0]
        place=norm(get_field(d,'地点'))
        if i==6:
            story='罗马帝国的道路、港口、税收和市场支持远距离贸易，普通家户也能买到外地工匠批量生产的陶器。五世纪西部政权瓦解，部分地区远途贸易和专业制造萎缩。学者Bryan Ward-Perkins通过陶器等考古材料说明日用品供应变差。476年是政治标志，不是经济变化的单一时点。'
        if i==19:
            story='战后工厂即使修好机器，也需要电力、铁路、港口、原料、劳动力和消费者。1944年44国代表在布雷顿森林商议国际货币合作。1947年世界银行向法国提供首笔2.5亿美元重建贷款；23个缔约方参与首轮GATT安排，1948年生效；同年美国启动马歇尔计划。'
        if i==21:
            story='金属兑换曾使银行券与黄金联系。英国1931年退出金本位。1944年布雷顿森林体系设计固定但可调整的汇率关系，美元对外国官方持有者按每盎司35美元兑换黄金。1971年美国暂停兑换，固定汇率体系逐步瓦解。现代法定货币并不承诺固定比例兑金，但仍用于支付、缴税和偿债。'
        if i==22:
            risk='电子化不保证人人可用，有网络故障、账户冻结、诈骗和隐私成本。加密资产波动、稳定币储备与脱锚也带来风险。BIS 2024年调查中，93家受访央行有85家探索零售或批发CBDC，占91%；探索不等于发行或普及。'
        body=f'<div class="kicker">商业文明史 · {i:02d}/23</div><h1>{esc(titles[i-1])}</h1><div class="meta">{esc(meta)}｜{esc(place)}</div>'+fig(first[2],abridge(first[1],110),'origin-photo')+p(story)+block('问题与选择',choice)+block('为什么改变商业',value)+block('反例与不确定性',risk)+evidence(source,'完整历史、图源与全部证据','BUSINESS-CIVILIZATION.md',1)
        page('origins-case-'+str(i),'序章 · '+titles[i-1],body,'exp-origin')
    return len(entries)

# The three biographies absent from the original core-50 founders index have official
# documentary sources, selected and paraphrased for this edition.
NEW_PEOPLE={
'67-toyota':dict(english='Toyota Motor Corporation',origin='1937年，日本；早期汽车事业源于丰田自动织机',founders='丰田喜一郎 Kiichiro Toyoda；丰田佐吉 Sakichi Toyoda（前身织机事业）；大野耐一 Taiichi Ohno（后续生产系统）',bio='丰田喜一郎在父亲创办的织机制造事业基础上开展本土汽车研发。1933年建立汽车部门，1937年汽车公司独立成立，1941年出任总裁。',source='https://global.toyota/en/newsroom/corporate/23493360.html',source2='https://global.toyota/pages/global_toyota/ir/library/annual/2021_001_integrated_en.pdf#page=6'),
'32-walmart':dict(english='Walmart Inc.',origin='1962年首家折扣店，美国阿肯色州罗杰斯；1969年公司注册',founders='山姆·沃尔顿 Sam M. Walton（创办者）；早期零售及门店运营团队',bio='沃尔顿1945年在阿肯色州纽波特经营Ben Franklin加盟杂货店，随后发展小镇零售事业，1962年44岁时开设首家沃尔玛。1970年上市融资支持扩张。',source='https://corporate.walmart.com/about/sam-walton',source2='https://corporate.walmart.com/content/dam/corporate/documents/press-center/walmart-releases-2019-annual-report-and-proxy-statement/walmart-2019-ar.pdf#page=13'),
'16-disney':dict(english='The Walt Disney Company',origin='1923年10月16日；美国洛杉矶',founders='沃尔特·迪士尼 Walt Disney；罗伊·迪士尼 Roy O. Disney',bio='1923年沃尔特签订早期动画发行合同，与罗伊建立合作经营的工作室，制作Alice Comedies等默片动画。创作与经营分工使创意能形成可持续的制作事业。',source='https://thewaltdisneycompany.com/news/disney100-anniversary-disney-contract/')
}
def people(s):return F.get(s,{}).get('people') or NEW_PEOPLE.get(s,{})
def company(s):return F.get(s,E.get(s,{}))
def current(s):
    v=company(s)
    return v.get('current',v)
def relative(parent,path):
    return os.path.normpath(str(Path(parent).parent/path)).replace(os.sep,'/')
def local_figure(text,path):
    for m in re.finditer(r'!\[([^\]]*)\]\(([^)]+)\)',text):
        if not m[2].startswith(('http://','https://')):
            return relative(path,m[2]),norm(m[1])
    return None
def product_sections(path):
    t=read(path)
    out={}
    for m in re.finditer(r'^## (\d+)(?:\s*·\s*|\.\s+)([^\n]+)\n(.*?)(?=^## |\Z)',t,re.M|re.S):
        out[str(int(m[1]))]=(m[2],m[3])
    return out
CUSTOM={
('corning','fiber'):dict(title='低损耗光纤｜玻璃成为远程通信通道',image='history/civilization/corning.svg',background='20世纪60年代，光通信仍受玻璃吸收与散射限制。玻璃中的信号损耗过大，长距离后接收端难以解读。',growth='高锟等提出低损耗通信光纤的可行方向。1970年康宁团队通过材料与制造控制达到当时关键损耗目标；后来光源、放大、连接、运营商建设与协议共同推动光纤网络普及。',data='1970年样本约16—17 dB/km，低于当时约20 dB/km目标；为实验历史口径，不是现代光网指标。',competition='比较同距离、速率、可靠性和安装维护总成本；其他光纤与线缆制造商、铜缆和无线均解决部分传输场景。形成网络需许多企业与标准。',refs=[('康宁低损耗光纤历史','https://www.corning.com/optical-communications/worldwide/en/home/products/fiber/optical-fiber-innovation.html')],path='history/civilization/corning.md'),
('corning','display'):dict(title='融合拉制显示玻璃｜把薄片做平',image='history/civilization/book/figures/corning-display-glass.svg',background='显示电路需要平整、热稳定且高质量的基板。玻璃过厚或表面瑕疵会损害显示器制造与良率。早期平板显示产业需要不同于普通玻璃的材料。',growth='1964年康宁开发融合溢流工艺，让两股熔融玻璃从槽的两侧流下并接合成薄片。起初用于其他平板用途；1980年代为LCD研发团队提供特种玻璃基板，逐步形成大规模制造平台。',data='1964年工艺研发、1980年代LCD应用为公司历史记录；不将显示事业总销售额算作某一玻璃产品收入。',competition='其他玻璃生产路线（包括浮法等）及替代基板的适用性各异。按尺寸、厚度偏差、热稳定、光学瑕疵、良率与客户工艺共同核验。',refs=[('康宁LCD玻璃历史','https://www.corning.com/worldwide/en/innovation/the-glass-age/science-of-glass/enabling-the-lcd-industry.html'),('融合拉制工艺历史','https://www.corning.com/au/en/products/display-glass/our-legacy--archive/formed-in-air.html')],path='history/civilization/corning.md'),
('corning','cover'):dict(title='Gorilla Glass｜玻璃盖板怎样更耐损伤',image='history/civilization/book/figures/corning-cover-glass.svg',background='手持设备需要轻薄、透明、能承受日常接触的盖板。普通玻璃易受缺陷和冲击影响。',growth='康宁早在1961年研究Chemcor强化玻璃，后来重新调整配方与成形兼容性。2007年Gorilla Glass进入手机等电子设备应用；离子交换产生表面压应力，工艺、尺寸、成本与结构设计共同决定耐损伤能力。',data='1961年Chemcor、2007年商品化节点见官方历史。没有可比独立测试时不使用宣传中的性能倍数；强化不代表不会碎。',competition='与其他强化玻璃、盖板材料或保护方案比较同厚度、跌落条件、耐磨、透明度、整机设计、成品率与维修成本，而不是只看一种实验。',refs=[('康宁强化玻璃FAQ','https://www.corning.com/gorillaglass/worldwide/en/faqs.html'),('强化玻璃历史','https://www.corning.com/worldwide/en/innovation/materials-science/glass/history-strengthening-glass.html')],path='history/civilization/corning.md'),
('02-google','alphafold'):dict(title='AlphaFold 3｜不只预测蛋白质',image='history/civilization/book/figures/google-alphafold-mechanism.svg',background='实验结构生物学是可靠证据的关键，但逐个目标进行实验需要时间、设备与专业技能。预测结构可以帮助科研团队形成需要验证的假设。',growth='2018年AlphaFold在CASP13中领先，2020年AlphaFold 2在CASP14展现突破。2024年5月Google DeepMind与Isomorphic Labs共同发布AlphaFold 3，并在Nature发表研究；模型扩展到蛋白质与DNA、RNA、小分子等的联合结构预测。',data='2024年论文和同年诺贝尔化学奖（Hassabis、Jumper与David Baker分享相关成就）；诺奖不是单独授予AlphaFold 3，更不是药物获批或营收数据。',competition='实验测定、Rosetta等计算方法和其他研究团队各有用途。用独立结构、适用域、误差和实验确认评价模型，不把预测等同临床疗效。',refs=[('Nature 原论文','https://doi.org/10.1038/s41586-024-07487-w'),('2024年官方发布','https://blog.google/innovation-and-ai/products/google-deepmind-isomorphic-alphafold-3-ai-model/'),('诺贝尔奖公告','https://www.nobelprize.org/prizes/chemistry/2024/press-release/')],path='history/civilization/ai-frontier.md#google-deepmind')
}
def product_path(slug):
    v=company(slug)
    for pth in [v.get('productPath',''),v.get('products',''),'products/'+slug+'.md','history/civilization/companies/'+slug+'-products.md']:
        if pth.endswith('.md') and (ROOT/pth).is_file():return pth
    return ''
def product(page,c,num,order):
    slug=c['slug']; label=f'{c["number"]:02d} · {c["short"]} · 产品{order}'
    x=CUSTOM.get((slug,num))
    if x:
        title=x['title'];image=x['image'];caption='原创技术机制或科学场景示意；不是实拍、精确工程图或临床结果。'
        background,growth,data,competition=x['background'],x['growth'],x['data'],x['competition']
        sources=x['refs'];full=x['path'];intro=''
    else:
        path=product_path(slug); found=product_sections(path)
        assert num in found,(slug,num,found.keys())
        title,t=found[num];d=fields(t)
        background=get_field(d,'背景与选择','背景')
        growth=get_field(d,'成长故事','为什么选这条路线','如何走向规模化')
        if '成长故事' not in d:
            growth+=' '+get_field(d,'发展里程碑与关键选择')
        data=get_field(d,'关键数据','关键时间点与证据')
        competition=get_field(d,'竞争对手与验证','竞争对照','可量化验收')
        if '竞争对照' in d:
            competition+=' '+get_field(d,'可量化验收')
        xfig=local_figure(t,path)
        if not xfig:
            missing={
              ('32-walmart','1'):'walmart-discount.svg',('32-walmart','4'):'walmart-pickup.svg',
              ('16-disney','2'):'disney-feature.svg',('16-disney','5'):'disney-stream.svg',
              ('02-google','2'):'google-ads.svg',('52-openai','2'):'openai-gpt.svg'}
            xfig=('history/civilization/book/figures/'+missing[(slug,num)],title+'机制示意')
        assert xfig,(slug,num)
        image,caption=xfig
        caption='原创产品图解：'+caption+'。完整图源与关键数据见本页来源。'
        intro=get_field(d,'场景引入')
        sources=refs(get_field(d,'参阅资料') or t)
        full=path+'#p'+str(int(num)).zfill(2)
        assert background and growth and data and competition,(slug,num,list(d))
    if slug=='01-amazon':
        if num=='5':
            growth='2006年3月14日首发，HTTP/API按容量和流量计费。此后增加版本、生命周期、加密与复制；2012年Glacier用于归档，2018年Intelligent-Tiering按访问分层，2020年强一致读取，2023年Express One Zone降低延迟。2026年元数据等工具支持数据湖及AI管道。统一接口降低开发成本，但迁出与权限误配仍有风险。'
            competition='早期替代是自购NAS、SAN、FTP；现在有Azure Blob、Google Cloud Storage、Cloudflare R2、MinIO。对象存储不等于块盘或POSIX。按相同耐久目标比较90天存储、读取、迁出总成本、权限和P95延迟。'
        if num=='6':
            growth='2006年8月25日首发，Linux小实例beta按小时租。2008年EBS补足持久存储，2009年自动伸缩、负载均衡及VPC补齐生产系统。Spot、预留和Savings Plans改变支付；2017年Nitro卸载部分虚拟化功能，2018年Graviton后自研芯片覆盖工作负载。2026年扩展至训练、推理、裸金属及Outposts。'
        if num=='8':
            growth='2014年11月re:Invent预览，2015年正式可用；增加语言、API Gateway、队列。2018年常规最大运行时长升至15分钟，随后Provisioned Concurrency缓解部分冷启动，2020年支持容器镜像，2022年SnapStart改善启动，2025年Durable Functions探索长流程。持续高负荷或长任务可能更适合容器/实例。'
    key=f'{c["number"]}-{order}'
    plate=PLATES.get(key)
    if plate:
        image=plate['image'];caption=plate['desc']
        sources=[('图解依据',plate['source'])]+[(lab,url) for lab,url in sources if url!=plate['source']]
    # Preserve the product's date and scope; long details are linked, not silently
    # turned into claim fragments without qualification.
    body=f'<div class="kicker">核心产品 · {order}/3</div><h1>{esc(title)}</h1>'+fig(image,abridge(caption,110),'product-figure wide-plate' if plate else 'product-figure')
    if intro:body+=p(abridge(intro,80),'lead')
    body+=block('为什么做',abridge(background,115))+block('怎样一步步做大',abridge(growth,210))+block('关键数据与口径',abridge(data,145))+block('竞争与可验证选择',abridge(competition,140))
    body+=evidence(sources,'完整产品、各节点与来源',full,2)
    page(f'product-{c["number"]}-{order}',label,body,'exp-product')

def timeline(case):
    seg=section(case,'关键时间点')
    rows=[]
    for line in seg.splitlines():
        if line.startswith('- '):
            s=norm(line[2:])
            if '最新核对节点' not in s: rows.append(s)
    return rows[:8]
def narrative_snippet(case,slug):
    # use a genuinely distinct case section, avoiding introductory duplication
    body=case.split('## 案例正文',1)[-1]
    body=re.split(r'^## (?:公司档案|拳头产品与竞争对手|重量级产品成长史|企业文化)',body,maxsplit=1,flags=re.M)[0]
    paras=[norm(x) for x in body.split('\n\n') if x and not x.lstrip().startswith(('#','[','!','*','-','<','|'))]
    paras=[p for p in paras if weight(p)>38]
    return abridge(' '.join(paras[-2:] or paras),185)
def founder_page(page,c):
    slug=c['slug']; person=people(slug);ed=ED[slug]
    assert person,slug
    rs=[('人物档案与公司史',person.get('source',R[slug]['source']))]
    if person.get('source2'):rs.append(('补充史料',person['source2']))
    body=f'<div class="kicker">人物与决策</div><h1>{esc(c["short"])}：谁把知识变成了事业？</h1><div class="meta">{esc(person.get("english",""))} · {esc(person.get("origin",""))}</div>'
    body+=block('关键人物与角色',person.get('founders',''))+block('创业之前的经历',person.get('bio',''))
    if person.get('story'):body+=block('历史转折',abridge(person['story'],185))
    body+=block('这段生涯为什么重要',ed['comment'])
    if person.get('lesson'):body+=p(person['lesson'],'lead')
    body+=evidence(rs,'查阅原企业人物研究',person.get('path') or R[slug]['path'],2)
    page(f'people-{c["number"]}',f'{c["number"]:02d} · {c["short"]} · 人物',body,'exp-people')
def growth_page(page,c):
    slug=c['slug'];path=R[slug]['path'];case=read(path);rows=timeline(case)
    n=c['number'];r=TURNS[n]
    body=f'<div class="kicker">历史分水岭 · {esc(c["short"])}</div><h1>{esc(r["title"])}</h1>'
    body+=block('当时的压力',r['pressure'])+block('关键动作与证据',r['choice'])+block('结果与代价',r['outcome'])
    if rows:
        # A few representative nodes retain the chronology without replacing the story.
        chosen=[rows[i] for i in sorted(set([0,len(rows)//2,len(rows)-1]))]
        body+=h('成长时间点')+'<ol class="timeline-book compact-timeline">'+''.join('<li>'+esc(abridge(x,78))+'</li>' for x in chosen)+'</ol>'
    else:
        body+=p('历史时段：'+c['year'],'note')
    body+=evidence([(r['source'],r['url'])],'完整案例与成长时间线',path)
    body+=p('另读：'+c['short']+'的三个核心产品（下一页起）。','note')
    page(f'growth-{n}',f'{n:02d} · {c["short"]} · 成长',body,'exp-growth')
def market_page(page,c):
    slug=c['slug'];st=S[slug];r=R[slug];cur=current(slug);f=company(slug);case=read(r['path'])
    body=f'<div class="kicker">经营模式与竞争</div><h1>{esc(c["short"])}究竟靠什么经营？</h1>'
    body+=block('经营能力',abridge(cur.get('business','')+'。'+cur.get('products',''),180))
    body+=block('最近核实的经营节点（档案快照）',abridge(cur.get('latest',''),175))
    if cur.get('checked'):body+=p('原档案核对日期：'+cur['checked']+'。不是本版重新查得的最新财报。','note')
    if cur.get('note'):body+=p(abridge(cur['note'],140),'note')
    comp=case.split('## 拳头产品与竞争对手',1)[-1].split('\n## ',1)[0] if '## 拳头产品与竞争对手' in case else ''
    rows=[l for l in comp.splitlines() if l.startswith('|') and not ('---' in l or '产品或业务' in l)]
    if rows:
        out=[]
        for l in rows[:3]:
            cells=[norm(x) for x in l.strip().strip('|').split('|')]
            if len(cells)>=2:
                out.append('<li><b>'+esc(abridge(cells[0],35))+'</b> — '+esc(abridge('；'.join(cells[1:]),100))+'</li>')
        body+=h('同一任务的替代方案')+'<ul class="compare-book">'+''.join(out)+'</ul>'
    else:body+=block('竞争与共同创新',abridge(r['counterexample'],160))
    body+=block('文明影响与归因边界',abridge(r['reason'],130)+' '+abridge(r['counterexample'],135))
    body+=evidence([('该经营节点原始资料',cur.get('source',r['source']))] if cur.get('source',r['source']) else [],'经营、产品与竞争完整档案',r['currentPath'])
    page(f'market-{c["number"]}',f'{c["number"]:02d} · {c["short"]} · 经营',body,'exp-market')
def salary_rows(t):
    sections=headed(t);arr=[]
    for title,s in sections:
        if not (title.startswith('美国薪酬') or title.startswith('中国大陆薪酬')):continue
        region='美国' if title.startswith('美国') else '中国大陆'
        rows=[]
        for l in s.splitlines():
            if not l.startswith('|'):continue
            cells=[norm(x) for x in l.strip().strip('|').split('|')]
            if len(cells)<10 or '岗位' in cells[0] or '---' in cells[0]:continue
            role,place,base,bonus,stock,tc,other,unit,annual,evidence_text=cells[:10]
            values=[]
            for k,v in [('底薪',base),('奖金',bonus),('股票',stock),('TC',tc),('其他原报价',other)]:
                if v not in ('—','-','未披露','不适用','未核实',''):values.append(k+' '+v)
            if not values:continue
            # Include source/measure and unit. Do not annualize or convert currency.
            source=abridge(evidence_text,60)
            row=(role+'｜'+place+'｜'+'；'.join(values)+' '+unit+'；'+source)
            if weight(row)<=170:rows.append(row)
            if len(rows)==2:break
        arr.append((region,rows))
    return arr
def employee_page(page,c):
    slug=c['slug'];f=company(slug);r=R[slug]
    culture_path=f.get('culture','');pay_path=f.get('pay','')
    culture=read(culture_path);pay=read(pay_path)
    body=f'<div class="kicker">员工与组织</div><h1>{esc(c["short"])}：谁在把事情做成？</h1>'
    if not culture:
        body+=block('人才与组织的历史证据','康宁历史档案显示玻璃化学、光学、工艺与测试团队长期协作。不同研究、生产、销售和现场工程岗位的工作性质并不相同；公司成功不能证明所有员工工作体验相同。')
        body+=block('薪酬、福利和晋升','原康宁深研档案尚无可核实的中美分职级薪酬、平均工作强度及平均晋升时间。没有数据不等于工资低或晋升慢；须先区分当地法人、研究与制造岗位、公开招聘的工资口径。')
        body+=p('对员工的真实影响应同时看技能积累、职业健康、稳定性、劳动强度与选择权。','lead')+evidence([('康宁官方创新史','https://www.corning.com/in/en/innovation/culture-of-innovation/the-history-of-corning-innovation.html')],'原档案与证据边界',r['path'])
    elif '#culture' in culture_path:
        d=fields(culture)
        for lab,k,lim in [('组织与工作特征','组织发展和工作特征',135),('成长机会','可能的好处',95),('压力与风险','可能的压力',95),('晋升条件与难度','晋升级别与难度',140)]:
            body+=block(lab,abridge(get_field(d,k),lim))
        rows=[]
        for line in pay.splitlines():
            if line.startswith(('| 美国 |','| 中国 |')):
                cells=[norm(x) for x in line.strip('|').split('|')]
                rows.append('<li><b>'+esc(cells[0])+'</b>：'+esc(abridge(cells[1],125))+'</li>')
        body+=h('公开招募样本（非统一薪档）')+'<ul class="compare-book">'+''.join(rows)+'</ul>'
        body+=p('工资、奖金和福利资格分开；实际工时、晋升率或平均时间无证据不推算。','note')+evidence(refs(get_field(d,'核查招聘与员工资料')),'完整人员与薪酬资料',pay_path)
    else:
        heads=headed(culture)
        def find(prefix):
            return next((norm(s) for t,s in heads if t.startswith(prefix)),'')
        for prefix,label,lim in [('企业文化','文化如何改变工作',125),('对员工好的地方','成长与福利',100),('晋升级别','晋升与职系',125),('对员工不利','压力及限制',115)]:
            body+=block(label,abridge(find(prefix),lim))
        arr=salary_rows(pay)
        body+=h('中美公开薪酬片段（原档案）')
        if arr:
            for region,rows in arr:
                body+=f'<h3>{region}</h3>'+('<ul class="compare-book">'+''.join('<li>'+esc(row)+'</li>' for row in rows[:1])+'</ul>' if rows else p('没有适合本页转述的可比公开样本，见完整档案。','note'))
        else:body+=p('原档案不支持以现代统一薪档或平均晋升时间描述该历史主体。')
        body+=p('样本不保证个人收入；岗位、地区、税务、奖金与股票归属口径不同；不凭样本推断平均晋升时间或工时。','note')
        body+='<p class="source-strip">'+a('完整文化与晋升资料',path_html(culture_path))+' · '+a('各职级薪酬、福利和来源',path_html(pay_path))+'</p>'
    page(f'employee-{c["number"]}',f'{c["number"]:02d} · {c["short"]} · 员工',body,'exp-employee')

def expand_chapter(page,c):
    founder_page(page,c);growth_page(page,c)
    for order,num in enumerate(ED[c['slug']]['products'],1):product(page,c,num,order)
    market_page(page,c);employee_page(page,c)
    return 7

def profiles(page,chapters):
    core={c['slug'] for c in chapters}
    byfamily=[]
    for g in DATA['selection']['groups']:
        slugs=[slug for slug in g['slugs'] if slug not in core]
        if slugs:byfamily.append((g,slugs))
    # two genuine reference directories that are useful as jumping-off points;
    # the 43 profile pages follow in exactly the listed order.
    page('profiles-1','其他43家 · 目录（上）','PROFILE-TOC-1','exp-profiles-toc')
    page('profiles-2','其他43家 · 目录（下）','PROFILE-TOC-2','exp-profiles-toc')
    for g,slugs in byfamily:
        for slug in slugs:
            r=R[slug];st=S[slug];cur=current(slug);person=people(slug);source=r['source']
            source_pairs=[('历史场景原依据',st['sceneSource']),('原研究主要来源',source)]
            name=r['name']
            body=f'<div class="kicker">{esc(g["title"])} · 精选企业档案</div><h1>{esc(name)}</h1><div class="meta">{esc(st.get("year",r["pivot"]))}｜{esc(r["pivot"])}</div>'+fig(st['sceneImage'],abridge(st['sceneKind']+'：'+st['sceneCaption'],110),'profile-photo')
            if person:body+=p(abridge(person.get('founders','')+'。'+person.get('origin',''),92),'meta')
            elif st.get('actors'):body+=p(abridge(st['actors'],70),'meta')
            body+=block(st.get('title','关键故事'),abridge(st['story'],165))
            if st.get('steps'):body+=p(abridge(st['steps'],100))
            body+=block('为什么影响现代生活',abridge(r['reason'],115))
            if cur.get('latest'):body+=block('经营／历史证据',abridge(cur['latest'],105))
            body+=block('边界与反例',abridge(r['counterexample'],90))
            body+=evidence(source_pairs,'完整企业研究',r['path'],1)
            page('profile-'+slug,'精选 · '+name,body,'exp-profile')
    assert sum(len(x) for _,x in byfamily)==43
    return byfamily

EXTRA_CSS="""
.exp-origin h1,.exp-product h1,.exp-profile h1,.exp-growth h1,.exp-people h1,.exp-market h1,.exp-employee h1{font-size:20pt;margin-bottom:2.5mm}
.exp-origin h2,.exp-product h2,.exp-profile h2,.exp-market h2,.exp-employee h2,.exp-growth h2,.exp-people h2{font-size:12pt;margin:2mm 0 1mm}
.exp-origin p,.exp-product p,.exp-profile p,.exp-market p,.exp-employee p{font-size:10.5pt;line-height:1.55;margin:0 0 1.7mm}
.exp-origin .meta,.exp-profile .meta,.exp-product .meta{font-family:inherit;font-size:9pt;margin:0 0 2mm}
.exp-origin .kicker,.exp-profile .kicker,.exp-product .kicker,.exp-people .kicker,.exp-growth .kicker,.exp-market .kicker,.exp-employee .kicker{font-size:10pt;margin-bottom:2mm}
.exp-origin figure,.exp-profile figure,.exp-product figure{margin:2mm 0}
.origin-photo img,.profile-photo img,.product-figure img{display:block;width:100%;object-fit:contain;background:#f5f5f7;border-radius:2mm}
.origin-photo img{height:55mm}#origins-case-6 .origin-photo img,#origins-case-19 .origin-photo img,#origins-case-21 .origin-photo img,#origins-case-22 .origin-photo img{height:52mm}.profile-photo img{height:60mm}.product-figure img{height:auto;max-height:61mm;object-fit:contain;border:.2mm solid #d8dce1;background:#fff}
.origin-photo figcaption,.profile-photo figcaption,.product-figure figcaption{font-size:7.8pt;line-height:1.4}
#product-15-1 .product-figure img,#product-15-2 .product-figure img,#product-15-3 .product-figure img{max-height:56mm}
.product-figure.wide-plate img{max-height:54mm;width:100%;height:auto;object-fit:contain}
#product-15-1 .wide-plate img,#product-15-2 .wide-plate img,#product-15-3 .wide-plate img{max-height:54mm}
.exp-growth .compact-timeline li{padding:1mm 0 1mm 1.5mm;font-size:10.1pt}
.source-strip,.exp-origin p.source-strip,.exp-product p.source-strip,.exp-profile p.source-strip,.exp-market p.source-strip,.exp-employee p.source-strip{font-family:"Noto Sans CJK SC","PingFang SC",sans-serif;font-size:8.3pt;line-height:1.45;padding-top:1.5mm;margin-top:2mm;border-top:.25mm solid #d8dce1;color:#5c6268}
.timeline-book{list-style:none;padding:0 0 0 5mm;margin:2mm 0 4mm;border-left:.65mm solid #c6d9ec}
.timeline-book li{position:relative;padding:1.6mm 0 1.6mm 2mm;font-size:10.6pt;line-height:1.55}
.timeline-book li:before{content:"";position:absolute;left:-6.3mm;top:4mm;width:2mm;height:2mm;border-radius:100%;background:#1264b1}
.compare-book{margin:0 0 2mm;padding-left:5mm;font-size:9.5pt;line-height:1.55}
.compare-book li{padding-bottom:1mm}
.exp-profiles-toc .profile-directory{display:grid;grid-template-columns:1fr 1fr;column-gap:5mm;row-gap:1mm}
.exp-profiles-toc .profile-directory section{break-inside:avoid}
.exp-profiles-toc .profile-directory h2{font-size:11pt;border-bottom:1px solid #dde0e3;padding-bottom:1mm;color:#1264b1}
.exp-profiles-toc .dir-row{font-size:10pt;line-height:1.5;padding:1mm 0;border-bottom:1px solid #edf0f1;display:flex;gap:2mm;justify-content:space-between}
.exp-profiles-toc .dir-row span{color:#666;flex-shrink:0}
@media screen and (max-width:730px){.product-figure.wide-plate img,#product-15-1 .wide-plate img,#product-15-2 .wide-plate img,#product-15-3 .wide-plate img{max-height:none}.sheet[id^="origins-case-"] .origin-photo img{height:auto}#product-15-1 .product-figure img,#product-15-2 .product-figure img,#product-15-3 .product-figure img{max-height:none}.origin-photo img,.profile-photo img,.product-figure img{height:auto;max-height:none}.exp-profiles-toc .profile-directory{grid-template-columns:1fr}}
"""
