"""Build the book's SVGs and accessible reading index. Run with python3 scripts/atlas.py."""
from pathlib import Path
from html import escape as esc
import re
import unicodedata
from apple_diagrams import normalize_svg
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'atlas'
ink='#102f39'
white='#fffdf6'
gold='#ffd07a'
muted='#455e65'
groups=[
('零售与货架','谁把分散的买卖凑到一起？','#b64729','M4 8h40l-4 12H8Z M9 20v23h30V20 M19 43V29h10v14'),
('数字入口与模型','谁把计算能力交到用户手里？','#006b75','M3 7h42v30H3Z M15 44h18 M24 37v7 M12 16l7 6-7 6 M25 28h10'),
('内容与游戏','谁让观众一次次回来？','#715395','M3 12h42v28H3Z M20 20l11 6-11 6Z M14 3l10 9L34 3'),
('日常消费','一次试用怎样变成下一次购买？','#936114','M7 13h34l-3 31H10Z M16 18V9a8 8 0 0 1 16 0v9'),
('设计与品牌','顾客愿意为哪一种差别付钱？','#a5375e','M3 17l9-11h24l9 11-21 26Z M3 17h42 M12 6l12 37L36 6'),
('资金与信任','谁把资金送到需要它的地方？','#32618c','M3 15L24 4l21 11Z M5 42h38 M9 35h30 M12 21v14 M24 21v14 M36 21v14'),
('出行与交付','谁能在约定时间把人或货送到？','#287349','M3 10h26v24H3Z M29 19h9l7 9v6H29 M16 37a5 5 0 1 1-10 0 5 5 0 1 1 10 0 M42 37a5 5 0 1 1-10 0 5 5 0 1 1 10 0'),
('工程与制造','谁把一次突破变成可靠产品？','#505899','M3 44V19l13 8V15l14 8V5h10l4 39Z M11 35h4 M22 35h4 M33 35h4')]
def rect(x,y,w,h,c,r=0):
 out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>')
def label(x,y,s,size,c=ink,b=400,limit=1100):
 width=sum(1 if unicodedata.east_asian_width(a) in "WF" else .64 for a in s)
 size=min(size,int(limit/max(width,1)))
 out.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{b}">{esc(s)}</text>')
def start(w,h,t):
 out[:]=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><title>{esc(t)}</title>']
 rect(0,0,w,h,'#f6f3e9')
