#!/usr/bin/env python3
"""Build the B5 continuous reading / print proof, without duplicating story data.

The website and paper reading route share the same canonical story, lab, image
and source entries. No remotely hosted assets are required to read or print.
"""
from pathlib import Path
from html import escape
import json, re
import publication_expanded as expanded

ROOT=Path(__file__).resolve().parents[1]
BOOK=ROOT/"history/civilization/book"
SITE="https://zgpeace.github.io/business-empires/"

def esc(s): return escape(str(s),quote=True)
def p(s,cls=""): return f'<p class="{cls}">{esc(s)}</p>'
def h(t): return f'<h2>{esc(t)}</h2>'
def a(label,url): return f'<a href="{esc(url)}">{esc(label)}</a>'
def figure(src,caption,cls="",alt=None):
    return f'<figure class="{cls}"><img src="{esc(src)}" alt="{esc(alt or caption)}"><figcaption>{esc(caption)}</figcaption></figure>'
def ref_list(refs):
    return '<ul class="sources">'+''.join(f'<li>{a(label,url)}</li>' for label,url in refs)+'</ul>'
def records(path):
    return [b.strip() for b in '\n'.join(x for x in path.read_text().splitlines() if not x.startswith('# ')).strip().split('\n@@\n')]
def pairs(lines): return [tuple(x.split('|',1)) for x in lines.splitlines() if x]
def source_data():
    stories={}
    for b in records(BOOK/'stories.txt'):
        fields=b.split('\n\n'); header,opening=fields[0].split('\n',1)
        num,slug,title,year=header.split('|')
        constraint,choice,impact,risk,principle,question,nodes,evidence,refs=fields[1:]
        stories[int(num)]=dict(opening=opening,constraint=constraint,choice=choice,impact=impact,risk=risk,
           principle=principle,question=question,nodes=nodes,evidence=evidence,refs=pairs(refs))
    labs={}
    for b in records(BOOK/'decision-labs.txt'):
        header,*items=b.splitlines();num,q=header.split('|',1)
        labs[int(num)]=dict(question=q,optionA=items[0],actual=items[1],conditions=items[2],
                            evidence=items[3],counterfactual=items[4],refs=pairs('\n'.join(items[5:])))
    threads={}
    for row in (BOOK/'narrative-threads.txt').read_text().splitlines():
        if not row or row.startswith('#'):continue
        n,lens,bridge=row.split('|',2); threads[int(n)]=dict(lens=lens,bridge=bridge)
    assert set(stories)==set(labs)==set(threads)==set(range(1,21))
    return {i:{**stories[i],**threads[i], 'lab':labs[i]} for i in stories}

