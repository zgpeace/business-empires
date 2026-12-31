# 甲骨文（Oracle） · 重量级产品与业务独立故事

[完整案例](../cases/116-oracle.md) · [工业革命后帝国地图](../history/README.md) · [全部产品图解](../product-visuals/README.md)

**本篇图解入口：** 每个产品独立绘制四步决策图；档案图展示具体历史版本，非当前宣传或首发实物的推定。场景为虚构教学引入。资料核对截至 **2026-12-31**；没有单品收入或份额则不冒用集团数字。

[Oracle Database关系数据库](#p01) · [E-Business Suite与Fusion Cloud ERP](#p02) · [Exadata数据库一体机](#p03) · [Oracle Cloud Infrastructure（OCI）](#p04)

<a name="p01"></a>

## 01 · Oracle Database关系数据库

**场景引入（虚构示例）：** 会计想查某客户三月转账，却得在文件里逐行翻。

![Oracle Database关系数据库：原需求、选择、扩张与验证](../product-visuals/116-oracle-p01.svg)

*原创产品决策与成长图。起点资料：[历史或产品档案](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/introduction-to-oracle-database.html)。图中箭头为机制示意。*

*原创产品机制示意图（非产品实拍）；具体产品界面、设备和史料可点下方官方产品／历史来源查看（页面或有图片及动态演示）。*

**背景与选择：** 关系表和SQL让应用与物理存储解耦；产品化还需要事务一致性、并发、恢复、权限和可移植性。选择通用数据库比为每家企业定制文件系统更可重复。

**成长故事：** 1977创业；1979 V2商业化；1983 V3支持不同硬件；1985 V5支持客户端/服务器，后来RAC、分区、自动化管理逐步增加企业级能力。迁移成本来自多年应用依赖，不只是SQL语法。

**关键数据：** V2 1979、V3 1983；FY27Q2软件营收56亿美元是广义软件分部，不等于数据库单品收入。

**竞争对手与验证：** IBM Db2、Microsoft SQL Server、PostgreSQL及云数据库；以同数据量、并发、合规、恢复和许可证成本比较。

**SMART复盘（教学方案，非该公司历史内部KPI）：** Specific：明确上文的具体需求。Measurable／Achievable：以企业订单库做8周负载及恢复测试：记录TPS、P95、RPO/RTO、运行费用、迁移复杂度，再决定切换。 Relevant：回到该产品实际使用场景，而不是只看规模。Time-bound：以表述的试点或运营周期为限，数据不足时先小规模取证；安全、质量与现金流不可牺牲。

**参阅资料：** [产品／历史资料](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/introduction-to-oracle-database.html) · [主体或近期节点](https://www.oracle.com/news/announcement/q2fy27-earnings-release-2026-12-14/)。


<a name="p02"></a>

## 02 · E-Business Suite与Fusion Cloud ERP

**场景引入（虚构示例）：** 财务、采购、销售各用不同表，月末要人工对账。

![E-Business Suite与Fusion Cloud ERP：原需求、选择、扩张与验证](../product-visuals/116-oracle-p02.svg)

*原创产品决策与成长图。起点资料：[历史或产品档案](https://go.oracle.com/go?Src=1260040)。图中箭头为机制示意。*

*原创产品机制示意图（非产品实拍）；具体产品界面、设备和史料可点下方官方产品／历史来源查看（页面或有图片及动态演示）。*

**背景与选择：** 数据库客户也需要标准业务流程。以套件连通账务、采购、供应链，人事等，通过主数据、流程与权限降低重复录入；把应用迁往SaaS降低单独升级负担。

**成长故事：** 2000前后E-Business Suite 11i整合ERP；PeopleSoft等扩展应用版图；Fusion Cloud ERP把交付模式转为订阅与云更新，面向企业财务、供应链、分析。

**关键数据：** Oracle FY27Q2广义云应用SaaS收入43亿美元，同比增长10%，不是Fusion ERP单品收入。

**竞争对手与验证：** SAP S/4HANA、Workday、Microsoft Dynamics、用友；大型跨国企业迁移复杂度、行业模板和本地合规不同。

**SMART复盘（教学方案，非该公司历史内部KPI）：** Specific：明确上文的具体需求。Measurable／Achievable：一个地区先跑两个月结及采购订单，比较错误率、关账天数、用户采用率、总成本并准备退出方案。 Relevant：回到该产品实际使用场景，而不是只看规模。Time-bound：以表述的试点或运营周期为限，数据不足时先小规模取证；安全、质量与现金流不可牺牲。

**参阅资料：** [产品／历史资料](https://go.oracle.com/go?Src=1260040) · [主体或近期节点](https://www.oracle.com/news/announcement/q2fy27-earnings-release-2026-12-14/)。


<a name="p03"></a>

## 03 · Exadata数据库一体机

**场景引入（虚构示例）：** 查询遇到海量表，普通服务器把太多无关数据拉回计算层。

![Exadata数据库一体机：原需求、选择、扩张与验证](../product-visuals/116-oracle-p03.svg)

*原创产品决策与成长图。起点资料：[历史或产品档案](https://www.oracle.com/database/technologies/exadata/exadata-dmg/)。图中箭头为机制示意。*

*原创产品机制示意图（非产品实拍）；具体产品界面、设备和史料可点下方官方产品／历史来源查看（页面或有图片及动态演示）。*

**背景与选择：** 把数据库、计算、智能存储和高速连接预集成；通过存储侧处理减少传输并保持数据库兼容，客户希望可靠扩展而非自行拼装。

**成长故事：** 2008形成数据库机器路径，持续更新处理器、存储、网络与软件；随后部署形态扩展到本地和云，专用系统在高负载场景价值需同通用方案比较。

**关键数据：** 官方2026复盘将Exadata创新追溯18年；未单独披露收入。

**竞争对手与验证：** IBM Power/Db2、自建通用服务器与存储、云数据库专用实例；不能用厂家峰值当客户实测。

**SMART复盘（教学方案，非该公司历史内部KPI）：** Specific：明确上文的具体需求。Measurable／Achievable：同SQL、数据与恢复条件压测四周，比较查询P95、吞吐、授权、能耗和升级成本。 Relevant：回到该产品实际使用场景，而不是只看规模。Time-bound：以表述的试点或运营周期为限，数据不足时先小规模取证；安全、质量与现金流不可牺牲。

**参阅资料：** [产品／历史资料](https://www.oracle.com/database/technologies/exadata/exadata-dmg/) · [主体或近期节点](https://www.oracle.com/news/announcement/q2fy27-earnings-release-2026-12-14/)。


<a name="p04"></a>

## 04 · Oracle Cloud Infrastructure（OCI）

**场景引入（虚构示例）：** 企业不愿维护机房，但数据库和AI负载需要隔离、网络和算力。

![Oracle Cloud Infrastructure（OCI）：原需求、选择、扩张与验证](../product-visuals/116-oracle-p04.svg)

*原创产品决策与成长图。起点资料：[历史或产品档案](https://blogs.oracle.com/cloud-infrastructure/tip-of-the-iceberg)。图中箭头为机制示意。*

*原创产品机制示意图（非产品实拍）；具体产品界面、设备和史料可点下方官方产品／历史来源查看（页面或有图片及动态演示）。*

**背景与选择：** 从裸金属计算和虚拟网络切入，把数据库专业能力延伸至云；既承接已有客户迁移，也向GPU集群新客户竞争。

**成长故事：** 2016裸金属服务公开推出，增加块/对象存储、IAM、网络等；后续分布式云、数据库跨云和AI算力需求扩大商用。规模增长可能伴随巨额资本投入及客户集中。

**关键数据：** FY27Q2云IaaS营收100亿美元（+146%）；新云基础设施合同420亿美元；合同金额非已确认收入。

**竞争对手与验证：** AWS EC2、Azure、Google Cloud；分别测试计算网络、GPU集群、数据迁移、地区可用性、故障与成本。

**SMART复盘（教学方案，非该公司历史内部KPI）：** Specific：明确上文的具体需求。Measurable／Achievable：在90天内以一组固定训练或数据库负载跑多云测试，比较有效GPU小时、P95、SLA、跨云流量费和退出成本。 Relevant：回到该产品实际使用场景，而不是只看规模。Time-bound：以表述的试点或运营周期为限，数据不足时先小规模取证；安全、质量与现金流不可牺牲。

**参阅资料：** [产品／历史资料](https://blogs.oracle.com/cloud-infrastructure/tip-of-the-iceberg) · [主体或近期节点](https://www.oracle.com/news/announcement/q2fy27-earnings-release-2026-12-14/)。
