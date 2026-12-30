# 云计算帝国｜同一张照片，为什么会有四张不同的云账单？

[专题目录](README.md) · [AWS](../products/01-amazon.md#p05) · [Azure](../products/10-microsoft.md#p06) · [Google Cloud](../products/02-google.md#p11) · [阿里云](../products/07-alibaba.md#p05)

**资料核对：2026-12-30。** 本文的市场份额为同一机构全球基础设施服务估算，财务披露单列；产品对应关系指相似用途，并非协议、性能和价格完全等价。

## 先从一个普通人的订单开始

假设一家电商公司在大促期间收到成千上万张商品照片，还要保存订单、识别图片并回答售后问题。早年 CTO 不得不先买服务器、硬盘、数据库软件，再估计旺季会有多少用户。买得太多，淡季浪费；买得太少，用户流失。

云的核心选择，是把原来必须提前买断的能力拆成可以租用的服务：数据存储、计算、数据库、消息、AI。四家公司出售的概念相似，但获取客户的路径不一样。

![同一个订单系统的四朵云](figures/cloud-workload.svg)

## 四条道路，如何汇入同一条赛道

| 公司 | 当年的背景与第一个关键选择 | 逐步放大的路径 | 代表产品 | 客户为什么愿意试 | 何时该考虑替代 |
| --- | --- | --- | --- | --- | --- |
| AWS | Amazon 内部重复建设基础设施，把通用能力标准化 | 2006 S3/EC2 → 2009 RDS → 2014 Lambda → 2023 Bedrock | EC2、S3、RDS、Lambda、EKS、Bedrock | 模块丰富、原生云团队已有经验 | 高出站费用、事务语义、监管和新地区容量约束 |
| Azure | 企业已有 Windows、Office、目录和服务器软件，微软把企业IT关系伸向云 | 2008 公布 Windows Azure → 2010 商用 → 2012后 IaaS/Linux → 2014 更名 → 云与模型平台 | VM、Blob、Functions、Azure SQL、AKS、Microsoft Foundry | 已有企业目录、授权、协作与混合云 | 许可条款、跨云依赖、容量与团队实际技能 |
| Google Cloud | 搜索、广告和内部数据处理依赖大规模分布式系统 | App Engine/Google Cloud → GCE、BigQuery → GKE、Cloud TPU → Vertex AI/Gemini | Compute Engine、Cloud Storage、Cloud SQL、GKE、Vertex AI | 数据分析、容器与AI团队可复用工具链 | 特定算子适配、区域、迁移与企业支持成本 |
| 阿里云 | 电商峰值与重复IT建设，向外部企业开放 | 2009 成立 → 飞天、ECS、OSS → 数据库与区域 → 2023 Qwen → 2026 云和计算新分部 | ECS、OSS、ApsaraDB RDS、ACK、Function Compute、Model Studio | 中文本地场景、已有区域部署、通义开放或托管路线 | 跨境数据、国际地域、API兼容和退出方案 |

完整故事见四家公司的原章与产品档案。产品名和相似用途参照 [Google Cloud 2026-12-08 服务对照](https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison)、[阿里云产品页](https://www.alibabacloud.com/en)。

**真正有用的云服务对照表**

| 用户的工作 | AWS | Azure | Google Cloud | 阿里云 |
| --- | --- | --- | --- | --- |
| 跑长时间应用 | EC2 | Virtual Machines | Compute Engine | ECS |
| 存图片/备份 | S3 | Blob Storage | Cloud Storage | OSS |
| 事件触发计算 | Lambda | Azure Functions | Cloud Run functions | Function Compute |
| 关系型数据库 | RDS | Azure SQL Database／Azure Database for PostgreSQL 等 | Cloud SQL | ApsaraDB RDS |
| 容器编排 | EKS | AKS | GKE | ACK |
| 模型应用/托管 | Bedrock | Microsoft Foundry | Vertex AI | Model Studio（百炼） |

不是一对一替换说明。迁移要逐项检查身份、消息重放、数据库 SQL 和事务、网络、冷热分层、出站计费、支持的版本及地域。

## 全球市场位置：领先者增长，不代表份额必然上升

![全球云基础设施服务市场2026 Q2和Q3份额](figures/cloud-share.svg)

据 Synergy 估计，2026 Q2 全球该市场收入 1,434 亿美元、同比增长 43%；Q3 为 1,677 亿美元、同比增长 55%。统计 IaaS、PaaS 与托管私有云。前三家 Q2 份额 28/20/15%，Q3 26/19/16%；合计从 63% 到 61%（均为约数）。其余是所有其他提供商的合计，不是阿里云的份额。份额下降不等于绝对营收下降。

来源：[Synergy Q2 报告](https://www.srgresearch.com/articles/q2-cloud-market-passes-143-billion-highest-growth-rate-in-eight-years)、[Synergy Q3 报告](https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion)。市场估计未直接采用下表财务分部的营收作为分子。

## 同期财报：规模和盈利口径不能偷换

![四家云相关披露收入与增速，均截至2026年9月30日](figures/cloud-revenue.svg)

| 2026-09-30止三个月 | 披露收入（十亿美元） | 同比 | 经营口径 |
| --- | ---: | ---: | --- |
| AWS | 45.984 | +39.3% | AWS分部经营利润约178亿美元（按公告四舍五入） |
| Azure | 33.165 | +48% | 微软 FY27 Q1 新分部下单列Azure产品收入，2025同期22.384；未单列Azure经营利润 |
| Google Cloud | 30.7 | +103% | Cloud分部经营利润111亿美元，含GCP、其他业务与TPU系统销售等 |
| 阿里巴巴 AI Cloud and Compute Services | 9.094（人民币609.73亿元） | +53% | 新口径含 Cloud Intelligence、T-Head；调整后EBITA 88.38亿元人民币，外部客户收入同比+64% |

公司披露的范围不同，以上金额不是四家可直接相加的市场总量或份额。Azure 的口径重述、Google 的TPU系统销售、阿里新分部与内部交易都要注明；调整后EBITA与经营利润也不能直接对比。来源：[Amazon Q3](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx) · [Microsoft FY27 Q1](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast) · [Alphabet Q3电话会](https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx) · [Alibaba 九月季](https://home.alibabagroup.com/en-US/document-2060213191907999744) · [阿里分部口径](https://data.alibabagroup.com/ecms-files/1567773279/72cd036e-23ef-47fe-a49a-12053cfb7ec1/September%20Quarter%202026%20Results.pdf)。

## 选云不是选Logo：真正的竞争单位是一张成功的账单

![云选型成本构成及退出压力测试](figures/cloud-cost.svg)

假设同一个系统一年有效请求量相同，实际性能满足同一 SLO。云A仅计算费60万元，看似比云B的70万元便宜；若存储/网络35万对20万、运维及迁移摊销25万对15万，两者分别120万、105万。只有相同可靠性及业务效果才可比较。这组数字为教学假设，非任何云厂商报价。

**四周 SMART 验收建议（读者试点，并非厂家内部KPI）：**

- 第1周：固定100条业务样本、测试地域、峰值请求量、安全与P95延迟目标；记录现有系统成本和人工。
- 第2周：四云中选两家部署最小等价系统，记录计算、存储、流量、支持、数据库、许可证与人工。
- 第3周：注入故障、测试备份恢复、权限回收、迁出小样本；以恢复时间、数据恢复点、P95和失败率验证，不只看平均。
- 第4周：计算每千个**成功业务请求**的全成本；仅在必须项通过且总成本/风险改善时扩量。未通过的数据合规或权限要求必须停止。

[回到全部专题](README.md)
