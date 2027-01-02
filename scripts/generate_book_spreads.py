#!/usr/bin/env python3
"""Five original editorial spreads: a thematic bridge after each reading part.
Render directly to SVG; every quantitative comparison carries its own unit and scope.
"""
from pathlib import Path
from html import escape
import math
from apple_diagrams import VERSION, FONT
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'history/civilization/book'
REL='history/civilization/book/'
INK='#1d1d1f'; SUB='#6e6e73'; BLUE='#0066cc'; GREEN='#287946'; TEAL='#087f83'; PURPLE='#7453b7'; LINE='#d2d2d7'; BG='#f5f5f7'; PALE='#eaf3ff'; MINT='#eaf5ef'; LILAC='#f2eefb'; RED='#bd4349'
def t(x,y,s,size=27,col=INK,weight=500,anchor='start'):
 return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>'
def r(x,y,w,h,fill=BG,stroke='none',radius=18):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
def l(x,y,x2,y2,col=LINE,sw=3,arrow=False,dash=False):
 return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"'+(' marker-end="url(#arrow)"' if arrow else '')+(' stroke-dasharray="9 9"' if dash else '')+'/>'
def dot(x,y,rad,col):
 return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}"/>'
def p(d,col=BLUE,fill='none',sw=3):
 return f'<path d="{d}" stroke="{col}" fill="{fill}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def lines(x,y,ss,size=25,col=INK,weight=500,gap=34):
 return ''.join(t(x,y+i*gap,s,size,col,weight) for i,s in enumerate(ss))
def base(title,sub,tag,h=940):
 return r(0,0,1440,h,'#ffffff',radius=22)+t(55,58,tag,24,BLUE,650)+t(55,117,title,43,INK,720)+t(55,168,sub,25,SUB)
def svg(title,desc,body,h=940):
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 {h}" width="1440" height="{h}" role="img" data-visual-system="{VERSION}" font-family="{FONT}"><title>{escape(title)}</title><desc>{escape(desc)}</desc><defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="none" stroke="{BLUE}" stroke-width="1.5"/></marker></defs>{body}</svg>\n'
def big(x,y,bigtext,caption,col=BLUE):
 return t(x,y,bigtext,49,col,730)+t(x,y+36,caption,23,SUB)
def label(x,y,head,sub,color=BLUE):
 return t(x,y,head,28,color,690)+t(x,y+35,sub,23,SUB)
def mini_boiler(x,y):
 # boiler + piston, heat input and shaft
 return f'<g transform="translate({x} {y})">'+r(0,18,94,58,PALE,BLUE,8)+r(25,0,44,24,'#ffffff',INK,4)+p('M47 0 V-15 H139 V56',BLUE)+r(125,38,60,48,'#ffffff',INK,5)+p('M132 60 H178 M155 60 V21',INK)+p('M17 85 L27 76 L37 85 L47 76 L57 85 L67 76 L77 85',RED)+'</g>'
def mini_oil(x,y):
 return f'<g transform="translate({x} {y})">'+p('M3 85 L46 0 L91 85 M20 52 H74 M32 25 H61',INK)+l(91,66,125,66,BLUE,3,True)+r(139,7,46,78,PALE,BLUE,12)+l(144,30,180,30,BLUE)+l(144,62,180,62,BLUE)+'</g>'
def mini_grid(x,y):
 return f'<g transform="translate({x} {y})">'+p('M0 7 H53 V86 H0 Z',TEAL,PALE)+p('M4 24 Q24 35 47 24 M4 48 Q24 59 47 48',BLUE)+dot(85,50,27,PALE)+p('M85 24 V76 M59 50 H111 M66 31 L104 69 M66 69 L104 31',BLUE)+l(113,50,138,50,BLUE,3,True)+p('M145 17 L167 0 L190 17 V82 H145 Z',INK,'#ffffff')+p('M167 0 V82 M145 45 H190',INK)+'</g>'