PARTS=[
 ("清晨，机器让人摆脱自然动力的限制","想象打开电灯、热一杯水。稳定的动力把原本依靠季节和体力完成的工作变得可安排。但动力并不是从天上掉下来的：它需要燃料、机器、资本和可靠网络。三家公司分别让能源更有效、供应更有组织、力量跨越距离。","动力可用性 / 燃料成本 / 传输距离"),
 ("出门，商品、支付和娱乐不再是少数人的特权","从一辆汽车、一家超市、一张银行卡到一座美术与故事的乐园，现代人的出行与消费依赖系统协作。这里关注怎样让单位成本下降、让陌生人互信，并让文化体验跨媒介延续。生产量、利润和福利不能互相替代。","合格产出 / 交付 / 信任 / 体验"),
 ("联络，信息像电力一样穿行","如果电话只能打到隔壁，电脑也不能兼容旧程序，信息的价值会被距离与重复投入限制。晶体管让信号可处理，光纤让信号可传播，兼容、代工和精密制造让一套巨大工程可以由不同团队分担。","处理 / 通信 / 兼容 / 制造"),
 ("学习与工作，计算成为普通人的工具","从个人电脑到云计算、搜索和生成式AI，门槛不断被降低。过去要学机器的语言，如今人可以越来越自然地表达问题。不过降低表达成本，不是自动降低验收成本；错误、市场入口和退出选择仍是关键。","使用门槛 / 固定投入 / 验证 / 选择权"),
 ("生病时，科学发现如何变成真实的帮助","生命科学沿另一条与计算并行发展的道路前进。药物要经过证据、临床效果、安全生产与合理获取，基因信息也需独立解释。抗生素、针对分子特征的治疗和测序说明，科学发现与真正改善健康之间有多个关口。","安全 / 有效 / 规模生产 / 可及性"),
]
CSS="""
:root{font-family:"Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif;color:#202124;background:#e9eaed;--blue:#1264b1;--muted:#666970;--line:#d8dce1}
*{box-sizing:border-box}body{margin:0;color:#202124}a{color:#1264b1;text-decoration:none}a:hover{text-decoration:underline}
.toolbar{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.96);border-bottom:1px solid #ddd;display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:center;padding:12px;font-size:14px}
button{font:inherit;padding:9px 16px;border:0;border-radius:20px;color:white;background:#1264b1;cursor:pointer}
.book{max-width:176mm;margin:20px auto}.sheet{position:relative;width:176mm;height:249mm;margin:0 0 18px;background:white;padding:14mm 15mm 15mm;box-shadow:0 4px 22px #2222;overflow:hidden;break-after:page;print-color-adjust:exact;-webkit-print-color-adjust:exact}
.sheet:last-child{break-after:auto}.sheet-content{height:220mm;overflow:visible}.running{font-size:8pt;letter-spacing:.07em;color:#666970;margin-bottom:4mm;padding-bottom:2.5mm;border-bottom:0.3mm solid #d8dce1;display:flex;justify-content:space-between;align-items:center}
.footer{position:absolute;bottom:7mm;left:15mm;right:15mm;border-top:.25mm solid var(--line);padding-top:2.5mm;display:flex;align-items:center;justify-content:space-between;color:var(--muted);font-size:8pt}
h1,h2,h3{margin:0;font-weight:750;line-height:1.32;letter-spacing:-.025em}
h1{font-size:23pt;margin:0 0 3mm}h2{font-size:13pt;margin:3.2mm 0 1.5mm}h3{font-size:10.5pt;margin:2.2mm 0 .7mm}
p{font-family:"Noto Serif CJK SC","Songti SC","Noto Sans CJK SC",serif;font-size:10.5pt;line-height:1.65;margin:0 0 2.2mm;overflow-wrap:anywhere;orphans:2;widows:2}
p.lead{font-family:inherit;font-size:11pt;line-height:1.6;color:#1264b1;border-left:1mm solid #1264b1;padding-left:3mm;margin:3mm 0}
.meta{font-size:9pt;color:#666970;font-weight:500;margin:0 0 3mm}.kicker{font-size:11pt;font-weight:650;color:#1264b1;letter-spacing:.05em;margin-bottom:3mm}
figure{margin:3mm 0}.scene img{width:100%;height:76mm;object-fit:contain;display:block;background:#f5f5f7;border-radius:2mm}.diagram img{width:100%;height:auto;max-height:82mm;object-fit:contain;display:block;border:0.25mm solid #d8dce1;border-radius:2mm}.wide img{max-height:111mm}.extra img{height:97mm}
figcaption{font-size:8pt;line-height:1.5;color:#62666d;margin-top:1.5mm;overflow-wrap:anywhere}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}.cover-grid img{width:100%;height:42mm;object-fit:cover;border-radius:2mm;display:block}.cover h1{font-size:35pt;letter-spacing:-.045em;margin:5mm 0 4mm}.cover .subtitle{font-size:17pt;line-height:1.5;margin:0 0 5mm;font-weight:650}.cover .tagline{font-size:12.5pt;line-height:1.65;color:#373940}
.cover .cover-grid{margin:8mm 0 4mm}.cover .edition{font-size:9pt;color:#666970;line-height:1.65}
.callout{background:#f1f5fa;padding:3mm 4mm;border-radius:2mm;margin:2mm 0}.callout p:last-child{margin-bottom:0}.callout h3{margin-top:0;color:#1264b1}
.lab p{font-size:10pt;line-height:1.55;margin-bottom:1.6mm}.lab h3{font-size:10pt;margin-top:1.5mm;color:#1264b1}.lab .question{font-size:13pt;line-height:1.4;font-weight:750;margin:0 0 2mm}.lab .small{font-size:8.2pt;color:#666970}
.closing{border-top:.3mm solid #d8dce1;margin-top:2.5mm;padding-top:2.5mm}.closing p{font-size:9.6pt;line-height:1.5;margin-bottom:1.5mm}
.note{font-family:inherit;font-size:8.5pt;line-height:1.5;color:#666970}.toc-row{display:grid;grid-template-columns:10mm 1fr 10mm;gap:2mm;align-items:baseline;padding:1.3mm 0;border-bottom:.22mm solid #e6e7e9;font-size:9.3pt}.toc-row span:last-child{text-align:right;color:#5c6268;font-variant-numeric:tabular-nums}.toc-part{color:#1264b1;padding:2mm 0 1mm;font-size:10.5pt;font-weight:750}
.part-intro h1{font-size:29pt;margin-bottom:5mm}.part-intro .scene img{height:82mm}.part-intro .part-list{list-style:none;padding:0;margin:3mm 0;font-size:10.2pt;line-height:1.75}.part-intro .part-list li+li{border-top:0.2mm solid #e1e3e5}.part-intro .part-list li{padding:1mm 0}.part-intro .theme{font-size:11pt;color:#1264b1;font-weight:650;margin:3mm 0}
.sources{padding-left:5mm;margin:2mm 0 4mm;font-size:8.8pt;line-height:1.55;overflow-wrap:anywhere}.sources li{margin:0 0 .8mm}.sourcegroup{margin-bottom:4mm}.sourcegroup h2{border-bottom:.25mm solid #ddd;padding-bottom:1.5mm}.sourcegroup .note{margin-top:1.5mm}
.rules{list-style:none;padding:0;margin:4mm 0}.rules li{margin:0 0 3mm;border-top:.25mm solid #d8dce1;padding-top:2.5mm}.rules strong{display:block;font-size:12pt;color:#1264b1}.rules p{font-size:10pt;margin-top:1mm;line-height:1.6}
@page{size:176mm 250mm;margin:0}
@media print{html,body{margin:0;background:white}.toolbar{display:none}.book{width:176mm;max-width:none;margin:0}.sheet{margin:0;box-shadow:none;width:176mm;height:249mm}.sheet-content{height:220mm}a{color:#1264b1}}
@media screen and (max-width:730px){.book{max-width:100%;margin:0}.sheet{width:100%;height:auto;min-height:0;padding:24px 20px 40px;margin:0 0 8px;box-shadow:none;overflow:visible}.sheet-content{height:auto}.footer{left:20px;right:20px;bottom:10px}.scene img,.extra img{height:auto;max-height:92mm}.cover-grid img{height:33mm}.cover h1{font-size:32pt}.diagram img{max-height:none}.running{letter-spacing:0}.toc-row{grid-template-columns:25px 1fr 26px}.part-intro .scene img{height:auto;max-height:85mm}}
"""