def dot(x,y,r,c):
 out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def icon(x,y,d,c):
 out.append(f'<path transform="translate({x} {y})" d="{d}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
def save(name):
 target=(A/name).resolve()
 source='\n'.join(out+['</svg>',''])
 target.write_text(normalize_svg(source,target.relative_to(ROOT)),encoding='utf-8')
out=[]
entries=[]
rows=dict(row.split('|',1) for row in (A/'routes.txt').read_text().splitlines())
files=sorted((ROOT/'cases').glob('*.md'),key=lambda p:int(p.stem.split('-',1)[0]))
assert rows.keys()=={p.stem for p in files}
for i,p in enumerate(files,1):
 row=rows[p.stem]
 n=f'{i:02}'
 assert p.stem.startswith(n+'-')
 name=p.read_text().split('｜')[0][2:]
 g,q,role,*steps=row.split('|')
 j=int(g)-1
 cat,_,c,d=groups[j]
 stages=[s.split(' ',1)[0:1]+s.split(' ',1)[1].rsplit(' ',1) for s in steps]
 assert len(stages)>=4
 entries.append((j,n,name,p,role,q,stages))
 height=642+(len(stages)-4)*88
 start(1160,height,name+' · '+role)
 rect(0,0,1160,163,ink)
 icon(47,32,d,gold)
 label(114,65,name,42,white,700,460)
 label(114,119,role,27,'#a8dbd0',500)
 label(830,64,'图解商业帝国   /   '+n,23,gold,600)
 label(830,119,cat,28,white,600)
 rect(0,163,1160,92,'#f8e6bf')
 label(48,220,'市场缺口',25,'#7a4418',700)
 label(211,221,q,30,ink,650,909)
 rect(195,309,4,(len(stages)-1)*88,c)
 for k,(when,event,effect) in enumerate(stages):
  y=309+k*88
  if k:rect(239,y-44,870,1,'#cccfc6')
  dot(197,y,15,c)
  if k!=len(stages)-1:dot(197,y,7,white)
  label(36,y+9,when,25,c,700,141)
  label(243,y+10,event,29,ink,700,390)
  label(656,y+10,'→',31,c,600)
  label(709,y+9,effect,27,muted,500,426)
 rect(0,height-10,1160,10,c)
 save(p.stem+'.svg')
# Make each pair of panels tall enough for the most populated category.
counts=[sum(e[0]==j for e in entries) for j in range(len(groups))]
panel_heights=[max(407, 142+max(counts[j:j+2])*43) for j in range(0,len(groups),2)]
map_height=203+sum(h+18 for h in panel_heights)+38
start(1360,map_height,f'图解商业帝国 · {len(entries)}家公司的商业全景')
rect(0,0,1360,171,ink)
label(53,82,'商业全景图',54,white,700)
label(55,133,'一家公司，靠解决哪一个问题占住位置？',28,'#a8dbd0')
label(999,84,f'{len(entries)} 家  /  8 个视角',32,gold,650)
label(999,132,'编号对应全书目录',24,white)
md=['# 商业全景图',f'[进入图解阅读室：{len(entries)}张关键商业机制图和专题数字图](../visuals/README.md) · 每幅路线图讲历史演进，新的图解开场讲关键机制，二者互补。',f'[全书目录](../README.md) · [产品成长史和最新时间点（{len(entries)} 家）](../products/README.md) · [图片说明](../credits.md)','按顾客遇到的问题找公司。每家只选一个主要观察角度，兼营多种业务的公司还可以沿下面的路线交叉阅读。图中既有成长也有失利，所列位置对应文中讨论的时期。每张路线图增加最近有证据的节点（资料核对截至 2026-12-31，旧章保留原日期）；更完整的时间线、来源及口径见各篇公司的档案与成长史。','![八个视角看全部公司](map.svg)']
md.append('[工业革命以来企业帝国历史地图](../history/README.md) · 按创立时代导航并查看后续企业建设队列。')
md.append('''<a id="ai"></a>

## 一位编程助手背后的五家公司

假设一家软件公司要缩短修复错误的时间。它可以采购现成助手，也可以用模型接口自己开发。若选择自建推理服务，还得做硬件和软件适配。下图按功能比较五家公司，连线不代表具体供货合同。云厂商、其他芯片和开源模型也能参与。

```mermaid
flowchart TB
    N["NVIDIA · GPU 与 CUDA"] --> C["计算资源与开发工具"]
    A["AMD · 加速器与 ROCm"] --> C
    C --> M["训练与运行模型"]
    M --> O["OpenAI · GPT 与 ChatGPT"]
    M --> H["Anthropic · Claude 与 Claude Code"]
    M --> D["Google DeepMind · Gemini"]
    O --> W["团队评估一次任务的总成本"]
    H --> W
    D --> W
```

| 站在谁的位置 | 从哪里开始读 | 看哪笔容易漏掉的成本 |
| --- | --- | --- |
| 采购服务器 | [NVIDIA](../cases/51-nvidia.md) 和 [AMD](../cases/55-amd.md) | 换硬件后，旧程序要花多久才能稳定运行 |
| 选择工具 | [OpenAI](../cases/52-openai.md) 和 [Anthropic](../cases/53-anthropic.md) | 从生成草稿到检查、修改和批准用了多少人力 |
| 设计验收方法 | [DeepMind](../cases/54-deepmind.md) | 测试场景和真实工作相差多远，失败能不能被发现 |

先给三种助手同一组过去已经解决的任务，隐藏最终答案。再请同一批人验收，记录耗时、返工和漏掉的问题。直接使用托管接口时，服务商的计算开销通常已经体现在报价里，算总账时别再加一次硬件费用。''')
md.append('''## 同一笔生意，换个位置看

### 网上买一双鞋

```mermaid
flowchart LR
A["耐克 · 设计鞋款"] --> B{"顾客在哪儿买？"}
B --> C["亚马逊 · 商家报价与履约"]
B --> D["沃尔玛 · 到店试穿或自提"]
C --> E["收到鞋后想换码"]
D --> E
E --> F["谁承担退换货的成本？"]
```

这是比较渠道的假设情景。读[耐克](../cases/13-nike.md)时看谁说服人买鞋，读[亚马逊](../cases/01-amazon.md)时看谁对交付负责，再读[沃尔玛](../cases/32-walmart.md)，想一想离家近的门店在退货时值多少钱。

### 一部动画能卖几次

```mermaid
flowchart LR
 P["皮克斯 · 制作长片"] -->|2006 年被收购| D["迪士尼 · 发行与角色经营"]
 D --> L["主题乐园和授权商品"]
 D --> S["自营流媒体"]
 N["Netflix · 订阅片库"] -.争夺家庭观看时间.-> S
```

[皮克斯](../cases/17-pixar.md)要让角色值得看，[迪士尼](../cases/16-disney.md)要让角色离开银幕仍然有用。[Netflix](../cases/18-netflix.md)面对另一道题，观众看完这部片，下个月为什么继续付钱？

### 一部手机，三种入口

```mermaid
flowchart TD
 A["苹果 · 设备与系统"] --> B{"用户打开手机要做什么？"}
 B --> C["谷歌 · 搜索一个明确的问题"]
 B --> D["腾讯 · 找人商量和付款"]
 B --> E["Facebook · 浏览朋友动态"]
 C --> F["商家争夺被看见的机会"]
 E --> F
```

这里比较使用场景，具体应用随市场而异。[苹果](../cases/03-apple.md)掌握设备入口，[谷歌](../cases/02-google.md)能看到正在发生的查询，[腾讯](../cases/05-tencent.md)连接已有关系，[Facebook](../cases/04-facebook.md)则在浏览过程中分配注意力。你要卖一张明天出发的机票，最想在哪一步遇到顾客？''')
for j,(cat,question,c,d) in enumerate(groups):
 x=38+(j%2)*662
 h=panel_heights[j//2]
 y=203+sum(n+18 for n in panel_heights[:j//2])
 rect(x,y,622,h,white,14)
 rect(x,y,622,91,c,12)
 rect(x,y+74,622,17,c)
 icon(x+22,y+19,d,white)
 label(x+92,y+39,cat,29,white,700)
 label(x+92,y+72,question,22,white)
 subset=[e for e in entries if e[0]==j]
 span=h-150
 rect(x+33,y+120,3,span,c)
 md.extend(['## '+cat+' · '+question,'| 案例 | 生态位 | 起步或转型时的机会 |\n| --- | --- | --- |'])
 for k,(_,n,name,p,role,q,_) in enumerate(subset):
  yy=int(y+120+k*(span/max(1,len(subset)-1)))
  dot(x+34,yy,8,c)
  label(x+55,yy+7,n,18,c,700)
  label(x+92,yy+8,{'Y Combinator':'YC','Dollar Shave Club':'Dollar Shave Club'}.get(name,name),23,ink,700,207)
  label(x+304,yy+7,role,21,muted,500,310)
  md[-1]+=f'\n| [{n} {name}](../cases/{p.name}) | {role} | {q} |'
label(48,map_height-20,'每篇选取一个观察角度  /  同一家公司可能跨越多个市场',21,muted)
save('map.svg')
md+=['## 如何读路线图','每篇依时间或经营阶段选择关键节点，并补充最近可核实的节点，左栏为年份或阶段，中栏为事件，右栏为它带来的变化或需要验证的问题。不同业务可能同时发展，点距不代表年数。人物包括创办人和后来改变方向的经营者。史料与图片出处随各章列出，市场缺口与生态位为本书的分析。','[图解数据](routes.txt) · [生成脚本](../scripts/atlas.py)']
(A/'README.md').write_text('\n\n'.join(md)+'\n')

# Three stages and a limiting condition for each AI chapter.
diagrams = {
 'nvidia':('开发者留下来，下一代芯片为什么更好卖？', ('游戏玩家买显卡','芯片有了第一批用户'),('研究者用 CUDA 写程序','代码、工具和经验逐渐积累'),('新项目沿用原有工具','采购时优先测试熟悉的硬件'),'如果同一份程序能低成本跨平台运行，迁移的顾虑就会减轻。'),
 'openai':('同一个模型，三种产品分别替谁省了什么？',('开发者调用 API','省去自建模型服务的工作'),('个人打开 ChatGPT','不用编程就能来回修改'),('团队把它接进流程','把反复出现的任务固定下来'),'如果每次输出都得从头重做，生成速度就很难变成节约的工时。'),
 'anthropic':('写出一段代码，离交付还有多远？',('读项目','找出真正需要修改的文件'),('做改动','让人看见差异并控制权限'),('验证结果','运行检查，交给人复核'),'如果测试遗漏关键要求，检查全绿也可能交付了错误的功能。'),
 'deepmind':('一场胜利要走多远，才能走到用户面前？',('棋局','胜负给出明确反馈'),('科学预测','由独立评测检验预测质量'),('通用助手','用户任务各异，评价也得变'),'三种评价环境并列比较。赢棋的程序不能直接移作科学预测。'),
 'amd':('一颗大芯片，哪些部分值得拆开？',('计算核心','重复使用同一类计算模块'),('输入输出','集中处理内存和外部连接'),('封装与互连','组合出不同核心数量的产品'),'节省的制造费用还要扣除封装、数据搬运和测试成本。')}
for slug,(headline,*items) in diagrams.items():
    start(1160,405,headline)
    rect(0,0,1160,98,ink)
    label(39,63,headline,34,white,650)
    for i,(title,subtitle) in enumerate(items[:3]):
        x=36+367*i
        rect(x,126,350,174,white,12)
        label(x+20,167,'0'+str(i+1),24,'#b64729',700)
        label(x+20,219,title,29,ink,700,309)
        label(x+20,268,subtitle,22,muted,400,309)
    rect(36,323,1084,59,'#f8e6bf',9)
    label(54,362,items[-1],24,ink,500,1040)
    save('../images/'+slug+'.svg')