def energy():
 s=base('动力如何从矿井、电站走入我们的生活？','三种系统不互相替代；关键是把自然资源转化成可交付的能力。','第一篇｜能源系统的全景')
 rows=[
 ('热 → 机械','瓦特 · 独立冷凝与制造体系',mini_boiler,'机器转动','抽水、纺织、磨坊','煤耗、劳动与烟尘'),
 ('液体燃料供应','标准石油 · 炼制、运输、销售',mini_oil,'稳定供应','照明，后来交通与化工','排他、污染与价格'),
 ('水能 → 电','西屋 · 发电、输电及终端',mini_grid,'远距分配','工厂和家庭可跨地取电','生态、安全、停电')]
 for i,(a,b,draw,c,d,e) in enumerate(rows):
  y=215+i*193
  s+=r(55,y,1330,169,BG,LINE,16)+t(82,y+39,a,32,BLUE,700)+t(82,y+73,b,22,SUB)
  s+=draw(390,y+38)+l(612,y+84,700,y+84,BLUE,4,True)
  s+=label(725,y+55,c,d,INK)+r(1040,y+37,315,89,'#ffffff',LINE,12)+t(1060,y+70,'必须计入的代价',22,RED,650)+t(1060,y+102,e,22,INK)
 s+=r(55,811,1330,78,PALE, radius=14)+t(77,844,'1895 尼亚加拉首号发电机：原额定 5,000 马力，两相交流（史密森尼馆藏）。',26,INK,650)+t(77,872,'功率非发电量；三行是功能对照，不是精确能源转换效率或产业因果年表。',21,SUB)
 return s
def scale():
 s=base('降本不是越快越好，而是全系统更好','制造效率、供应韧性、支付协作和品牌体验需要分别检验。','第二篇｜规模、反馈与信任')
 # Ford comparable bar chart; Toyota distinct metric, not on same axis.
 s+=r(55,209,720,307,BG,LINE,18)+t(80,251,'福特 Model T｜旧方法与流水线',28,INK,680)+t(80,282,'博物馆记录的每车生产时间（分钟）',23,SUB)
 for y,v,name in [(320,750,'旧方法'),(398,93,'流水线')]:
  s+=t(84,y+30,name,23,INK,600)+r(195,y,510,48,'#ffffff',radius=5)+r(195,y,510*v/750,48,BLUE if v==93 else '#86868b',radius=5)+t(195+510*v/750+12 if v<750 else 690,y+33,str(v),27,BLUE if v<750 else '#ffffff',700,'start' if v<750 else 'end')
 s+=t(80,484,'同一单位、同一起点；约缩短88%，非整个供应链交付时间。',22,SUB)
 s+=r(795,209,590,307,BG,LINE,18)+t(822,250,'丰田｜2021年缺件时的预测调整',27,INK,680)+t(822,282,'截至2022年3月财年计划，非最终结果',22,SUB)
 s+=big(822,348,'930 → 900','万辆；减少约30万辆（计划口径）',TEAL)
 s+=t(822,438,'精益不是零库存：缺件会连累整线',25,INK,650)+t(822,477,'决定因素是安全库存、替代供应、停线损失。',22,SUB)
 # system pattern, use specific sequential flow
 s+=t(55,575,'从工厂到普通人的一笔交易',32,INK,700)
 nodes=[('福特 / 丰田','制造可靠商品'),('沃尔玛','库存与配送组织'),('Visa','跨机构授权与清算'),('家庭 / 消费者','可得性、价格、体验')]
 for i,(a,b) in enumerate(nodes):
  x=55+i*339
  s+=r(x,607,300,135,PALE if i<3 else MINT,radius=16)+label(x+20,652,a,b,BLUE if i<3 else GREEN)
  if i<3:s+=l(x+303,674,x+334,674,BLUE,3,True)
 s+=p('M1225 742 V783 H205 V751',TEAL)+p('M197 759 L205 751 L213 759',TEAL)+t(715,815,'需求、缺货、抱怨与真实支付反馈帮助改善下次供给',25,TEAL,650,'middle')
 s+=t(55,889,'迪士尼证明体验也可规模化，但不经过这条实体商品供应链；以上企业为教学示意，不指实际合同。',22,SUB)
 return s