def build(out):
    meta=json.loads((BOOK/'book.json').read_text()); source=source_data()
    data=json.loads((ROOT/'history/civilization50.json').read_text())
    chapters=[{**c,**source[c['number']]} for part in meta['parts'] for c in part['chapters']]
    bynum={c['number']:c for c in chapters};pages=[];pageidx={}
    def page(id,label,body,cls=""):
        assert id not in pageidx
        pageidx[id]=len(pages)+1
        pages.append((id,label,body,cls))
    def art(c,cls="scene"):
        return figure(c['sceneImage'],c['sceneKind']+"｜"+c['sceneCaption'],cls,c['short']+"，"+c['sceneKind'])
    def note_link(n): return a("本章证据与图片来源 →",f"#notes-{(n-1)//2+1}")
    cover_c=[bynum[i] for i in (1,3,11,20)]
    page("cover","研究资料册",'<div class="kicker">从工业革命到人工智能 · 商业文明史</div><h1>图解商业帝国</h1><div class="subtitle">研究资料册 · 63家企业</div>'+'<p class="tagline">'+a('打开人物故事版，读瓦特、福特和乔布斯 →',SITE+'BOOK.html')+'</p>'+'<div class="grid cover-grid">'+''.join(f'<img src="{esc(c["sceneImage"])}" alt="{esc(c["short"]+"："+c["sceneKind"])}">' for c in cover_c)+'</div>'+p('封面从左至右、从上至下：瓦特与博尔顿（艺术复原）、尼亚加拉电站（历史档案）、IBM大型计算机房（艺术复原）、并行测序实验室（艺术复原）。图源见正文。','note')+p('V6.1 · 2027年1月2日 · 300页研究资料册\n63家精选研究对象｜91家研究与排名档案','edition'),"cover")
    page("preface","写在前面",'<h1>商业的价值，在人的生活里</h1>'+p('假如你醒来，电灯不亮，自来水和通信中断，商店不能补货，药物也无法可靠送到患者手中，今天习以为常的生活还剩下多少？这些便利不是一个人发明的，而是不同世代的普通劳动者、研究者、工程师、企业家与制度建设者一起积累的。')+figure('history/civilization/visuals-v39/cooperation.jpg','原创场景图解：一块面包背后的分工与自愿交换。','diagram')+p('我想写这本书，是因为商业可以让每个人发挥所长，并把解决别人的问题变成能够反复发生的事。用真实生产成本换得更有价值的商品，双方可以受益；但欺诈、污染、垄断和伤害也可能使社会净收益变成负数。')+p('我们不以财富多少评价一个人的善良，也不以企业大小证明人类进步。每个故事都追问：谁解决了什么问题，怎样走到规模化，谁受益，谁承担代价，证据是否足够？这些判断比追逐当年的市值更有希望经得起十年时间。')+p('史料、图像许可、历史数据口径及判断限制均在本书末尾和在线档案中说明。出版试读并不代表第三方出版审校或真实读者测试已完成。','note')+p('完整写作初心：','note')+a('PREFACE.html','PREFACE.html'))
    page("toc","阅读目录","TOC")
    page("toc-2","阅读目录 · 续","TOC-2")
    page("origins-money","序章 · 交换与货币",h('陌生人怎样学会合作？')+p('在工业革命以前，人类就必须解决三个难题：怎样记录与履行承诺，怎样跨越距离交换，怎样让许多人共同承担大项目。在美索不达米亚的账簿和商人泥板、古埃及跨地区贸易、宋代纸币中，都可以看到不同制度对这些难题的回答。')+figure('history/civilization/origins-images/money-evolution.jpg','原创历史场景图解。账簿、铸币、交子、银行券、法币与数字支付不是所有文明都依次经历的单一路径。','diagram wide')+p('货币有计价、交换和储藏购买力的功能。钱并不等于财富；信用也不保证贷款会创造价值。真正重要的是，让一些人今天的储蓄可以支持另一些人的生产计划，并使双方的权利义务可被核实。')+p('完整23个历史转折（图像出处及原始文献）：','note')+a('商业文明序章','BUSINESS-CIVILIZATION.html#money-evolution'))
    page("origins-war","序章 · 合作与断裂",'<h1>文明会成长，也会倒退</h1>'+p('盈利的伦理、宗教观念、会计、股市和风险投资不是沿着一条直线产生。欧洲宗教改革前已有发达贸易；1602年荷兰东印度公司及早期股票交易先于富兰克林的《穷理查年鉴》。公司制度扩大融资能力，也可用于殖民、强制劳动和掠夺。')+figure('history/civilization/origins-images/civilization-resilience.jpg','原创场景图解：市场网络可以被暴力与战争破坏，还需要通过制度、交通和信任重建。','diagram wide')+p('青铜时代晚期的贸易网络断裂、罗马之后若干地区的生产组织变化，两次世界大战及其经济后果都提醒我们：专业分工需要安全和可信的合作条件。战争、贸易壁垒和信用破坏可能令已建立的产业倒退；重建也要靠公共制度和企业合作。不能把族群标签当成文明兴衰的原因。')+p('相关资料、具体证据与历史局限见：','note')+a('完整序章','BUSINESS-CIVILIZATION.html'))
    assert expanded.origin_pages(page)==23
    for partno,part in enumerate(meta['parts'],1):
        title,intro,theme=PARTS[partno-1]; cs=[bynum[c['number']] for c in part['chapters']]
        body=f'<div class="kicker">第{partno}篇 · {esc(part["title"])}</div><h1>{esc(title)}</h1>'+p(intro)+art(cs[0])+f'<div class="theme">{esc(theme)}</div><ul class="part-list">'+''.join(f'<li>{a(str(c["number"]).zfill(2)+"　"+c["short"]+"｜"+c["title"],"#chapter-"+str(c["number"]))}</li>' for c in cs)+'</ul>'
        page(f"part-{partno}",part["title"],body,"part-intro")
        for c in cs:
            n=c['number']; label=f'{n:02d} · {c["short"]}'
            page(f"chapter-{n}",label,f'<div class="kicker">第{n:02d}章　{esc(c["short"])}</div><h1>{esc(c["title"])}</h1><div class="meta">{esc(c["year"])}</div>'+art(c)+p(c['lens'],'lead')+p(c['opening'])+h('当时的难题')+p(c['constraint']),"chapter-opening")
            page(f"mechanism-{n}",label+' · 产品与影响',h('怎样一步一步做成产品？')+p(c['choice'])+figure(c['diagram'],'关键机制｜'+c['nodes'].replace('|',' → ')+'。','diagram')+p('历史证据：'+c['evidence'],'note')+h('它改变了谁的生活？')+p(c['impact'])+h('反面案例与边界')+p(c['risk'])+p('核验原始资料，不把机制解释当作统计因果。','note')+note_link(n),"mechanism")
            lab=c['lab']
            body='<div class="lab">'+f'<div class="question">{esc(lab["question"])}</div>'+p('教学反事实，不是当事人的真实对话、心理或董事会纪要。','small')
            for key,lablabel in [('optionA','备选路线 A'),('actual','实际路线 B'),('conditions','成立条件'),('evidence','历史结果'),('counterfactual','如果换一条路，如何检验？')]:
                body+=f'<h3>{lablabel}</h3>'+p(lab[key])
            body+='</div><div class="closing"><h3>可迁移的商业规律</h3>'+p(c['principle'],'lead')+'<h3>读者思考</h3>'+p(c['question'])+'<h3>故事的下一站</h3>'+p(c['bridge'])+'</div>'
            page(f"decision-{n}",label+' · 决策与反例',body,"decision")
            assert expanded.expand_chapter(page,c)==7
            if n==16:
                spot=next(x for x in data["selection"]["spotlights"] if x["slug"]=="02-google")
                page("alphafold","第16章 · 科学AI",'<h1>从找到网页，到预测生命的形状</h1>'+figure(spot["sceneImage"],spot["sceneCaption"],"scene extra")+p('让一个程序找到相关网页，和让一个模型预测分子的结构与相互作用，都是降低寻找成本。但后者提出的候选结构需要实验和领域知识验证。AlphaFold 3的新能力不能被直接写成发现药物的成功率。')+p('比较三种成本：寻找候选答案需要多久；确认它正确需要多久；答案错误时的后果有哪些？')+a('场景与研究依据',spot['sceneSource'])+p('相关证据见第16章尾注。','note'))
        sp=part['spread']
        txt=(ROOT/sp['path']).read_text()
        how=txt.split('## 怎样读图\n\n',1)[1].split('\n\n',1)[0]
        apply=txt.split('## 把规律带回生活\n\n',1)[1].split('\n\n',1)[0]
        print_titles=["动力走入现代生活","生产与交易的规模化","计算与光的技术进化","一次AI提问的产业生态","从抗生素到基因编辑"]
        fig=f'<h1>{esc(print_titles[partno-1])}</h1>'+figure(sp['diagram'],'综合教学图；不同单位的指标不可直接比较，箭头不代表所有企业存在供应合同。','diagram wide')
        source_link=a('完整证据与数据口径',sp['path'].replace('.md','.html'))
        if partno==5:
            page("spread-5",part["title"]+' · 篇末图解',fig+h('六种能力不是同一种治疗')+p('青霉素、重组药物、分子靶向、基因测序、疫苗和基因编辑并非一条必然的因果链。图中测序成本两个端点说明测量能力的变化，不等于疾病治愈率。')+p('请翻到下一页，分辨不同能力及其验证关口。','lead')+source_link)
            rawrefs=txt.split('## 证据与口径\n\n',1)[1]
            refs=re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',rawrefs)
            page("spread-5-guide","生命健康 · 读图证据",'<h1>从测量到治疗，还有哪些关口？</h1>'+h('怎样读图')+p(how)+h('把规律带回生活')+p(apply)+h('逐项核验')+ref_list(refs)+p('此图不是医疗指南，不根据技术里程碑推断个人疗效。','note')+source_link)
        else:
            page(f"spread-{partno}",part["title"]+' · 篇末图解',fig+h('怎样读图')+p(how)+h('把规律带回生活')+p(apply)+source_link)
    page("safety-1","反面证据 · 独立审查",'<h1>当一位审评员选择不签字</h1><div class="meta">1957—1962年 · 沙利度胺安全悲剧</div>'+figure('history/civilization/deep/scene-images/thalidomide-archive.jpg','历史档案：1962年8月，凯尔西在白宫接受杰出联邦公务员服务奖。美国FDA档案，公共领域（美国联邦政府作品）。','scene')+p('1957年德国企业格兰泰推出沙利度胺。许多国家使用，部分用于缓解孕吐；安全宣传未充分揭示严重出生缺陷风险。1960年美国FDA医学审评员弗朗西丝·凯尔西要求更多安全资料，没有让上市申请生效。1961年相关研究揭示风险，各国陆续撤回药物。未获美国正式批准仍有试验性分发导致伤害。')+p('1962年美国加强药品上市安全与有效性证据要求。对受影响的人及其家庭，应有尊重、医疗支持与救济；不能把他们的遭遇仅当作一家机构的胜利故事。','lead')+p('第一性原理：需求存在，不等于产品已经通过安全验证。销售目标不可以替代独立审查；少数群体可能承受不可逆伤害。')+a('FDA：凯尔西历史档案','https://www.fda.gov/about-fda/fda-history-exhibits/frances-oldham-kelsey-medical-reviewer-famous-averting-public-health-tragedy')+' · '+a('原始照片及权利','https://commons.wikimedia.org/wiki/File:FDA_History_-_Dr._Kelsey_and_John_F._Kennedy.jpg'))
    page("safety-2","反面证据 · 召回与制度",'<h1>当信任崩塌，先恢复安全</h1><div class="meta">1982年 · 泰诺公共安全事件</div>'+figure('history/civilization/deep/scene-images/tylenol-archive.jpg','历史档案：1982年，强生董事长詹姆斯·伯克手持药品包装，非召回现场。Suzanne Vlamis；Commons来源页注明美国公共领域。','scene')+p('泰诺遭第三方恶意破坏，消费者受到严重伤害。强生旗下麦克尼尔产品进入大规模召回，并改进防拆封包装。同期报道援引企业估计约3,100万瓶被召回和销毁，召回、处置与替换预计成本超过1亿美元（当年币值，非最终审计损失）。')+p('1982年美国FDA推出相关防拆封包装要求。企业改进与公共监管共同降低风险，使消费者有机会察觉包装异常。不能承诺所有风险永远消失。')+p('两例都不应为某一家公司的全部行为背书：第一例显示上市前证据不足的代价；第二例显示风险发生后，召回与可检验的安全设计同样重要。','lead')+a('FDA：监管里程碑','https://www.fda.gov/about-fda/fda-history/milestones-us-food-and-drug-law')+' · '+a('原始照片及权利','https://commons.wikimedia.org/wiki/File:James_E._Burke_holding_Tylenol_bottle_in_1982_(cropped).jpg')+' · '+a('同期报道','https://www.washingtonpost.com/archive/politics/1982/11/12/tylenol-is-reintroduced-in-triple-sealed-package/1831aa9c-be08-4c93-a4de-b54e8c0428ed/'))
    page("wellbeing","结语 · 生活而非规模",'<h1>怎样知道生活真的变好了？</h1>'+figure('history/civilization/deep/story-illustrations/japan-wellbeing.svg','日本历史统计：家庭耐用品普及、实际人均GDP与婴儿死亡变化，指标口径独立。','diagram wide')+p('日本家庭的便利进入日常，不必用奢侈品拥有率证明。冰箱、洗衣机的普及说明更多人获得少数人过去才拥有的条件；实际产出与健康指标提供另一类证据。生产率、收入、基础设施和公共服务共同作用，不能由这几条趋势推断某个单独因果。')+p('本书判断企业影响力时，关心能力是否更便宜、覆盖是否扩大、劳动与生活质量是否改善、安全是否可验证、是否保留公平选择。不同指标各有单位，也可能相互冲突。')+p('证据见：','note')+a('完整序言、统计出处及局限','PREFACE.html'))
    rules=[('改善总成本，而非只有低售价','瓦特、福特、AWS','比较同质量下的采购、维护、返工与退出；不要把廉价与社会净收益等同。'),
           ('让分工与协作降低重复投入','瓦特、台积电、ASML','同时测断供、协同等待与恢复能力；专业化不是越集中越好。'),
           ('让标准降低合作摩擦','西屋、Visa、IBM','测试陌生参与者的接入与退出；网络越大不代表越开放。'),
           ('让反馈与质量关口一起扩张','丰田、辉瑞、OpenAI','测一次成功率、严重错误、独立验证；反馈多不代表正确率高。'),
           ('让旧能力服务新需求','迪士尼、苹果、Google','新产品仍需新的交付和验收；品牌或旧成果不为新结果背书。'),
           ('让发现、测量跨过独立验证','康宁、罗氏、因美纳','实验、制造、疗效与获得条件必须分开；预测不等于治疗。')]
    page("conclusion","结语 · 六条长期规律",'<h1>从20个故事带走什么？</h1><ul class="rules">'+''.join(f'<li><strong>{esc(t)}｜{esc(ex)}</strong>{p(limit)}</li>' for t,ex,limit in rules)+'</ul>'+p('利润只是信号。再问：谁受益？谁承担代价？谁能退出？什么反例会使解释失败？不要拿企业的名气、市值或单项指标替代社会结果。','lead')+a('八条商业规律：完整图解、证据与反例','history/civilization/book/business-laws.html')+' · '+a('20个历史分水岭','history/civilization/book/turning-points.html')+' · '+a('匿名试读与练习','history/civilization/book/reader-lab.html'))
    byfamily=expanded.profiles(page,chapters)
    for i in range(1,11):
        lst=[]
        for n in (2*i-1,2*i):
            c=bynum[n]
            refs=[]
            for label,url in c['refs']+c['lab']['refs']:
                if url not in [u for _,u in refs]: refs.append((label,url))
            refs.append(('开场图片来源或历史依据',c['sceneSource']))
            refs.append(('本章完整原文与图像许可',SITE+c['path'].replace('.md','.html')))
            lst.append(f'<section class="sourcegroup" id="source-{n}"><h2>第{n:02d}章｜{esc(c["short"])}</h2>'+ref_list(refs)+p('开场图：'+c['sceneKind']+'。'+c['sceneLicense']+'。详细权利声明见本章链接；纸质出版仍须重新核实。','note')+'</section>')
        page(f"notes-{i}","尾注 · 历史资料与图像",'<h1>本书证据与出处</h1>'+''.join(lst)+p('链接可以点击；纸书读者可通过首页的经典20篇，按章节访问完整原文与来源。','note')+p(SITE,'note'))
    profile_entries=[(g,slug) for g,slugs in byfamily for slug in slugs]
    for i,entries in enumerate((profile_entries[:22],profile_entries[22:]),1):
        body='<h1>其他43家精选企业（'+('上' if i==1 else '下')+'）</h1>'+p('按文明能力分类，阅读独立故事。完整档案仍保留产品、经营、文化、薪酬和证据链接。','lead')+'<div class="profile-directory">'
        last=None
        for g,slug in entries:
            if g['id']!=last:
                if last is not None:body+='</section>'
                body+='<section><h2>'+esc(g['title'])+'</h2>'
                last=g['id']
            body+='<div class="dir-row">'+a(expanded.R[slug]['name'],'#profile-'+slug)+'<span>'+str(pageidx['profile-'+slug])+'</span></div>'
        body+='</section></div>'
        idx=pageidx['profiles-'+str(i)]-1
        ident,label,_,cls=pages[idx]
        pages[idx]=(ident,label,body,cls)
    toc='<h1>阅读目录</h1>' +f'<div class="toc-row"><span>序章</span>{a("写作初心、交换与货币、战争与重建","#preface")}<span>{pageidx["preface"]}</span></div>'
    toc+=f'<div class="toc-row"><span></span>{a("商业文明23个转折故事","#origins-case-1")}<span>{pageidx["origins-case-1"]}</span></div>'
    toc2='<h1>阅读目录（续）</h1>'
    for partno,part in enumerate(meta['parts'],1):
        section=f'<div class="toc-part">{a("第"+str(partno)+"篇　"+part["title"],"#part-"+str(partno))}</div>'
        for c in part['chapters']:
            n=c['number'];section+=f'<div class="toc-row"><span>{n:02d}</span>{a(c["short"]+"｜"+c["title"],"#chapter-"+str(n))}<span>{pageidx["chapter-"+str(n)]}</span></div>'
        if partno<=3:toc+=section
        else:toc2+=section
    toc+=p('目录续见下一页。经典章含历史场景、产品机制、决策复盘、人物、成长、三项产品、经营和员工。篇末图连接企业。','lead')
    for x,label in [("safety-1","反面证据：沙利度胺与泰诺"),("wellbeing","结语：生活与长期商业规律"),("profiles-1","43家精选企业图文档案"),("notes-1","尾注：历史资料及图片出处")]:
        toc2+=f'<div class="toc-row"><span></span>{a(label,"#"+x)}<span>{pageidx[x]}</span></div>'
    toc2+=h('读书的方法')+p('先看图与历史难题，再提出自己的解法，最后读企业真实选择与反例。读完一章，试着向朋友解释哪项成本降低、何种能力扩大、哪些证据仍然缺失。')
    pages[2]=("toc","阅读目录",toc,"toc")
    pages[3]=("toc-2","阅读目录 · 续",toc2,"toc")
    html='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>图解商业帝国 · 300页研究资料册</title><style>'+CSS+expanded.EXTRA_CSS+'</style></head><body><header class="toolbar"><a href="index.html">← 项目首页</a><a href="BOOK.html">读人物故事版</a><a href="#toc">目录</a><button onclick="window.print()">打印 / 另存 PDF</button><a href="business-empires-print.pdf" download>下载排版 PDF</a></header><main class="book">'
    for i,(id,label,body,cls) in enumerate(pages,1):
        html+=f'<section class="sheet {esc(cls)}" id="{esc(id)}"><div class="sheet-content"><div class="running"><span>图解商业帝国</span><span>{esc(label)}</span></div>{body}</div><div class="footer"><span>{esc(label)} · 出版试读</span><span>{i:02d} / {len(pages)}</span></div></section>'
    html+='</main></body></html>'
    (out/'PRINT.html').write_text(html,encoding='utf8')
    return len(pages)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--output',default=str(ROOT/'_site'))
    folder=Path(parser.parse_args().output); folder.mkdir(parents=True,exist_ok=True)
    print(f'Publication proof built: {build(folder)} B5 pages')
