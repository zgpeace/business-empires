# 帕兰泰尔（Palantir）｜为什么它将数据模型、决策流程与AI动作连在一起，而不只卖分析仪表板？

[目录](../README.md) · [历史地图](../history/README.md) · [拳头产品与竞争对手](#拳头产品与竞争对手) · [先读图](#图解开场) · [公司档案](#公司档案) · [重量级产品成长史](#重量级产品成长史) · [逐项产品故事](../products/121-palantir.md) · [文化与员工发展](#企业文化商业地位与员工发展) · [护城河](../frameworks/03-moat.md) · [第二增长曲线](../frameworks/02-second-curve.md)

## 图解开场

[企业软件生态：一笔订单如何穿过六类软件](../visuals/enterprise-software-stack.svg)

![为什么它将数据模型、决策流程与AI动作连在一起，而不只卖分析仪表板？](../visuals/121-palantir.svg)

- **读图重点：** 用领域对象、关系、动作及权限把分散数据变成可操作的业务状态。
- **带着问题读故事：** 为什么它将数据模型、决策流程与AI动作连在一起，而不只卖分析仪表板？

*原创商业机制示意；不是定量因果。[历史资料](https://www.sec.gov/Archives/edgar/data/1321655/000119312521060650/d65934d10k.htm) · [放大图](../visuals/121-palantir.svg)。*

## 案例正文

### 先面对信息分散的难题

机构拥有多套数据库；字段定义不一，分析人员难以把信息关联。早期Gotham面向政府等复杂场景，现场工程师帮助客户形成可用的数据系统。

### 从看清情况转向改变情况

商业客户需要识别工单、供应商、库存、设备以及相互关系。Foundry把数据工程、分析与Ontology连接：不只是查表，也表达可受控的动作。

### AI接入后真正的护城河是上下文与权限

LLM能写文字，但不天然知道哪些采购订单存在、谁可批准或者要回滚到何处。Apollo和AIP把部署、工具执行和权限纳入运行路径；隐私、数据治理及权力滥用必须认真对待。

## 拳头产品与竞争对手

这些不是同一年度的产品清单。先明确需求，顺着每条选择与产品成长史，看实际证据能不能支撑当时的判断。

| 产品或业务 | 同时期或该市场对手／替代方案与验证 | 关键数据或限制 |
| --- | --- | --- |
| [Gotham数据融合](../products/121-palantir.md#p01) | IBM数据集成与分析、SAS、Snowflake及定制系统；按用例而非品牌宽泛比较。 | 公司2020年10-K将Gotham列为核心平台；未单拆收入。 |
| [Foundry企业数据平台](../products/121-palantir.md#p02) | Databricks、Snowflake、Microsoft Fabric及SAP数据工具；优势边界在整合到行动的路径与成本。 | 2016推出；2026Q3美国商业营收9.84亿美元涵盖整个商业业务。 |
| [Ontology业务对象与动作模型](../products/121-palantir.md#p03) | 语义层、知识图谱、数据目录、BPM和自建领域模型；它们部分重合而非同类完全等价。 | 公开文档定义对象、链接与动作；Ontology非独立收入分部。 |
| [Apollo持续部署](../products/121-palantir.md#p04) | Argo CD、Flux、GitHub Actions、Harness等；分别比较断网环境、治理与可移植性。 | 公开架构介绍跨环境持续交付；无独立收入。 |
| [AIP人工智能平台](../products/121-palantir.md#p05) | Microsoft Copilot Studio、Databricks Mosaic AI、Snowflake Cortex、自建Agent。 | 2026Q3集团收入23.13亿美元，非AIP收入。 |

![帕兰泰尔（Palantir）历史路线](../atlas/121-palantir.svg)

[放大路线图](../atlas/121-palantir.svg) · 对照阅读 · [工业革命后企业帝国历史地图](../history/README.md)

![工业革命以来的产业接力](../images/industrial-timeline.svg)

这张原创历史图把不同产业放在一条接力线上，并不表示单向必然因果。可沿上游动力、运输、材料和信息基础设施继续读其他企业。

## 公司档案

<img src="https://upload.wikimedia.org/wikipedia/commons/1/13/Palantir_Technologies_logo.svg" alt="帕兰泰尔（Palantir）：历史或较后时期的品牌标志，非必然创立时版本" width="120">

**起点：** 2003 年；美国。案例围绕 数据融合、Ontology、部署与AI平台 展开，年份指历史案例起点，而非所有现有法律实体的注册时间。

**标志来源：** [历史或较后时期的品牌标志，非必然创立时版本](https://commons.wikimedia.org/wiki/File:Palantir_Technologies_logo.svg)。

<img src="https://upload.wikimedia.org/wikipedia/commons/8/86/Palantir_2022.jpg" alt="2022 NHS Confederation会议Palantir展位实拍" width="480">

**图片来源：** [2022 NHS Confederation会议Palantir展位实拍](https://commons.wikimedia.org/wiki/File:Palantir_2022.jpg)（Wikimedia Commons 原始文件页含作者与许可，远程引用不复制原文件；展示版本不一定为首发）。

### 主要产品与服务

- [Gotham数据融合](../products/121-palantir.md#p01) — 建立数据连接、匹配、关联分析及权限控制，让授权分析员能联合检索；数据准确和隐私约束是前提。
- [Foundry企业数据平台](../products/121-palantir.md#p02) — 将ETL、数据谱系、分析、应用和操作接口连接，令业务实际使用统一数据模型而不只是一次性报表。
- [Ontology业务对象与动作模型](../products/121-palantir.md#p03) — 将实体映射为对象类型，将关系映射为链接，将业务改变封装为受权限约束的动作；将数据、逻辑和控制连接。不只是知识图谱，也不是自动真相。
- [Apollo持续部署](../products/121-palantir.md#p04) — 把应用版本管理、配置、发布、监控和回退抽象到统一持续交付平台，避免每个环境重做。
- [AIP人工智能平台](../products/121-palantir.md#p05) — 在数据权限和Ontology动作上连接模型、工具、评估、人工审批；用权限和状态变化判定结果。

### 关键时间点

- 2003 创办：数据融合
- 早期 Gotham：政府机构
- 2016 Foundry：企业平台
- 2020 上市：正式披露
- 2021前后 Apollo商业化：跨环境部署
- 2023 AIP：AI接入
- 2026Q3 集团营收23.13亿美元：规模

**最新核对节点：** 2026Q3营收23.134亿美元（+96%），美国商业收入9.84亿美元（+148%），不是Ontology/AIP单独收入。[资料](https://www.palantir.com/q3-2026-letter/en/)。

### 商业亮点

用领域对象、关系、动作及权限把分散数据变成可操作的业务状态。

## 重量级产品成长史

**资料核对：2026-12-31。** 本章独立拆解 5 项重量级产品与业务制度。[完整逐产品故事](../products/121-palantir.md)。历史主体已退出或拆分时，仅叙述可核对的历史终点，并标记后续继承者；不能把现在继承公司的规模当原公司的规模。

- [Gotham数据融合](../products/121-palantir.md#p01) — 建立数据连接、匹配、关联分析及权限控制，让授权分析员能联合检索；数据准确和隐私约束是前提。
- [Foundry企业数据平台](../products/121-palantir.md#p02) — 将ETL、数据谱系、分析、应用和操作接口连接，令业务实际使用统一数据模型而不只是一次性报表。
- [Ontology业务对象与动作模型](../products/121-palantir.md#p03) — 将实体映射为对象类型，将关系映射为链接，将业务改变封装为受权限约束的动作；将数据、逻辑和控制连接。不只是知识图谱，也不是自动真相。
- [Apollo持续部署](../products/121-palantir.md#p04) — 把应用版本管理、配置、发布、监控和回退抽象到统一持续交付平台，避免每个环境重做。
- [AIP人工智能平台](../products/121-palantir.md#p05) — 在数据权限和Ontology动作上连接模型、工具、评估、人工审批；用权限和状态变化判定结果。

### SMART 产品选择与验收

- **Specific（具体）：** 为什么它将数据模型、决策流程与AI动作连在一起，而不只卖分析仪表板？
- **Measurable（可衡量）：** 以合成数据试点60天，对匹配准确率、授权边界、误报和审计核验。
- **Achievable（可实现）：** 先验证最小可交付产品／工程，核对资金、技能、供货及安全条件。
- **Relevant（相关）：** IBM数据集成与分析、SAS、Snowflake及定制系统；按用例而非品牌宽泛比较。
- **Time-bound（时限）：** 按产品场景设一段完整试验或运营周期；设退出条件。
- 这是读者复盘的验收方案，并非历史企业内部KPI。[史料](https://www.sec.gov/Archives/edgar/data/1321655/000119312521060650/d65934d10k.htm)。

## 企业文化、商业地位与员工发展

重视任务成果、跨职能现场工程师和复杂项目沟通；公司使命和项目选择可能引发伦理争议。 现场客户、关键系统发布与项目交付存在压力；不推断平均工时。

[文化、福利、晋升及风险专题](../culture/121-palantir.md) · [中美／历史薪酬专题](../compensation/121-palantir.md)。

## 影像与资料

**影像或档案：** [2022 NHS Confederation会议Palantir展位实拍](https://commons.wikimedia.org/wiki/File:Palantir_2022.jpg)。该资料为原始／馆藏图片档案，不冒充视频。

### 参考资料

- [公司／历史档案](https://www.sec.gov/Archives/edgar/data/1321655/000119312521060650/d65934d10k.htm)
- [最近核对节点](https://www.palantir.com/q3-2026-letter/en/)
- [Levels.fyi职级年化薪酬快照](https://www.levels.fyi/companies/palantir/salaries/software-engineer/levels/software-engineer/locations/united-states)
- [Levels.fyi地域岗位均值](https://www.levels.fyi/companies/palantir/salaries/software-engineer/levels/software-engineer/locations/greater-seattle-area)
- [Palantir美国岗位福利](https://jobs.lever.co/palantir/34b3a697-6e22-4751-befd-0b7921abbd5f)
- [Palantir Ontology官方文档与示意图](https://www.palantir.com/docs/foundry/ontology/overview/)
- [Gotham数据融合证据](https://www.sec.gov/Archives/edgar/data/1321655/000119312521060650/d65934d10k.htm)
- [Foundry企业数据平台证据](https://www.palantir.com/platforms/foundry)
- [Ontology业务对象与动作模型证据](https://www.palantir.com/docs/foundry/ontology/overview/)
- [Apollo持续部署证据](https://www.palantir.com/docs/foundry/architecture-center/platforms)
- [AIP人工智能平台证据](https://www.palantir.com/docs/foundry/aip)