def compute():
 s=base('从晶体管到现代计算：两条技术接力','芯片解决怎样处理信息；光学解决怎样传输、测量和制造。','第三篇｜计算与光的技术进化')
 # chronology lanes; label horizontal order relates to historical reading not equally spaced years.
 s+=r(55,208,1330,318,LILAC,LINE,20)+t(82,250,'计算路线',30,PURPLE,720)+t(82,284,'器件 → 电路 → 计算机 → 分工制造',23,SUB)
 milestones=[('1947','贝尔实验室','点接触晶体管'),('1958–59','TI / 仙童','集成电路路线'),('1964','IBM','兼容计算机平台'),('1971','Intel 4004','微处理器：2,300晶体管'),('1987','台积电','专门晶圆代工')]
 s+=l(130,356,1300,356,PURPLE,5)
 for i,(year,firm,cap) in enumerate(milestones):
  x=160+i*283
  s+=dot(x,356,12,PURPLE)+t(x,335,year,33,PURPLE,700,'middle')+t(x,407,firm,26,INK,670,'middle')+t(x,443,cap,21,SUB,500,'middle')
 s+=r(55,545,1330,268,PALE,LINE,20)+t(82,588,'光学路线',30,BLUE,720)+t(82,622,'光源、材料、光学系统：三种相互支持的能力',23,SUB)
 for i,(year,firm,cap) in enumerate([('1960','休斯研究实验室','梅曼：工作激光器'),('1970','康宁','低损耗光纤'),('1984起','ASML','光刻设备路线'),('长期研发','EUV供应生态','光源、反射镜、晶圆厂')]):
  x=205+i*342
  s+=t(x,676,year,30,BLUE,680,'middle')+dot(x,696,9,BLUE)+t(x,741,firm,26,INK,680,'middle')+t(x,775,cap,22,SUB,500,'middle')
 if True:s+=l(205,696,1231,696,BLUE,3)
 s+=t(55,856,'不同路线的里程碑并列：光刻机制造芯片，芯片处理数据，光纤传数据；它们不是同一件技术。',25,INK,650)+t(55,894,'年份按事件先后编排，横向间距不代表时间跨度；Intel晶体管数只指4004。',21,SUB)
 return s
def ai():
 s=base('你在手机上的一次AI提问，背后有多少层？','从动力与精密制造，到模型、产品与验收；不是某一家公司的封闭世界。','第四篇｜数字与AI产业生态')
 # horizontal stack plus user result, emphasizing material and information feedback
 rows=[('人的任务','苹果等终端、软件与开发者','提问、寻找、拍摄、学习'),
 ('产品与模型','OpenAI · ChatGPT；Google · 搜索与DeepMind','生成候选输出／科学预测'),
 ('云服务','AWS S3 / EC2 / Lambda 等可组合资源','存储、计算、按需执行'),
 ('算力与通信','英伟达、台积电、ASML、贝尔/康宁技术传承','芯片、网络、设备、标准'),
 ('物理基础','能源电网、原料、冷却与人员','可靠电力、设施与劳动')]
 for i,(head,mid,desc) in enumerate(rows):
  y=215+i*118
  s+=r(55,y,1015,105,PALE if i<2 else BG,LINE,12)+t(79,y+39,head,26,BLUE,690)+t(304,y+39,mid,24,INK,650)+t(304,y+73,desc,22,SUB)
  if i<4:s+=l(550,y+105,550,y+115,BLUE,3,True)
 # verification side: connects across the production stack
 s+=r(1090,215,295,577,MINT,LINE,16)+t(1114,260,'验证关口',30,GREEN,700)+lines(1114,315,['任务：目标清晰','模型：不确定性','数据：来源与权限','系统：稳定、安全','人：验收并负责'],23,INK,500,52)
 s+=p('M1238 561 V646 H1104',GREEN)+p('M1113 639 L1104 646 L1113 653',GREEN)+lines(1114,696,['输出不是事实','预测不是临床证据'],22,GREEN,650,34)
 s+=r(55,822,1330,78,BG,LINE,12)+t(78,854,'同一套底层能力可支撑不同企业；图仅为依赖层次，不主张具体客户、供货合同或独占关系。',24,INK,620)+t(78,885,'2023年特定写作实验：453人，使用ChatGPT组平均用时少40%、评分高18%；不是总体经济增幅。',22,SUB)
 return s
