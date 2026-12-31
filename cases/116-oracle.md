# 甲骨文（Oracle）｜为什么卖数据库的公司，后来会建设全球云数据中心？

[目录](../README.md) · [历史地图](../history/README.md) · [拳头产品与竞争对手](#拳头产品与竞争对手) · [先读图](#图解开场) · [公司档案](#公司档案) · [重量级产品成长史](#重量级产品成长史) · [逐项产品故事](../products/116-oracle.md) · [文化与员工发展](#企业文化商业地位与员工发展) · [护城河](../frameworks/03-moat.md) · [第二增长曲线](../frameworks/02-second-curve.md)

## 图解开场

[企业软件生态：一笔订单如何穿过六类软件](../visuals/enterprise-software-stack.svg)

![为什么卖数据库的公司，后来会建设全球云数据中心？](../visuals/116-oracle.svg)

- **读图重点：** 将查询和数据管理产品化，再把客户已有的事务、ERP、数据库运维与计算基础设施接到云端。
- **带着问题读故事：** 为什么卖数据库的公司，后来会建设全球云数据中心？

*原创商业机制示意；不是定量因果。[历史资料](https://www.oracle.com/corporate/) · [放大图](../visuals/116-oracle.svg)。*

## 案例正文

### 一笔交易不该散在许多文件里

假设银行的转账记录存在多个文件，查询余额、追溯历史、并发写入都很麻烦。1970年代关系模型逐步成熟，Ellison、Miner和Oates选择把SQL数据库从理论与项目做成标准软件。1979年Oracle V2商业化；1983年V3用跨平台能力扩大客户。

### 数据库成为企业账本后，谁也不愿轻易搬家

企业的存货、账务与订单需要稳定的数据层。数据库许可证、维护、备份、工具与培训形成多年使用关系，也带来切换成本。Oracle再扩展至企业应用并用收购补齐软件组合；这不仅是卖更大的数据库，而是把自己嵌进客户工作流。

### 把原来的本地软件搬到云端并争取新的AI算力需求

Exadata软硬结合，2016推出裸金属云服务；OCI经营计算、网络、存储和数据基础设施。2026第二财季IaaS快速增长，但数据中心合同、剩余履约义务、实际营收和自由现金流必须分开，不能把合同规模当利润。

## 拳头产品与竞争对手

这些不是同一年度的产品清单。先明确需求，顺着每条选择与产品成长史，看实际证据能不能支撑当时的判断。

| 产品或业务 | 同时期或该市场对手／替代方案与验证 | 关键数据或限制 |
| --- | --- | --- |
| [Oracle Database关系数据库](../products/116-oracle.md#p01) | IBM Db2、Microsoft SQL Server、PostgreSQL及云数据库；以同数据量、并发、合规、恢复和许可证成本比较。 | V2 1979、V3 1983；FY27Q2软件营收56亿美元是广义软件分部，不等于数据库单品收入。 |
| [E-Business Suite与Fusion Cloud ERP](../products/116-oracle.md#p02) | SAP S/4HANA、Workday、Microsoft Dynamics、用友；大型跨国企业迁移复杂度、行业模板和本地合规不同。 | Oracle FY27Q2广义云应用SaaS收入43亿美元，同比增长10%，不是Fusion ERP单品收入。 |
| [Exadata数据库一体机](../products/116-oracle.md#p03) | IBM Power/Db2、自建通用服务器与存储、云数据库专用实例；不能用厂家峰值当客户实测。 | 官方2026复盘将Exadata创新追溯18年；未单独披露收入。 |
| [Oracle Cloud Infrastructure（OCI）](../products/116-oracle.md#p04) | AWS EC2、Azure、Google Cloud；分别测试计算网络、GPU集群、数据迁移、地区可用性、故障与成本。 | FY27Q2云IaaS营收100亿美元（+146%）；新云基础设施合同420亿美元；合同金额非已确认收入。 |

![甲骨文（Oracle）历史路线](../atlas/116-oracle.svg)

[放大路线图](../atlas/116-oracle.svg) · 对照阅读 · [工业革命后企业帝国历史地图](../history/README.md)

![工业革命以来的产业接力](../images/industrial-timeline.svg)

这张原创历史图把不同产业放在一条接力线上，并不表示单向必然因果。可沿上游动力、运输、材料和信息基础设施继续读其他企业。

## 公司档案

<img src="https://upload.wikimedia.org/wikipedia/commons/e/e1/Oracle_Corporation_logo.svg" alt="甲骨文（Oracle）：历史或较后时期的品牌标志，非必然创立时版本" width="120">

**起点：** 1977 年；美国。案例围绕 关系数据库、企业应用、云基础设施 展开，年份指历史案例起点，而非所有现有法律实体的注册时间。

**标志来源：** [历史或较后时期的品牌标志，非必然创立时版本](https://commons.wikimedia.org/wiki/File:Oracle_Corporation_logo.svg)。

<img src="https://upload.wikimedia.org/wikipedia/commons/1/12/Oracle_Headquarters_Redwood_Shores.jpg" alt="Oracle历史Redwood Shores园区实拍（非当前总部声明）" width="480">

**图片来源：** [Oracle历史Redwood Shores园区实拍（非当前总部声明）](https://commons.wikimedia.org/wiki/File:Oracle_Headquarters_Redwood_Shores.jpg)（Wikimedia Commons 原始文件页含作者与许可，远程引用不复制原文件；展示版本不一定为首发）。

### 主要产品与服务

- [Oracle Database关系数据库](../products/116-oracle.md#p01) — 关系表和SQL让应用与物理存储解耦；产品化还需要事务一致性、并发、恢复、权限和可移植性。选择通用数据库比为每家企业定制文件系统更可重复。
- [E-Business Suite与Fusion Cloud ERP](../products/116-oracle.md#p02) — 数据库客户也需要标准业务流程。以套件连通账务、采购、供应链，人事等，通过主数据、流程与权限降低重复录入；把应用迁往SaaS降低单独升级负担。
- [Exadata数据库一体机](../products/116-oracle.md#p03) — 把数据库、计算、智能存储和高速连接预集成；通过存储侧处理减少传输并保持数据库兼容，客户希望可靠扩展而非自行拼装。
- [Oracle Cloud Infrastructure（OCI）](../products/116-oracle.md#p04) — 从裸金属计算和虚拟网络切入，把数据库专业能力延伸至云；既承接已有客户迁移，也向GPU集群新客户竞争。

### 关键时间点

- 1977 SDL创立：数据库创业
- 1979 Oracle V2：SQL商品化
- 1983 V3：跨平台
- 2000 E-Business Suite：企业应用
- 2008 Exadata：专用系统
- 2016 裸金属云服务：OCI路径
- 2026FY27Q2 IaaS 100亿美元：云基建

**最新核对节点：** FY2027 Q2营收221亿美元，同比+38%；云收入143亿，其中IaaS100亿、SaaS43亿；RPO 6380亿美元是待履约金额，非营收。[资料](https://www.oracle.com/news/announcement/q2fy27-earnings-release-2026-12-14/)。

### 商业亮点

将查询和数据管理产品化，再把客户已有的事务、ERP、数据库运维与计算基础设施接到云端。

## 重量级产品成长史

**资料核对：2026-12-31。** 本章独立拆解 4 项重量级产品与业务制度。[完整逐产品故事](../products/116-oracle.md)。历史主体已退出或拆分时，仅叙述可核对的历史终点，并标记后续继承者；不能把现在继承公司的规模当原公司的规模。

- [Oracle Database关系数据库](../products/116-oracle.md#p01) — 关系表和SQL让应用与物理存储解耦；产品化还需要事务一致性、并发、恢复、权限和可移植性。选择通用数据库比为每家企业定制文件系统更可重复。
- [E-Business Suite与Fusion Cloud ERP](../products/116-oracle.md#p02) — 数据库客户也需要标准业务流程。以套件连通账务、采购、供应链，人事等，通过主数据、流程与权限降低重复录入；把应用迁往SaaS降低单独升级负担。
- [Exadata数据库一体机](../products/116-oracle.md#p03) — 把数据库、计算、智能存储和高速连接预集成；通过存储侧处理减少传输并保持数据库兼容，客户希望可靠扩展而非自行拼装。
- [Oracle Cloud Infrastructure（OCI）](../products/116-oracle.md#p04) — 从裸金属计算和虚拟网络切入，把数据库专业能力延伸至云；既承接已有客户迁移，也向GPU集群新客户竞争。

### SMART 产品选择与验收

- **Specific（具体）：** 为什么卖数据库的公司，后来会建设全球云数据中心？
- **Measurable（可衡量）：** 以企业订单库做8周负载及恢复测试：记录TPS、P95、RPO/RTO、运行费用、迁移复杂度，再决定切换。
- **Achievable（可实现）：** 先验证最小可交付产品／工程，核对资金、技能、供货及安全条件。
- **Relevant（相关）：** IBM Db2、Microsoft SQL Server、PostgreSQL及云数据库；以同数据量、并发、合规、恢复和许可证成本比较。
- **Time-bound（时限）：** 按产品场景设一段完整试验或运营周期；设退出条件。
- 这是读者复盘的验收方案，并非历史企业内部KPI。[史料](https://www.oracle.com/corporate/)。

## 企业文化、商业地位与员工发展

工程和销售共同服务关键企业系统；以性能、稳定、续约及客户风险控制衡量。大型账户与合规场景对交付和可审计性要求高。 云建设和数据库SLA可能伴随夜间值班、迁移窗口；销售有配额，不能代替所在组实际工时。

[文化、福利、晋升及风险专题](../culture/116-oracle.md) · [中美／历史薪酬专题](../compensation/116-oracle.md)。

## 影像与资料

**影像或档案：** [Oracle历史Redwood Shores园区实拍（非当前总部声明）](https://commons.wikimedia.org/wiki/File:Oracle_Headquarters_Redwood_Shores.jpg)。该资料为原始／馆藏图片档案，不冒充视频。

### 参考资料

- [公司／历史档案](https://www.oracle.com/corporate/)
- [最近核对节点](https://www.oracle.com/news/announcement/q2fy27-earnings-release-2026-12-14/)
- [Levels.fyi职级年化薪酬快照](https://www.levels.fyi/companies/oracle/salaries/software-engineer/locations/united-states)
- [Oracle 10-K](https://www.sec.gov/Archives/edgar/data/1341439/000119312526277521/orcl-20260531.htm)
- [Oracle Database关系数据库证据](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/introduction-to-oracle-database.html)
- [E-Business Suite与Fusion Cloud ERP证据](https://go.oracle.com/go?Src=1260040)
- [Exadata数据库一体机证据](https://www.oracle.com/database/technologies/exadata/exadata-dmg/)
- [Oracle Cloud Infrastructure（OCI）证据](https://blogs.oracle.com/cloud-infrastructure/tip-of-the-iceberg)
