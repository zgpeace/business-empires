# 亚马逊｜逐项产品故事

[全书目录](../README.md) · [产品总索引](README.md) · [产品图解阅读室](../product-visuals/README.md) · [公司案例与路线图](../cases/01-amazon.md)

本页独立拆解 **28 项** 代表产品、业务、渠道或研究系统；不将收购标的、失败项目与自主研发混为一谈。资料核对截至 **2026-12-30**，各数据以实际可查年份为准。

**公司层面最近核实节点：** [2026-12 re:Invent：新芯片、模型路由与智能体治理（区分预览和正式可用）](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)（2026-12-30 核对）。公司最新消息并不等于每个产品在该日都有新数据。

产品的选择与竞争分析为基于公开史实的复盘，涉及因果的部分是可检验判断；未披露的单项营收、利润或份额不估造，改用首发日期、已公布规格、使用量或可核实的经营证据。历史对手与现今替代方案分开看。SMART 验收应在相同业务条件下设定基线、可达目标与停损条件：软件／云先做四周试点；消费、实体及物流以一个完整销售或交付周期复核；科研按相同基准与独立复验，均不是历史内部 KPI。


**本篇图解入口：** [Marketplace](#p02) · [Prime](#p03) · [FBA](#p04) · [AWS RDS](#p07) · [Bedrock](#p13) · [Kindle](#p15)。先读产品决策图与场景，再读正式产品图片、背景、完整成长史和竞争验证。

## 产品导航

1. [网上书店](#p01)
2. [Marketplace](#p02)
3. [Prime](#p03)
4. [FBA](#p04)
5. [AWS S3](#p05)
6. [AWS EC2](#p06)
7. [AWS RDS](#p07)
8. [AWS Lambda](#p08)
9. [SageMaker AI](#p09)
10. [AWS Graviton](#p10)
11. [AWS Inferentia](#p11)
12. [AWS Trainium](#p12)
13. [Bedrock](#p13)
14. [Bedrock AgentCore](#p14)
15. [Kindle](#p15)
16. [AWS SQS](#p16)
17. [AWS CloudFront](#p17)
18. [AWS EBS](#p18)
19. [AWS VPC](#p19)
20. [AWS DynamoDB](#p20)
21. [AWS Redshift](#p21)
22. [AWS Aurora](#p22)
23. [AWS ECS](#p23)
24. [AWS EKS](#p24)
25. [AWS Fargate](#p25)
26. [AWS Nitro](#p26)
27. [Amazon Q](#p27)
28. [AWS Glue](#p28)

<a name="p01"></a>

## 01 · 网上书店

<img src="https://images.ctfassets.net/pp2umg6suthk/55GLStHNpmZBQQyigoCVgl/0f7b0fffd864860ea70970543f72aabe/first_gateway_page.jpeg?fit=fill&amp;fm=jpg&amp;w=800" alt="网上书店 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：The First Five Hires at Amazon The Org](https://theorg.com/iterate/the-first-five-hires-at-amazon)；原图及商标权利归原权利人。*

**背景与选择：** 1994 年贝索斯离开投资业时，网上购物最大的敌人不只是街边书店，而是顾客不知道远方店有没有书、是否敢交信用卡。书的 ISBN、作者和版本已经标准化，显示百万书目不必将每本都摆进门店；这是选择图书而不是鲜食的理由。

**成长故事：** 1995 上线，先接订单向批发商备货；1997 上市，扩建配送中心并允许读者批评商品；此后扩大到音乐、电子产品和生活用品，商品检索、评论、履约成为 Marketplace、Prime 的前置能力。没有图书目录和老顾客，就不会有第三方卖家的第一批订单。

**关键数据：** 1997 股东信：销售额 1.478 亿美元，1996 年 1570 万美元；1997 年第四季度老顾客订单比例超过 58%。为整个早期零售业务，不是图书利润。

**竞争对手与验证：** 巴诺有实体检索、即买即走；亚马逊有长尾及在线查找。比较冷门书可得率、配送成本和同批新客90天复购。

**参阅资料：** [1997 年股东信](https://www.aboutamazon.com/news/company-news/amazons-original-1997-letter-to-shareholders) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p02"></a>

## 02 · Marketplace

**场景引入（虚构示例）：** 假设自营书卖100元，隔壁书商卖95元。把他赶走能保住单笔毛利，却可能让读者离开整个网站。

![Marketplace｜同一本书，为什么会有两个卖家？](../product-visuals/01-amazon-p02.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[2018 年股东信](https://www.aboutamazon.com/news/company-news/2018-letter-to-shareholders)。 [放大图](../product-visuals/01-amazon-p02.svg)。*


<img src="https://www.onlinesalesguidetip.com/wp-content/uploads/2018/03/02-Creating-a-Unique-Amazon-Product-Listing-A-Step-by-Step-Guide.png" alt="Marketplace 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Creating a Unique Amazon Product Listing: A Step-by-Step Guide Online Sales Guide Tips](https://www.onlinesalesguidetip.com/creating-a-unique-amazon-product-listing-a-step-by-step-guide/)；原图及商标权利归原权利人。*

**背景与选择：** 只做自营时，书缺货即丢单；而同一本书可能在其他书商仓库，平台可以让买家留在同一商品页。代价是让第三方以更低价格抢自己的订单；先衡量全站成交与客户回访，不是保护每个采购员的销量。

**成长故事：** 2000 上线共用商品详情页；从混合新品、二手书扩充到众多品类；2006 FBA 让商家可借仓配，Prime 标签提高履约一致性，广告与商家服务成为新收入。此后假货治理、卖家费率和平台自营竞争成为限制。

**关键数据：** 1999 年推出 zShops，2000 年 Marketplace；既有案例引用的 2018 股东信中第三方实物商品成交额占比为 58%，是 GMV 比例而非收入占比。

**补充证据：** 2018 年股东信列出 1999—2018 年每年的独立卖家实物成交额份额。1999 与 2000 均为 3%，2002 达 17%，2010 为 34%，2015 为 51%，2018 为 58%；同期自营实物销售额从约 16 亿美元增长至 1,170 亿美元。平台开放不等于自营规模收缩。 [2018 年股东信](https://www.aboutamazon.com/news/company-news/2018-letter-to-shareholders)。

![独立卖家成交额如何逐年增长（真实历史或披露数据）](../product-visuals/amazon-marketplace-series.svg)

*真实历史或披露数据。数据来自 [2018 年股东信](https://www.aboutamazon.com/news/company-news/2018-letter-to-shareholders)，逐年口径为实物商品成交额的独立卖家份额。 [放大图](../product-visuals/amazon-marketplace-series.svg)。*

**竞争对手与验证：** eBay 强于独立卖家拍卖，Shopify 给商家独立店控制权；同页比价与履约是 Marketplace 长处，检验新增商品成交、售后及卖家净收益。

**参阅资料：** [1997—2025 股东信导读（含 2018）](../letters.md) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p03"></a>

## 03 · Prime

**场景引入（虚构示例）：** 有了年费会员，顾客不用再为了免运费多凑几件商品；但仓库可能多打一个包。

![Prime｜为什么一根电缆也愿意当天买？](../product-visuals/01-amazon-p03.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[2020 年股东信](https://www.aboutamazon.com/news/company-news/2020-letter-to-shareholders)。 [放大图](../product-visuals/01-amazon-p03.svg)。*


<img src="https://substackcdn.com/image/fetch/%24s_%21juEL%21%2Cf_auto%2Cq_auto%3Agood%2Cfl_progressive%3Asteep/https%3A%2F%2Fbucketeer-e05bbc84-baa3-437e-9518-adb32be77984.s3.amazonaws.com%2Fpublic%2Fimages%2F36ef8075-3096-41d0-ab19-8810638aea3d_458x670.png" alt="Prime 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：August 24: The history of Amazon (part 2 of 5)](https://www.factoftheday1.com/p/august-24-the-history-of-amazon-part)；原图及商标权利归原权利人。*

**背景与选择：** 每次购物加运费，会令买家先凑够订单才下单。2005 年选择会员年费，等于把一次一付的运费改成固定关系；当时物流必须承担多频次小订单的成本。

**成长故事：** 从符合条件的两日配送起步；通过全国仓网和 FBA 扩充 Prime 货架；2010 年代加入视频、音乐等权益。会员价值变为购物频率与内容体验，而新增权益的成本可能吃掉会员费。

**关键数据：** 2005 年美国首发年费 79 美元，提供符合条件的两日配送。亚马逊不单独披露 Prime 的利润；2021 年发布的 2020 年股东信披露全球付费会员超过两亿。

**补充证据：** 亚马逊 2020 年股东信（2021 年发布）称全球 Prime 会员超过 2 亿。这个数据是会员人数，而不是会员费收入、利润或配送订单量。 [2020 年股东信](https://www.aboutamazon.com/news/company-news/2020-letter-to-shareholders)。

![会员年费能覆盖多少额外成本？（假设演算）](../product-visuals/prime-break-even.svg)

*假设演算。假设一年收 80 元会员费，10 笔新增订单各贡献 5 元（不含额外配送），20 次额外配送各花 4 元；简化增量贡献为 80+50−80=50 元。若额外配送费用达到 130 元则为零；未计内容、仓网、客服等其他成本。 [放大图](../product-visuals/prime-break-even.svg)。*

**竞争对手与验证：** 沃尔玛 Walmart+ 和 Costco 会员都可竞争家庭钱包；区分库存、配送与内容价值，检验会员续费、每单实际成本及新增订单。

**参阅资料：** [2005 年年报](https://s2.q4cdn.com/299287126/files/doc_financials/annual/AMZN2005AnnualReport.pdf) · [1997—2025 股东信导读（含 2020）](../letters.md) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p04"></a>

## 04 · FBA

**场景引入（虚构示例）：** 一家小书店有好书，却没有仓库和快递团队。他可以把货交给平台，但卖不出去的货仍是自己的。

![FBA｜小商家如何装进大公司的仓库？](../product-visuals/01-amazon-p04.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[FBA 二十周年回顾](https://sellingpartners.aboutamazon.com/twenty-years-of-fulfillment-by-amazon)。 [放大图](../product-visuals/01-amazon-p04.svg)。*


<img src="https://prod.superblogcdn.com/site_cuid_cmlqlveae00u901w0q414cvzy/images/chatgpt-image-may-18-2026-021553-pm-1779093990577-compressed.png" alt="FBA 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Amazon FBA Mistakes That Kill Profits in 2026](https://sellerview.ai/blog/amazon-fba-mistakes-2026)；原图及商标权利归原权利人。*

**背景与选择：** 第三方商家即便商品好，也可能来不及打包、售后或送达；自营会员配送信用因此无法扩到所有商家。亚马逊把库位、打包、发货和客服做成商家可按服务付费的模块。

**成长故事：** 2006 上线 Fulfillment by Amazon，卖家将货送进履约中心，平台处理配送；随后 Prime 商品覆盖全球更多商户，仓库存储计费、补货和退货服务日益细化。履约能力外部化也带来滞销库存与收费复杂度。

**关键数据：** 2006 创立；2026 官方二十周年回顾（公司原章已引用）。仓储费、配送费依尺寸重量及库龄而变，不用零售总收入作为 FBA 收入。

**竞争对手与验证：** 商家自发货、UPS/FedEx 和第三方仓储是替代方案；比较单件交付全成本、库存周转、送达率、退货处理。

**参阅资料：** [FBA 二十周年回顾](https://sellingpartners.aboutamazon.com/twenty-years-of-fulfillment-by-amazon) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p05"></a>

## 05 · AWS S3

![S3：数据可以像包裹一样存取](../visuals/aws-s3.svg)

**先读懂产品：** 2006年约1 PB；2026年3月超500万亿对象（口径不同）。 验证：读取延迟、权限、备份与迁出总成本；规模非SLA。 [资料：S3二十周年回顾](https://aws.amazon.com/blogs/aws/twenty-years-of-amazon-s3-and-building-whats-next/) · [放大图](../visuals/aws-s3.svg)。

<img src="https://d2908q01vomqb2.cloudfront.net/da4b9237bacccdf19c0760cab7aec4a8359010b0/2026/03/10/s3-illustration-2.png" alt="AWS S3 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Twenty years of Amazon S3 and building what’s next AWS News Blog](https://aws.amazon.com/blogs/aws/twenty-years-of-amazon-s3-and-building-whats-next/)；原图及商标权利归原权利人。*

**背景与选择：** 亚马逊工程师早年反复为照片、商品页面和日志搭储存系统：开发新功能要先订硬盘、布线、备份。把接口抽象成对象名、数据与元数据，非结构化文件可在互联网中放进去再取出来，避免为某一应用设计专用存储。首版选择通用对象接口而非替每个客户管理文件系统。

**成长故事：** 2006-03-14 首发，以 HTTP/API 按容量和流量计费，先吸引网络创业者。随后加入版本控制、生命周期、加密、跨区域复制和事件通知；2012 Glacier 为低频数据提供归档路径；2018 Intelligent-Tiering 按访问模式分层，2020 强一致读取，2023 Express One Zone 面向低延迟；2026 元数据等工具令 S3 成为数据湖、AI 数据管道与备份基础。经济飞轮不是只买硬盘：多业务共享存储，统一接口与权限降低开发成本，同时迁出费用、权限误配仍是风险。

**关键数据：** 2006 首发容量约 1 PB、400 个节点、单对象最高 5 GB，初始存储每 GB 约 0.15 美元；2026 年 3 月 AWS 自报超过 500 万亿对象、每秒超过 2 亿次请求、39 个区域。首发与当前规模定义见二十周年回顾，非产品营收或 SLA。

**竞争对手与验证：** 初期替代是自购 NAS、SAN、FTP；今天 Azure Blob、Google Cloud Storage、Cloudflare R2、MinIO 对不同场景竞争。S3 的 API 生态与冷热层级有利于数据湖，R2 等可能以出站价格更有吸引力；对象存储并非 POSIX 或块盘。以相同耐久目标比较 90 天存储、读取、迁出、权限审计和 P95 请求延迟。

**参阅资料：** [2006 首发公告](https://aws.amazon.com/blogs/aws/amazon_s3/) · [2026 S3 二十周年及规模](https://aws.amazon.com/blogs/aws/twenty-years-of-amazon-s3-and-building-whats-next/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p06"></a>

## 06 · AWS EC2

![EC2：先租机器，而不先买机器](../visuals/aws-ec2.svg)

**先读懂产品：** 把难以撤回的硬件采购，变成可以调整的容量决策。 验证：相同负载下的成本、P95延迟、可靠性和恢复能力。 [资料：EC2二十周年回顾](https://aws.amazon.com/blogs/aws/happy-20th-birthday-amazon-ec2/) · [放大图](../visuals/aws-ec2.svg)。

<img src="https://miro.medium.com/v2/1%2Al4Rq3rIZpwBxKtJhU0li2A.png" alt="AWS EC2 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Setting up AWS EC2 for Running Jupyter Notebook on GPU in the Cloud by Margaret Maynard-Re](https://margaretmz.medium.com/setting-up-aws-ec2-for-running-jupyter-notebook-on-gpu-c281231fad3f)；原图及商标权利归原权利人。*

**背景与选择：** 早年网站要先买物理服务器，安装系统、签机房合同；一次活动预测错流量，可能付钱买一堆闲置服务器，也可能宕机。2006 年 EC2 团队把机器变成软件可调用的实例，创业者不用先承担长周期资本开支，AWS 则承担利用率和容量管理。

**成长故事：** 2006-08-25 首发 Linux 小实例 beta，一种规格、一个区域、按小时租；2008 EBS 提供持久块存储，2009 自动伸缩、负载均衡、CloudWatch、VPC 补齐生产系统。随后引入 Spot、预留和 Savings Plans 改变支付选择；2017 Nitro 将虚拟化网络、安全等功能卸载，2018 Graviton 后自研芯片覆盖工作负载；2026 实例从通用计算扩展到训练、推理、裸金属与本地 Outposts。平台的利润取决于芯片、能源、网络与池化利用率，不只是虚拟机台数。

**关键数据：** AWS 2026-08-25 官方二十周年披露：首发一类 m1.small、一个 Region，至 2026 超过 1200 种实例、39 个区域；这一数字不是同一地域可用规格或 EC2 收入。

**竞争对手与验证：** 早期机房托管、自购服务器；如今 Azure VM、Google Compute Engine、Oracle OCI 与裸金属。EC2 实例和兼容生态很广，但迁移、出站流量和闲置资源成本可能较高；GPU 容量也依区而异。固定相同并发、可靠性与软件许可证，跑四周 P95、每成功请求总成本与恢复测试。

**参阅资料：** [AWS 起源](https://aws.amazon.com/about-aws/our-origins/) · [2026 EC2 二十周年](https://aws.amazon.com/blogs/aws/happy-20th-birthday-amazon-ec2/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p07"></a>

## 07 · AWS RDS

**场景引入（虚构示例）：** 一个工程师凌晨接到数据库故障告警。云主机在跑，但备份、补丁和故障切换仍靠他。

![AWS RDS｜租了服务器，为何还要租数据库？](../product-visuals/01-amazon-p07.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[2009 RDS 首发公告](https://aws.amazon.com/blogs/aws/introducing-rds-the-amazon-relational-database-service/)。 [放大图](../product-visuals/01-amazon-p07.svg)。*


<img src="https://swac.blog/wp-content/uploads/2024/12/AWS-RDS-010.png" alt="AWS RDS 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：NoSQL Vs. SQL On AWS: Choosing Between DynamoDB And RDS (Use Cases, Pros & Cons) The SWAC ](https://swac.blog/nosql-vs-sql-on-aws-choosing-between-dynamodb-and-rds-use-cases-pros-cons-2/)；原图及商标权利归原权利人。*

**背景与选择：** EC2 解决机器采购后，写业务的人仍需安装 MySQL、打补丁、备份与调整副本。租机没有解决数据库运维。Amazon 选择兼容成熟关系型引擎而非强迫客户重写 SQL，让旧应用也可先迁移一小库。

**成长故事：** 2009-10 MySQL 5.1 beta，可通过 API 在分钟级创建实例；2011 Oracle、2012 SQL Server、2013 PostgreSQL、2015 MariaDB 与 Aurora 随后加入；Multi-AZ、只读副本、快照及后来的 RDS Proxy 等补齐可用性与连接管理。Aurora 自研存储则是另一条产品路线；RDS 不替客户设计索引、迁移应用或执行权限治理。

**关键数据：** 2009 年首版支持 MySQL 5.1；2015 官方回顾称当时已提供六类引擎（MySQL、Oracle、SQL Server、PostgreSQL、Aurora、MariaDB）。未单列收入。

**补充证据：** 2009 年 10 月 26 日首发公告明确写明可经 API 或命令行在分钟级启动完整 MySQL 5.1 数据库实例。产品最初卖的是减少数据库搭建和维护时间；2015 年 MariaDB 公告回顾已新增多种关系型引擎。 [2009 RDS 首发公告](https://aws.amazon.com/blogs/aws/introducing-rds-the-amazon-relational-database-service/)。

**竞争对手与验证：** 自管 MySQL/PostgreSQL、Azure SQL/Database for PostgreSQL、Google Cloud SQL、专门托管数据库厂商。RDS 减运维时间但引擎版本、网络与跨云迁移有边界；试点比较恢复时间、故障切换、P95 查询和 DBA 工时。

**参阅资料：** [2009 首发](https://aws.amazon.com/blogs/aws/introducing-rds-the-amazon-relational-database-service/) · [2015 MariaDB 与引擎回顾](https://aws.amazon.com/blogs/aws/amazon-rds-update-mariadb-is-now-available/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p08"></a>

## 08 · AWS Lambda

![Lambda：有事时才调用一段程序](../visuals/aws-lambda.svg)

**先读懂产品：** 不用为每个短任务维持常驻服务器；不代表无需管理应用。 验证：冷启动、重复事件、失败重试、权限及总成本。 [资料：Lambda首发公告](https://press.aboutamazon.com/2014/11/amazon-web-services-announces-aws-lambda) · [放大图](../visuals/aws-lambda.svg)。

<img src="https://mars-images.imgix.net/seobot/screenshots/aws.amazon.com-2085eb80b4c1534da2cb98b336e3a408.jpg?auto=compress" alt="AWS Lambda 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AWS Lambda Getting Started: First Steps](https://awsforengineers.com/blog/aws-lambda-getting-started-first-steps/)；原图及商标权利归原权利人。*

**背景与选择：** 用户上传一张头像，服务器也许只忙几百毫秒，其他 23 小时可能闲着；EC2 的租用仍要求开发者管理运行环境。2014 年选择将计费和控制面再缩小到事件触发的函数，程序员只提交代码、配置触发条件和权限，云方负责调度。

**成长故事：** 2014-11 re:Invent 预览（最初 Node.js），2015 正式可用并逐步支持更多语言、API Gateway 和消息队列；2018 最大运行时长提升至 15 分钟，随后 Provisioned Concurrency 解决部分冷启动需求，2020 容器镜像及 2022 SnapStart 扩展部署和启动性能。2025 Durable Functions 等探索长流程持久化。Lambda 自身替代部分常驻 EC2，但新业务又会带来 S3、队列、数据库与日志需求；持续高负荷或长任务则可能更适合容器/实例。

**关键数据：** 2024 年四季度 AWS 十周年回顾：月度客户超过 150 万、每月处理数十万亿请求。是 AWS 自述服务量，不是单独财务；2018 后常规函数上限 15 分钟，具体限制按模式和现行文档。

**竞争对手与验证：** Azure Functions、Google Cloud Run functions、Cloudflare Workers，自建容器或 EC2。不同平台在运行时、边缘分布、并发、工具与供应商锁定上有差异。选择峰谷明显、可重试的工作负载，四周对照冷启动 P95、失败/重复率、成功请求总成本。

**参阅资料：** [2014 首发](https://press.aboutamazon.com/2014/11/amazon-web-services-announces-aws-lambda) · [2024 十周年规模及更新](https://aws.amazon.com/blogs/compute/serverless-icymi-q4-2024/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p09"></a>

## 09 · SageMaker AI

<img src="https://d1.awsstatic.com/sagemaker/2022whiteupdate/overview-page/SageMaker%20Features.cafa389a0fa0e1c51230d9a4b68b4cce90e2dbfe.png" alt="SageMaker AI 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Amazon SageMaker AI全托管服务开发平台 - AWS云服务](https://aws.amazon.com/cn/sagemaker/)；原图及商标权利归原权利人。*

**背景与选择：** 模型在笔记本能跑，进入企业却要找数据、准备算力、部署端点、监测漂移；2017 年机器学习团队把几个月重复搭环境看成云产品机会。

**成长故事：** 2017-11 推出按构建、训练和部署拆分的托管流程；后续 Studio、训练调参、模型注册、监测使 notebook 到部署有可重复路径；2024 推出新版 SageMaker，原 ML 平台改称 SageMaker AI，统一 Studio 连接数据分析及 AI。2026 产品持续更新；模型仍需客户验证偏差、漂移和成本。

**关键数据：** 2017 首发包含 10 种预装优化的常用算法（厂商公告口径）；2024 品牌与平台重组，未披露 AI 产品独立收入。

**竞争对手与验证：** Vertex AI、Azure Machine Learning、Databricks、Kubeflow/自管开源栈。托管流程减搭建时间但增加平台依赖；对照从数据到已验收端点的时间、可复现性和训练推理全成本。

**参阅资料：** [2017 SageMaker 初版](https://aws.amazon.com/blogs/aws/sagemaker/) · [2024 平台演进](https://aws.amazon.com/blogs/aws/introducing-the-next-generation-of-amazon-sagemaker-the-center-for-all-your-data-analytics-and-ai/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p10"></a>

## 10 · AWS Graviton

<img src="https://www.aboutamazon.com/_next/image?q=100&amp;url=https%3A%2F%2Fassets.aboutamazon.com%2Fdims4%2Fdefault%2Ffcc87ef%2F2147483647%2Fstrip%2Ftrue%2Fcrop%2F1600x900%2B0%2B0%2Fresize%2F1320x743%21%2Fquality%2F90%2F%3Furl%3Dhttps%253A%252F%252Famazon-blogs-brightspot.s3.amazonaws.com%252Fa4%252F88%252F0a976a694d4ebd03c1520db97de1%252Faa-jul2024-aws-graviton4-standard-inline-v7-1600x900.jpg&amp;w=1920" alt="AWS Graviton 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AWS cloud computing chip Graviton4 is generally available](https://www.aboutamazon.com/news/aws/graviton4-aws-cloud-computing-chip)；原图及商标权利归原权利人。*

**背景与选择：** AWS 自己支付每个机柜的电费和处理器成本；大量 Web、Java、微服务、数据库负载不必永久锁定 x86。以 ARM 自研 CPU 在已有 EC2 客户中试验，每一代能直接比较真实工作负载。

**成长故事：** 2018 A1 首次推出 Graviton，2019/2020 Graviton2 M6g 等进入主流；后续 G3/G4 提升计算、内存与能效，2025 预览 G5，2026 推进 M9g 等实例。关键不是客户换芯片概念，而是镜像、依赖、语言运行时与托管服务能低成本运行。

**关键数据：** 2018 首代；2026 EC2 周年回顾记录第五代及新实例。厂商相对性能/价格随规格负载而异，不宣称任何应用节省固定百分比。

**竞争对手与验证：** AMD EPYC、Intel Xeon、Google Axion、Azure Cobalt；ARM 可能有软件迁移成本。比较同一服务的每万成功请求成本、P99、能耗和工程迁移时间。

**参阅资料：** [Graviton 芯片历史](https://www.aboutamazon.com/news/aws/what-is-aws-graviton) · [EC2 二十周年](https://aws.amazon.com/blogs/aws/happy-20th-birthday-amazon-ec2/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p11"></a>

## 11 · AWS Inferentia

<img src="https://i.blogs.es/318d6c/inferentia/1366_521.jpg" alt="AWS Inferentia 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Con AWS Inferentia, Amazon desembarca también en el mercado de los chips de inteligencia a](https://www.xataka.com/robotica-e-ia/aws-inferentia-amazon-desembarca-tambien-mercado-chips-inteligencia-artificial)；原图及商标权利归原权利人。*

**背景与选择：** 训练完成后每一次推理都消耗计算，大规模服务常重复执行相同模型；GPU 通用性强但特定推理也许可更便宜。AWS 选择让自研推理加速芯片通过 EC2 和编译栈出售。

**成长故事：** 2018 宣布 Inferentia，2019 Inf1 商用，用 Neuron SDK 编译模型；2023 Inf2 针对更大生成模型提高容量与互联。服务可用不是框架全面兼容，模型转换、算子限制和批处理可能影响工程成本。

**关键数据：** Inf1 2019、Inf2 2023-04 正式可用；以厂商 EC2 二十周年公告佐证，未披露独立销量。

**竞争对手与验证：** NVIDIA GPU、Google TPU、AMD Instinct，亦可使用 CPU。对等模型、精度和延迟预算下测每百万 token 成本、吞吐、编译适配和出错回退。

**参阅资料：** [EC2 二十周年](https://aws.amazon.com/blogs/aws/happy-20th-birthday-amazon-ec2/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p12"></a>

## 12 · AWS Trainium

<img src="https://img.digitimes.com/newsshow/20260520vl208_files/2_2b.jpg" alt="AWS Trainium 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Amazon's AI chip push gains ground as Nvidia remains central to AWS](https://www.digitimes.com/news/a20260520VL208/amazon-aws-ai-chip-nvidia-software.html)；原图及商标权利归原权利人。*

**背景与选择：** 训练大模型需要多芯片高速通信和昂贵算力；AWS 已经有云 GPU 用户，若能自建专门训练芯片，可能提供成本替代并降低供给集中风险。

**成长故事：** 2020 公布 Trainium，2022 Trn1 商用；2024 Trn2 加大集群规模，自研 Neuron 支持训练/推理；2026 公布 Trainium3SR 有限预览等推理优化，Trainium4 当时仍是未来计划。自研并不消除 GPU 竞争；分布式训练软件、网络和模型正确率决定是否能规模迁移。

**关键数据：** 2022 首个 Trn1；2026-12 Trainium3SR 公告为有限预览，不当成普及销量；AWS 没有独立披露单芯片营业收入。

**竞争对手与验证：** NVIDIA CUDA/Hopper/Blackwell、AMD Instinct、Google TPU。固定数据、模型损失目标、训练时间和互联，在两次实验中比较总训练费用、失败重跑率与软件改造成本。

**参阅资料：** [2026-12 Trainium3SR 公告](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip) · [EC2 二十周年](https://aws.amazon.com/blogs/aws/happy-20th-birthday-amazon-ec2/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p13"></a>

## 13 · Bedrock

**场景引入（虚构示例）：** 客服部门想用云端模型，法务问数据到哪，研发还担心下个月换模型要重写接口。

![Bedrock｜选大模型之前，为什么先选择入口？](../product-visuals/01-amazon-p13.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[2023 Bedrock GA 公告](https://aws.amazon.com/blogs/aws/amazon-bedrock-is-now-generally-available-build-and-scale-generative-ai-applications-with-foundation-models/)。 [放大图](../product-visuals/01-amazon-p13.svg)。*


<img src="https://outils.ai/shots/amazon-bedrock.jpg" alt="Bedrock 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Amazon Bedrock: points positifs, négatifs, et alternatives](https://outils.ai/u/amazon-bedrock)；原图及商标权利归原权利人。*

**背景与选择：** 企业面对新模型时，直接买 API、训练自有模型或自建 GPU 集群均要处理数据权限、身份、安全和版本替换。一套统一托管入口有机会复用 AWS 已有客户与治理环境。

**成长故事：** 2023-04 公布、9-28 正式可用；先提供 Amazon 与其他供应商基础模型，随后加入知识库、Agents、Guardrails 等能力。客户可按需要切换模型或用自己的数据检索；2026 继续探索智能路由与推理效率。平台要让供应商愿意加入，也要让客户能按真实质量选择，不能用模型数量替代价值。

**关键数据：** 2023 GA；2026 年 12 月 Bedrock Gateway 等处于受限预览；产品独立销售额未披露。

**竞争对手与验证：** Azure AI Foundry、Google Vertex AI、直接使用 OpenAI/Anthropic API 或自建开源推理。托管便于身份和计费，但抽象可能无法第一时间支持新特性；固定同一批业务评测，比较通过验收成本、质量、隐私和退出迁移。

**参阅资料：** [2023 Bedrock GA 公告](https://aws.amazon.com/blogs/aws/amazon-bedrock-is-now-generally-available-build-and-scale-generative-ai-applications-with-foundation-models/) · [2026 re:Invent 发布汇总](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p14"></a>

## 14 · Bedrock AgentCore

<img src="https://cdn.sanity.io/images/ghjnhoi4/production/c20dc71dfda950d464ee0183020b1cd4127eea20-3024x1890.png" alt="Bedrock AgentCore 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Top 13 Enterprise Agent Builder Platforms for 2026](https://vellum.ai/blog/top-13-ai-agent-builder-platforms-for-enterprises)；原图及商标权利归原权利人。*

**背景与选择：** Agent 原型能用工具，生产部署却要为每组会话、身份、记忆、日志、沙箱及故障恢复重造基础设施。AWS 选择如早期 S3/EC2 一样拆成可组合的组件，不把用户锁在单模型或 Agent 框架。

**成长故事：** 2025-07-16 预览，10-13 正式可用，运行环境、Gateway、Identity、Memory、Observability 等可独立采购，增加 VPC/PrivateLink、A2A 等企业支持。2026 CLI、模型回退、Greenlight 预览进一步探索治理与稳定性；在金融/运维场景，批准与审计不能交由模型自行决定。

**关键数据：** 2025-10 GA 时公告 Runtime 支持最长 8 小时执行与会话隔离；不是每次任务保证成功或最新配额。厂商未披露独立收入。

**竞争对手与验证：** Azure Agent Service、Vertex AI Agent Engine、LangGraph/LangSmith、自建 Kubernetes；比较模型可替换、权限和追踪、部署工时及成本。以 200 个只读任务四周试点，越权写操作零容忍，测成功任务总成本。

**参阅资料：** [2025 AgentCore 正式可用](https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available/) · [2026 re:Invent 公告](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p15"></a>

## 15 · Kindle

**场景引入（虚构示例）：** 出差时读完一本纸书。如果下一本书在旅店就能买到，读者买的是内容和连续阅读体验。

![Kindle｜从买书到读书，中间还能少哪一步？](../product-visuals/01-amazon-p15.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[Introducing-Amazon-Kindle - US Press Center](https://press.aboutamazon.com/news-releases/news-release-details/introducing-amazon-kindle/)。 [放大图](../product-visuals/01-amazon-p15.svg)。*


<img src="https://www.jaybrokers.com/products/kindle_original.jpg" alt="Kindle 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Sell Kindle & Trade In INSTANT Cash Offer Jay Brokers](https://www.jaybrokers.com/sell/amazon-kindle-tablet)；原图及商标权利归原权利人。*

**背景与选择：** 网上书店仍要打印、库存、配送，读者想在旅途中即时拿到下一本书。必须同时处理阅读屏幕、网络购书和出版社授权，才不是另一台难用的电子阅读器。

**成长故事：** 2007 以电子墨水和无线购书切入，随后 Kindle 2、Paperwhite、应用跨设备同步，以及 Kindle Direct Publishing 给作者自出版入口。书城购买和阅读进度创造持续关系，设备收入不是全部；封闭格式、地域授权和纸书偏好限制规模。

**关键数据：** 2007-11 首发 399 美元、超过 9 万本可购书（公司首发公告）；独立销量不常披露。

**竞争对手与验证：** 索尼 Reader、Kobo、iPad 阅读应用、纸书和图书馆。比较内容可得、阅读舒适、换设备迁移及价格。

**参阅资料：** [Introducing-Amazon-Kindle - US Press Center](https://press.aboutamazon.com/news-releases/news-release-details/introducing-amazon-kindle/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p16"></a>

## 16 · AWS SQS

<img src="https://miro.medium.com/v2/resize%3Afit%3A1400/1%2AqDuYmQ_5Ux9IPuEu5qqbgQ.png" alt="AWS SQS 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Top 6 message queues for distributed architectures by IcePanel Medium](https://icepanel.medium.com/top-6-message-queues-for-distributed-architectures-a3cbabf08993)；原图及商标权利归原权利人。*

**背景与选择：** 两台服务同时上线、同时故障会把订单流程绑死；把待处理事件放在队列可让接单与发货独立扩缩。

**成长故事：** 2004 早期 beta，2006 正式服务，API 发送/接收/删除消息；后来长轮询、死信队列、FIFO 与 Lambda event source 等补齐可靠异步处理。消息可能重复，应用仍须幂等；不能把队列当永久仓库。

**关键数据：** 2006 发布；FIFO 于 2016 推出，标准队列与 FIFO 语义不同，具体吞吐按现行配额。

**竞争对手与验证：** RabbitMQ、Kafka、Azure Service Bus、Cloud Pub/Sub；需要按顺序、延迟、重放和成本选择，不将队列与流日志混为一谈。

**参阅资料：** [Amazon SQS turns 20: Two decades of reliable messaging at scale AWS News Blog](https://aws.amazon.com/blogs/aws/amazon-sqs-turns-20-two-decades-of-reliable-messaging-at-scale/) · [Amazon SQS turns 20: Two decades of reliable messaging at scale AWS News Blog](https://aws.amazon.com.cdn.amazon.com/blogs/aws/amazon-sqs-turns-20-two-decades-of-reliable-messaging-at-scale/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p17"></a>

## 17 · AWS CloudFront

<img src="https://jetpack-labs.s3.us-west-2.amazonaws.com/devopschat/screenshots/aws-cloudfront-1772865808.png" alt="AWS CloudFront 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：DevOpsChat AWS CloudFront](https://www.devopschat.co/hub/aws-cloudfront)；原图及商标权利归原权利人。*

**背景与选择：** 对象放在美国时，海外用户每次下载远程文件都要跨海，源服务器会在热门内容爆发时被压垮。客户要求自服务全球分发，而非单独谈 CDN 大合同。

**成长故事：** 2008 推 CloudFront 按用量计费，和 S3 联接；之后支持动态内容、HTTPS、流媒体、边缘函数与 WAF；源保护、缓存命中与安全规则逐渐成为关键。

**关键数据：** 2008 首发期 14 个边缘位置（公司公告）；当前覆盖规模随公告变化，非单独收入。

**竞争对手与验证：** Akamai、Cloudflare、Fastly、其他 CDN；比较缓存命中、首字节延迟、回源、流量费及威胁治理。

**参阅资料：** [Amazon-Web-Services-Launches-Amazon-CloudFront-a-Self-Service-Pay-as-You-Go-Content-Delive](https://press.aboutamazon.com/2008/11/amazon-web-services-launches-amazon-cloudfront-a-self-service-pay-as-you-go-content-delivery-service) · [Distribute Your Content With Amazon CloudFront AWS News Blog](https://aws.amazon.com/blogs/aws/distribute-your-content-with-amazon-cloudfront/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p18"></a>

## 18 · AWS EBS

<img src="https://www.bleepstatic.com/images/news/companies/a/amazon/aws/ebs/power-loss-data-loss/ebs-features.jpg" alt="AWS EBS 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Amazon AWS Outage Shows Data in the Cloud is Not Always Safe](https://www.bleepingcomputer.com/news/technology/amazon-aws-outage-shows-data-in-the-cloud-is-not-always-safe/)；原图及商标权利归原权利人。*

**背景与选择：** 早期 EC2 终止实例后本地数据消失；运行数据库的人需要独立于虚拟机寿命的块设备。S3 对象接口并不能直接替代操作系统磁盘。

**成长故事：** 2008 EBS 上线，可以绑定 EC2 并独立保留，快照支持备份；后续 SSD、预置 IOPS、gp2/gp3、io2 与更高级耐久规格让存储行为可按工作负载选择。

**关键数据：** 2008 公告：首发块卷从 1 GB 到 1 TB、可附加到 EC2；现行规格按卷型不同，不拿 S3 对象规模类比。

**竞争对手与验证：** Azure Managed Disks、Google Persistent Disk、本地 NVMe；比较延迟、IOPS、吞吐、快照恢复和跨区故障边界。

**参阅资料：** [Amazon EBS (Elastic Block Store) – Bring Us Your Data AWS News Blog](https://aws.amazon.com/blogs/aws/amazon-elastic/?sc_channel=el&trk=d8ec3b19-0f37-4f8c-8c12-189f913e205c) · [Amazon-Web-Services-Launches-the-Amazon-Elastic-Block-Store-for-Amazon-EC2 - US Press Cent](https://press.aboutamazon.com/2008/8/amazon-web-services-launches-the-amazon-elastic-block-store-for-amazon-ec2) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p19"></a>

## 19 · AWS VPC

<img src="https://cdn-media-0.freecodecamp.org/2020/11/aws-vpc-module.png" alt="AWS VPC 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：How to Secure Your Workloads on AWS](https://www.freecodecamp.org/news/how-to-secure-your-workloads-on-aws/)；原图及商标权利归原权利人。*

**背景与选择：** 企业不愿把内网服务直接暴露到公网；2006 共享云计算要符合企业网络分段、地址规划与数据边界，才接得到原有 IT 系统。

**成长故事：** 2009 私有云网络预览，把 EC2 放在逻辑隔离地址段并连公司网络；后续 Peering、私有端点、Transit Gateway 等支持多账户、多区域组织。网络复杂度越高越要验证路由、权限和出站费用。

**关键数据：** 2009 beta；2011 扩展通用可用性，初期按 VPN 小时/传输计费；无独立营收。

**竞争对手与验证：** Azure Virtual Network、Google VPC、自建专网；比较隔离、审计、路由复杂度、跨区费用与混合云连接。

**参阅资料：** [Introducing Amazon Virtual Private Cloud (VPC) AWS News Blog](https://aws.amazon.com.cdn.amazon.com/blogs/aws/introducing-amazon-virtual-private-cloud-vpc/) · [Amazon-Web-Services-Extends-Amazon-Virtual-Private-Cloud-Amazon-VPC - US Press Center](https://press.aboutamazon.com/2011/3/amazon-web-services-extends-amazon-virtual-private-cloud-amazon-vpc) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p20"></a>

## 20 · AWS DynamoDB

<img src="https://assets.seobotai.com/awsforengineers.com/67e9dd1d283d21cbd67b7818/c15678d4bd2c9fe294cb6ed2081a0c04.jpg" alt="AWS DynamoDB 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：DynamoDB Export to S3: Step-by-Step Guide](https://awsforengineers.com/blog/dynamodb-export-to-s3-step-by-step-guide/)；原图及商标权利归原权利人。*

**背景与选择：** 亚马逊内部海量购物车等系统难用单一关系数据库处理全部增长；在高并发键值访问里，固定模式和水平扩展比复杂联表更重要。

**成长故事：** 2007 Dynamo 论文公开经验；2012 DynamoDB 托管 NoSQL 上线；2017 Global Tables、2018 on-demand 容量及后来 PITR、Streams 等扩展多区和流处理。写热点、索引设计及一致性选择不能由服务商包办。

**关键数据：** 2012-01-18 发布，宣称毫秒级稳定性能；这不保证所有访问模式相同延迟，产品收入未单列。

**竞争对手与验证：** MongoDB Atlas、Google Bigtable/Firestore、Azure Cosmos DB、Cassandra；按访问模式验证每请求费用、热点、跨区一致性和迁移。

**参阅资料：** [Amazon-Web-Services-Launches-Amazon-DynamoDB--A-New-NoSQL-Database-Service-Designed-for-th](https://press.aboutamazon.com/2012/1/amazon-web-services-launches-amazon-dynamodb-a-new-nosql-database-service-designed-for-the-scale-of-the-internet) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p21"></a>

## 21 · AWS Redshift

<img src="https://mars-images.imgix.net/seobot/screenshots/aws.amazon.com-503608b39a157b22d5d0661b8419a212.jpg?auto=compress" alt="AWS Redshift 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AWS Glue Data Quality Best Practices 2024](https://awsforengineers.com/blog/aws-glue-data-quality-best-practices-2024/)；原图及商标权利归原权利人。*

**背景与选择：** 企业的分析库常需采购昂贵专用硬件与 DBA；来自零售和日志的批量扫描与在线交易数据库是不同需求，需要列存、并行处理和数据压缩。

**成长故事：** 2012-11 有限预览、2013 正式上线；后续 Spectrum 查询 S3、RA3 存算分离、Serverless 与数据共享减少专用集群预置。与 S3、Glue 的协同让数据治理成为新入口，但查询模式及资源预算仍需管理。

**关键数据：** 2012 公告宣称低于每 TB 每年 1000 美元（当时定价场景）；不适用所有当前配置。

**竞争对手与验证：** Snowflake、BigQuery、Databricks SQL、传统 Teradata；固定同一数据量与查询集比较总账单、并发、数据搬运和治理。

**参阅资料：** [Amazon-Web-Services-Announces-Amazon-Redshift - US Press Center](https://press.aboutamazon.com/2012/11/amazon-web-services-announces-amazon-redshift) · [Amazon-Web-Services-Makes-Amazon-Redshift-Available-to-All-Customers - US Press Center](https://press.aboutamazon.com/news-releases/news-release-details/amazon-web-services-makes-amazon-redshift-available-all/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p22"></a>

## 22 · AWS Aurora

<img src="https://image.slidesharecdn.com/tr4buildingwithpurpose-builtdatabasesdd-191121124557/75/AWS-Cloud-Experience-CA-Bases-de-Datos-en-AWS-distintas-necesidades-distintos-sabores-13-2048.jpg" alt="AWS Aurora 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AWS Cloud Experience CA: Bases de Datos en AWS: distintas necesidades, distintos sabores P](https://www.slideshare.net/slideshow/aws-cloud-experience-ca-bases-de-datos-en-aws-distintas-necesidades-distintos-sabores/196016038)；原图及商标权利归原权利人。*

**背景与选择：** RDS 管理传统引擎后，客户仍在高吞吐、复制与恢复之间取舍；AWS 希望以兼容 MySQL 的接口减少应用重写，同时自行设计分布式存储层。

**成长故事：** 2014 宣布、2015 GA；后续 PostgreSQL 兼容、全局数据库、Serverless/Serverless v2 支持更多弹性场景。兼容不等于完全相同语义与扩展，迁移需测试。

**关键数据：** 2014 发布时厂商称特定基准最高可达 MySQL 的 5 倍吞吐；应按公告配置解读，不作普遍性能保证。

**竞争对手与验证：** 自管 MySQL、PostgreSQL、Cloud SQL/AlloyDB、PolarDB；真实业务验证复制延迟、恢复、事务吞吐与成本。

**参阅资料：** [Amazon-Web-Services-Announces-Amazon-Aurora - US Press Center](https://press.aboutamazon.com/2014/11/amazon-web-services-announces-amazon-aurora) · [Amazon-Web-Services-Makes-Amazon-Aurora-Available-to-All-Customers - US Press Center](https://press.aboutamazon.com/2015/7/amazon-web-services-makes-amazon-aurora-available-to-all-customers) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p23"></a>

## 23 · AWS ECS

<img src="https://docs.aws.amazon.com/images/hands-on/latest/deploy-docker-containers/images/interface-controls-buttons.png" alt="AWS ECS 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Deploy Docker Containers on Amazon ECS - Deploy Docker Containers on Amazon ECS](https://docs.aws.amazon.com/hands-on/latest/deploy-docker-containers/deploy-docker-containers.html)；原图及商标权利归原权利人。*

**背景与选择：** Docker 让应用打包简单，生产却要决定容器跑在哪台机、失败后怎么办、如何管理集群。AWS 先把已有 EC2 资源组织成容器调度服务。

**成长故事：** 2014 预览、2015 正式可用；Task definition、Service、负载均衡与 ECR 等降低运行门槛；2017 Fargate 让 ECS 用户不必管宿主机，随后 Capacity Providers、Service Connect 等增强编排。

**关键数据：** 2024 年四季度 AWS 自报 ECS 每周启动超过 24 亿容器任务、超过 65% 新 AWS 容器客户使用 ECS（非客户总份额）。

**竞争对手与验证：** Kubernetes/EKS、Nomad、Cloud Run；ECS AWS 原生集成简单但跨云可移植性需衡量，测部署时间、故障恢复和集群利用率。

**参阅资料：** [公司原章与参考资料](../cases/01-amazon.md#参考资料)。（本项主要沿用公司原章资料；图片出处仅用于视觉核对，不代表单项数字均有独立来源。）

[返回产品导航](#产品导航)

<a name="p24"></a>

## 24 · AWS EKS

<img src="https://d2908q01vomqb2.cloudfront.net/7b52009b64fd0a2a49e6d8a939753077792b0554/2018/06/07/eks-ga-console-1169x630.png" alt="AWS EKS 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Amazon ECS for Kubernetes (EKS) – 정식 출시 Amazon Web Services 한국 블로그](https://aws.amazon.com/ko/blogs/korea/amazon-eks-now-generally-available/)；原图及商标权利归原权利人。*

**背景与选择：** Kubernetes 已形成跨环境标准，客户不愿为迁云重写编排清单，又不愿自己维护控制平面。AWS 在 ECS 之外接纳生态标准。

**成长故事：** 2017 公布，2018-06 GA；提供托管 Kubernetes 控制平面，后续托管节点组、Fargate、IRSA、EKS Anywhere 与 Auto Mode 等减少集群生命周期维护。升级版本、工作负载和网络仍是客户责任。

**关键数据：** 2018-06 正式服务；不同 Kubernetes 版本支持周期与定价需查官方，不披露单独销售。

**竞争对手与验证：** GKE、Azure AKS、OpenShift、自管 Kubernetes。比较升级停机、控制平面费、节点成本、可移植性及运维时间。

**参阅资料：** [AWS-Announces-General-Availability-of-Amazon-EKS - US Press Center](https://press.aboutamazon.com/2018/6/aws-announces-general-availability-of-amazon-eks) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p25"></a>

## 25 · AWS Fargate

<img src="https://media.licdn.com/dms/image/v2/D5612AQFqens8bpKo4g/article-cover_image-shrink_720_1280/article-cover_image-shrink_720_1280/0/1712471025747?e=2147483647&amp;t=3HvXBXCIycat8Lf6Yy09ldcvQrbC6KYFCa5DWosWqwE&amp;v=beta" alt="AWS Fargate 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Unleashing the Power of AWS Fargate: Simplifying Containerized Applications](https://www.linkedin.com/pulse/unleashing-power-aws-fargate-simplifying-applications-megha-sood-plutc)；原图及商标权利归原权利人。*

**背景与选择：** 调度容器之后，选 EC2 容量、补丁、节点分配仍占工程时间；偶发任务的宿主机可能空转。

**成长故事：** 2017-11 先支持 ECS，2019 EKS 增加 Fargate；按任务 vCPU/内存资源时长收费，隔离运行，工程团队无需预置宿主机。运行限制和网络成本意味着高密度长期运行可以继续选 EC2。

**关键数据：** 2017 初始发布；官方产品说明以 vCPU 和内存用量计费，非“免费宿主机”。

**竞争对手与验证：** Cloud Run、Azure Container Apps/ACI、EC2 节点、Kubernetes Autopilot；比较同一任务启动耗时、长时计算费和控制需求。

**参阅资料：** [Introducing AWS Fargate - AWS](https://aws.amazon.com/id/about-aws/whats-new/2017/11/introducing-aws-fargate-a-technology-to-run-containers-without-managing-infrastructure/?nc1=h_ls) · [AWS Fargate: A Product Overview AWS Compute Blog](https://aws.amazon.com/blogs/compute/aws-fargate-a-product-overview/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p26"></a>

## 26 · AWS Nitro

<img src="https://cdn-ak.f.st-hatena.com/images/fotolife/m/mtjune/20250711/20250711112132.jpg" alt="AWS Nitro 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AWS Summit Japan 2025 に参加してきました - Gunosy Tech Blog](https://tech.gunosy.io/entry/aws_summit_2025)；原图及商标权利归原权利人。*

**背景与选择：** 虚拟机管理程序承担存储、网络、安全等工作会占用主机 CPU 并扩大信任边界。AWS 从 Annapurna Labs 自研硬件能力中寻找卸载路径。

**成长故事：** 2017 Nitro System 亮相，专用卡、轻量 hypervisor 及安全芯片分离功能；随后推动更多实例种类、裸金属和加速网络，Nitro Enclaves 提供隔离执行。2026 新代 Nitro 相关能力继续公布。

**关键数据：** 2017 Nitro，2026 二十周年回顾；硬件不是单卖给企业的芯片收入，主要嵌在 EC2 服务。

**竞争对手与验证：** 传统 hypervisor、云厂商 DPU/SmartNIC、AMD Pensando、NVIDIA BlueField。测试 IO 负载、可隔离性、主机开销和故障恢复。

**参阅资料：** [EC2 二十周年](https://aws.amazon.com/blogs/aws/happy-20th-birthday-amazon-ec2/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p27"></a>

## 27 · Amazon Q

<img src="https://d1.awsstatic.com/reInvent/reinvent-2023/pdp/amazon-q/Q-PDP-Images_Tabbed_Your-Business.7db9d42b83ee823dc0147cf06df40f08b62273d2.jpg" alt="Amazon Q 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AI Coding & Dev Tools - Amazon Q - AWS](https://aws.amazon.com/q/)；原图及商标权利归原权利人。*

**背景与选择：** 企业数据在多个应用和文档里，员工不会把每天需要的答案写成程序；开发者则希望在 IDE 里理解已有仓库。AWS 选择面向业务知识和开发任务两条入口。

**成长故事：** 2023 re:Invent 预览，2024-04 Amazon Q Business / Developer GA；业务版连接授权内容源，开发版支持代码建议、解释与迁移。2026 产品线持续调整，不能只用聊天次数证明生产力。

**关键数据：** 2024 官方 GA 公告区分业务与开发场景；席位或用量价格随版本变化，无独立营收。

**竞争对手与验证：** Microsoft Copilot、Google Gemini for Workspace、GitHub Copilot、ChatGPT Enterprise、Claude Code。比较权限继承、证据引用、通过测试的任务时间和纠错成本。

**参阅资料：** [AWS-Announces-General-Availability-of-Amazon-Q-the-Most-Capable-Generative-AI-Powered-Assi](https://press.aboutamazon.com/2024/4/aws-announces-general-availability-of-amazon-q-the-most-capable-generative-ai-powered-assistant-for-accelerating-software-development-and-leveraging-companies-internal-data) · [AWS-Announces-Amazon-Q-to-Reimagine-the-Future-of-Work - US Press Center](https://press.aboutamazon.com/2023/11/aws-announces-amazon-q-to-reimagine-the-future-of-work) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p28"></a>

## 28 · AWS Glue

<img src="https://000035.awsstudygroup.com/images/8-backup/1/0001.png?featherlight=false&amp;width=90pc" alt="AWS Glue 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Create Glue Crawler :: S3 SECURITY BEST PRACTICES](https://000035.awsstudygroup.com/4-createdatacatalog/4.1-creategluecrawler/)；原图及商标权利归原权利人。*

**背景与选择：** 数据仓和数据湖中有大量不同格式、来源，分析师往往先花时间建 ETL 集群与目录，工具之间还重复维护 schema。

**成长故事：** 2017 GA，托管 ETL 与 Data Catalog，使用 Spark 等执行变换；随后 Crawler、Glue Studio、交互会话、流式 ETL 等扩充数据准备路径，并与 S3、Redshift、SageMaker 协同。

**关键数据：** 2017-08 正式可用，目录与作业按不同资源计费；未单列产品收入。

**竞争对手与验证：** Azure Data Factory、Google Dataflow/Dataproc、Airflow、dbt/Spark 自管。比较数据正确率、迟到数据恢复、每 GB 处理费用及工程时长。

**参阅资料：** [Amazon-Web-Services-Makes-AWS-Glue-Available-To-All-Customers - US Press Center](https://press.aboutamazon.com/2017/8/amazon-web-services-makes-aws-glue-available-to-all-customers) · [Introducing AWS Glue: A Simple, Flexible, and Cost-Effective Extract, Transfer, and Load (](https://aws.amazon.com/fr/about-aws/whats-new/2017/08/introducing-aws-glue-a-simple-flexible-and-cost-effective-extract-transfer-and-load-etl-service/) · [公司原章与参考资料](../cases/01-amazon.md#参考资料)。

[返回产品导航](#产品导航)