def health():
 s=base('从抗生素到基因编辑：六种不同的健康能力','治疗、预防、测量和改写是并行发展的问题，不能相互替代。','第五篇｜生命科学的技术演进',1020)
 # actual six milestones, visual icons create distinct purposes
 m=[('1928 → 1944','抗生素','弗莱明等 / 辉瑞','发现、验证、规模制造',GREEN),('1982','重组胰岛素','基因泰克 / 礼来','生物制造',TEAL),('1998','靶向抗体','Genentech（后与罗氏整合）','针对特定分子特征',PURPLE),('2007','并行测序','Illumina / Solexa','读取基因信息',BLUE),('2020–21','mRNA疫苗','BioNTech / Pfizer等','预防：先授权，再批准',GREEN),('2023','CRISPR疗法','Vertex / CRISPR Therapeutics','编辑：特定适应证',TEAL)]
 for i,(yr,head,firm,desc,col) in enumerate(m):
  x=55+(i%3)*445;y=207+(i//3)*184
  s+=r(x,y,425,167,BG,LINE,16)+t(x+20,y+34,yr,24,col,680)+t(x+20,y+71,head,32,INK,700)+t(x+20,y+109,firm,21,SUB,500)+t(x+20,y+140,desc,23,col,600)
 # compare exactly 2 cost points on a logarithmic axis and direct data labels
 s+=r(55,588,1330,358,PALE,LINE,18)+t(80,635,'测序成本变化｜来自NHGRI行业历史序列',31,INK,690)+t(80,670,'美元／人类大小基因组（名义美元，两个历史端点；横轴对数）',22,SUB)
 x0,x1=120,1300
 def X(v):return x0+(math.log10(v)-2)/6*(x1-x0)
 y=794
 s+=l(x0,y,x1,y,LINE,5)
 for j in range(2,9):
  xx=X(10**j);s+=l(xx,y-8,xx,y+8,SUB,2)+t(xx,y+44,('100','1千','1万','10万','100万','1000万','1亿')[j-2],21,SUB,500,'middle')
 xold=X(95263070);xnew=X(525)
 s+=dot(xold,y,14,BLUE)+t(xold-8,y-55,'2001',23,BLUE,700,'end')+t(xold-8,y-20,'约9,526万美元',31,INK,700,'end')
 s+=dot(xnew,y,14,GREEN)+t(xnew+8,y-55,'2022',23,GREEN,700)+t(xnew+8,y-20,'约525美元',31,INK,700)
 s+=t(80,911,'相差约18万倍（由端点算得）。数据并非因美纳售价、患者检查账单或相同仪器质量的严格实验。',22,SUB)
 s+=t(55,988,'读取DNA ≠ 编辑DNA ≠ 临床疗效；科学发现、临床验证、安全监管与可及性要各自成立。',25,INK,670)
 return s
SPREADS=[
 ('01-energy','动力如何从矿井、电站走入我们的生活？','能源系统的全景',energy,940,
  '蒸汽机把热转为机械力；炼油体系组织可运输的液体燃料；电网使发电和用电分离。三者并行和交织，不是后者完全取代前者。一套机器变成产业，需要原材料、设备、搬运、维护、计量、规则和劳动共同成立。标准石油的规模扩大也引发排他问题，发电与供油还须考虑环境、可靠性和公平。图按供给机制对照；不是物理能量效率统计。',
  '想象一间乡村学校要获得稳定电力。比较当地发电、接入电网、储能等完整成本，问故障或断供时怎么办。不能只比较一台设备的采购价。',
  [('科学博物馆瓦特冷凝器','https://collection.sciencemuseumgroup.org.uk/objects/co50928/watts-second-separate-condenser-1765'),('标准石油档案','https://guides.loc.gov/chronicling-america-standard-oil-monopoly/introduction'),('史密森尼1895发电机馆藏','https://americanhistory.si.edu/collections/object/nmah_1281694')],['01-60-boulton-watt','02-56-standard-oil','03-69-westinghouse']),
 ('02-scale','降本不是越快越好，而是全系统更好','规模、反馈与信任',scale,940,
  '福特的工序改造、丰田的拉动生产、沃尔玛的区域配送与Visa的共享支付网络，分别减少了等待、返工、运输协调与结算摩擦。它们不是同一条实际合同链。图中福特是单位一致的历史时间对照，丰田是2021年当时的全年产量预测调整，两者不能相加。品牌与消费者体验（迪士尼）也是一条独立的组织路线。更低价格不能独立证明员工、供应商和社区总收益都提高。',
  '为学校义卖设计供给：20个同学每人单独进货，还是集中采购、按需求补货？计算运输与浪费，设置公平报酬、质量检查、备货和退款约定。记录是否真的节省总成本。',
  [('亨利福特博物馆生产时间','https://askus.thehenryford.org/K12/faq/433848'),('丰田2021年生产计划公告','https://global.toyota/en/newsroom/corporate/36003677.html'),('沃尔玛配送史','https://corporate.walmart.com/news/2016/06/02/a-behind-the-scenes-look-at-how-walmart-delivers'),('Visa网络经营数据口径','https://annualreport.visa.com/financials/default.aspx'),('D23乐园档案','https://d23.com/a-to-z/disneyland/')],['04-59-ford','05-67-toyota','06-32-walmart','07-137-visa','08-16-disney']),
 ('03-compute','从晶体管到现代计算：两条技术接力','计算与光的技术进化',compute,940,
  '贝尔的晶体管之后，集成电路存在多条独立路线：1958年TI基尔比完成实际电路，1959年仙童诺伊斯提出单片集成路线。IBM在1964年组织兼容电脑平台，1971年英特尔4004把微处理器能力带入产品；专门代工让更多团队不必自建制造厂。另一条光学路线有1960年休斯激光实验、1970年康宁低损耗光纤、ASML光刻装备和多家伙伴的系统工程。现代设备由处理、传输、制造、软件共同组成。图按事件顺序排列，跨路不是一对一因果。',
  '打开手机的地图功能：辨认哪部分涉及芯片计算，哪部分可能涉及光纤等远距离传输，哪部分涉及设备制造和软件。找出如果其中一层停止工作，会有什么替代。',
  [('贝尔晶体管历史','https://www.computerhistory.org/siliconengine/invention-of-the-point-contact-transistor/'),('集成电路：基尔比','https://www.computerhistory.org/revolution/story/276'),('集成电路：诺伊斯','https://www.computerhistory.org/siliconengine/practical-monolithic-integrated-circuit-concept-patented/'),('Intel处理器馆藏资料','https://www.intel.com/content/dam/www/public/us/en/documents/corporate-information/museum-transistors-to-transformations-brochure.pdf'),('休斯激光APS历史标志','https://www.aps.org/funding-recognition/historic-sites/hughes'),('康宁光纤历史','https://www.corning.com/optical-communications/emea/en/home/products/fiber/optical-fiber-innovation.html'),('ASML EUV说明','https://www.asml.com/en/en/products/euv-lithography-systems')],['09-57-bell-system','10-corning','11-66-ibm','12-93-tsmc','13-92-asml']),
 ('04-ai','你在手机上的一次AI提问，背后有多少层？','数字与AI产业生态',ai,940,
  '算力不是整个AI产业。实际使用需要电力与网络、芯片设计和制造、数据中心与存储、模型和应用、人的目标与验收。AWS的三个产品对应不同资源抽象，并非一条必经调用流水线；Google DeepMind的结构预测和OpenAI生成式应用也是不同产品路径。图的垂直关系表达能力支撑，不暗示特定供应合同。2023年预注册随机写作实验招募453人，报告特定专业写作的时间和质量变化，这不能证明所有任务、岗位和GDP将按相同比例提高。',
  '选择一件小任务，在使用AI与不使用AI时各完成一次。记录用时、可验证事实、错误、修改时间，找同学匿名盲评结果。数据仅针对你的小实验；专业、高风险事项不能以此证明可自动化。',
  [('AWS起源','https://aws.amazon.com/about-aws/our-origins/'),('AlphaFold 3研究','https://www.nature.com/articles/s41586-024-07487-w'),('ChatGPT发布','https://openai.com/index/chatgpt/'),('2023年Science随机写作实验','https://pubmed.ncbi.nlm.nih.gov/37440646/')],['14-03-apple','15-01-amazon','16-02-google','17-52-openai']),
 ('05-health','从抗生素到基因编辑：六种不同的健康能力','生命科学的技术演进',health,1020,
  '青霉素经发现、验证与发酵制造成为可获得治疗；1982年礼来的Humulin将基因泰克等团队的重组DNA成果带入生物药；1998年HER2靶向抗体是特定人群的监管里程碑；2007年Illumina收购Solexa推进并行测序；2020年美国FDA应急授权、2021年正式批准首款新冠疫苗（BioNTech与辉瑞合作）；2023年FDA批准首个采用CRISPR基因编辑技术的疗法（Vertex与CRISPR Therapeutics合作）。其他机构也参与独立科学发现。事件不是必然因果链，也不等于由同一家企业完成。图中测序成本两个历史端点据NHGRI资助中心历史数据和OWID整理，以对数轴表达数量级，不代表通胀调整、商业报价、解释费用或个人临床检查价格。',
  '把六个里程碑分别分入预防、治疗、测量、改写及制造（可多选），说明两个证据关口：知道生命信息并不意味着可以可靠修改，能在实验室修改也不意味着临床效果成立。该图不是医疗建议。',
  [('美国化学会青霉素工业化','https://www.acs.org/education/whatischemistry/landmarks/penicillin.html'),('FDA重组胰岛素史','https://www.fda.gov/about-fda/fda-history-exhibits/100-years-insulin'),('FDA 1998批准函','https://www.accessdata.fda.gov/drugsatfda_docs/appletter/1998/trasgen092598L.pdf'),('NHGRI成本口径','https://www.genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Costs-Data'),('OWID历史端点','https://ourworldindata.org/grapher/cost-of-sequencing-a-full-human-genome?tab=table'),('FDA疫苗正式批准史','https://www.fda.gov/news-events/press-announcements/fda-approves-first-covid-19-vaccine'),('FDA基因编辑批准','https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease')],['18-pfizer','19-roche','20-illumina']),
]
def generate():
 out=[]
 for i,(slug,title,theme,draw,h,body,exercise,refs,chs) in enumerate(SPREADS,1):
  fig=f'figures/spread-{slug}.svg'; page=f'spread-{slug}.md'
  (DIR/fig).write_text(svg(title,theme+'。'+body,draw(),h))
  s=f'# 篇末图解｜{title}\n\n[回经典阅读版](../../../BOOK.md)\n\n![{theme}：{title}]({fig})\n\n## 怎样读图\n\n{body}\n\n## 把规律带回生活\n\n{exercise}\n\n## 该图连接的章节\n\n'+''.join(f'- [第{c[:2]}章]({c}.md)\n' for c in chs)+'\n## 证据与口径\n\n'+''.join(f'- [{a}]({url})\n' for a,url in refs)+'\n> 原创矢量教学机制图。除注明的比较指标外，不按面积和线长表达数量或因果强度。企业及合作研究的历史贡献分别标注；其他参与者未全部画入。\n'
  (DIR/page).write_text(s)
  out.append(dict(part=i,title=title,theme=theme,path=REL+page,diagram=REL+fig,chapterNumbers=[int(c[:2]) for c in chs]))
 return out
if __name__=='__main__': print(generate())
