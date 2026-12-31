# ServiceNow｜为什么一个IT工单工具能成为全公司的流程枢纽？

[目录](../README.md) · [历史地图](../history/README.md) · [拳头产品与竞争对手](#拳头产品与竞争对手) · [先读图](#图解开场) · [公司档案](#公司档案) · [重量级产品成长史](#重量级产品成长史) · [逐项产品故事](../products/120-servicenow.md) · [文化与员工发展](#企业文化商业地位与员工发展) · [护城河](../frameworks/03-moat.md) · [第二增长曲线](../frameworks/02-second-curve.md)

## 图解开场

[企业软件生态：一笔订单如何穿过六类软件](../visuals/enterprise-software-stack.svg)

![为什么一个IT工单工具能成为全公司的流程枢纽？](../visuals/120-servicenow.svg)

- **读图重点：** 从工单到配置数据，再把可审计的流程复用于人事、客户服务与AI。
- **带着问题读故事：** 为什么一个IT工单工具能成为全公司的流程枢纽？

*原创商业机制示意；不是定量因果。[历史资料](https://www.servicenow.com/company/leadership/frederic-luddy.html) · [放大图](../visuals/120-servicenow.svg)。*

## 案例正文

### 修一台电脑却要找五个人

员工邮件报修，IT在表格里跟踪，发票和设备记录不关联。Luddy希望用网络上的简单应用替代复杂的本地IT服务工具；早期包括Phoenix Group等客户。

### 工单本身不是终点

故障背后的软件、服务器、依赖关系需要在同一模型中查询。ITSM、CMDB、ITOM与自动化结合，使流程能跨部门追踪状态。

### 把客服和人事变成同一种工作流

企业不必为每种服务重建请求、审批、分派、SLA和知识库；平台复用越多，迁移越困难。AI代理加入时需保证权限和审计。

## 拳头产品与竞争对手

这些不是同一年度的产品清单。先明确需求，顺着每条选择与产品成长史，看实际证据能不能支撑当时的判断。

| 产品或业务 | 同时期或该市场对手／替代方案与验证 | 关键数据或限制 |
| --- | --- | --- |
| [ITSM工单服务管理](../products/120-servicenow.md#p01) | BMC Helix、Atlassian Jira Service Management、Freshservice、自建工单；大型企业看治理与复杂流程。 | 2009公司报道业务增长；2026Q3订阅39.88亿美元属于全平台。 |
| [ITOM与CMDB](../products/120-servicenow.md#p02) | BMC、Datadog、Dynatrace、PagerDuty及开放监控；并非所有监控功能等价。 | 公开报告未单拆ITOM收入。 |
| [HR Service Delivery与ESM](../products/120-servicenow.md#p03) | Workday、SAP SuccessFactors、Microsoft/Jira工具、自建门户；人事记录系统与服务交付并不相同。 | 2025–26财报提供集团客户及订阅口径，未单拆HRSD。 |
| [Now Assist与AI代理](../products/120-servicenow.md#p04) | Microsoft Copilot、Salesforce Agentforce、Atlassian Rovo、内部Agent与监控工具。 | 2026Q3 cRPO136.5亿美元，属于全平台待履约口径。 |

![ServiceNow历史路线](../atlas/120-servicenow.svg)

[放大路线图](../atlas/120-servicenow.svg) · 对照阅读 · [工业革命后企业帝国历史地图](../history/README.md)

![工业革命以来的产业接力](../images/industrial-timeline.svg)

这张原创历史图把不同产业放在一条接力线上，并不表示单向必然因果。可沿上游动力、运输、材料和信息基础设施继续读其他企业。

## 公司档案

<img src="https://upload.wikimedia.org/wikipedia/commons/5/57/ServiceNow_logo.svg" alt="ServiceNow：历史或较后时期的品牌标志，非必然创立时版本" width="120">

**起点：** 2004 年；美国。案例围绕 IT服务管理、企业工作流与AI 展开，年份指历史案例起点，而非所有现有法律实体的注册时间。

**标志来源：** [历史或较后时期的品牌标志，非必然创立时版本](https://commons.wikimedia.org/wiki/File:ServiceNow_logo.svg)。

<img src="https://upload.wikimedia.org/wikipedia/commons/8/80/ServiceNowGlobalHQ.jpg" alt="ServiceNow办公园区实拍" width="480">

**图片来源：** [ServiceNow办公园区实拍](https://commons.wikimedia.org/wiki/File:ServiceNowGlobalHQ.jpg)（Wikimedia Commons 原始文件页含作者与许可，远程引用不复制原文件；展示版本不一定为首发）。

### 主要产品与服务

- [ITSM工单服务管理](../products/120-servicenow.md#p01) — 把事件、请求、问题、变更和知识库连接到统一工作台，以分派、SLA及审计避免请求丢失。云模式降低逐客户升级成本。
- [ITOM与CMDB](../products/120-servicenow.md#p02) — CMDB记录配置项和关系，ITOM发现资源、事件和服务依赖；将报警连接变更、工单与责任人。
- [HR Service Delivery与ESM](../products/120-servicenow.md#p03) — 把IT工单的申请、审批、任务和知识模型复用于人事和各部门，但隔离敏感资料与职责。
- [Now Assist与AI代理](../products/120-servicenow.md#p04) — 先用生成式AI总结、检索和建议，再允许在工作流权限内执行任务；依靠现有流程和配置数据，而不是只提供聊天。

### 关键时间点

- 2004 创办：简化IT服务
- 2009 SaaS增长：收入模式
- 2012 上市：企业扩张
- 2010年代 ITOM及非IT流程：横向复用
- 2023 Now Assist：生成式AI
- 2026Q3 订阅收入39.88亿美元：平台扩张

**最新核对节点：** 2026Q3收入41.06亿美元（+20.5%），订阅39.88亿（+21%），cRPO136.5亿。680家客户ACV超500万美元；均非单品收入。[资料](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)。

### 商业亮点

从工单到配置数据，再把可审计的流程复用于人事、客户服务与AI。

## 重量级产品成长史

**资料核对：2026-12-31。** 本章独立拆解 4 项重量级产品与业务制度。[完整逐产品故事](../products/120-servicenow.md)。历史主体已退出或拆分时，仅叙述可核对的历史终点，并标记后续继承者；不能把现在继承公司的规模当原公司的规模。

- [ITSM工单服务管理](../products/120-servicenow.md#p01) — 把事件、请求、问题、变更和知识库连接到统一工作台，以分派、SLA及审计避免请求丢失。云模式降低逐客户升级成本。
- [ITOM与CMDB](../products/120-servicenow.md#p02) — CMDB记录配置项和关系，ITOM发现资源、事件和服务依赖；将报警连接变更、工单与责任人。
- [HR Service Delivery与ESM](../products/120-servicenow.md#p03) — 把IT工单的申请、审批、任务和知识模型复用于人事和各部门，但隔离敏感资料与职责。
- [Now Assist与AI代理](../products/120-servicenow.md#p04) — 先用生成式AI总结、检索和建议，再允许在工作流权限内执行任务；依靠现有流程和配置数据，而不是只提供聊天。

### SMART 产品选择与验收

- **Specific（具体）：** 为什么一个IT工单工具能成为全公司的流程枢纽？
- **Measurable（可衡量）：** 8周比较首次响应、一次解决率、平均恢复、SLA和每单成本。
- **Achievable（可实现）：** 先验证最小可交付产品／工程，核对资金、技能、供货及安全条件。
- **Relevant（相关）：** BMC Helix、Atlassian Jira Service Management、Freshservice、自建工单；大型企业看治理与复杂流程。
- **Time-bound（时限）：** 按产品场景设一段完整试验或运营周期；设退出条件。
- 这是读者复盘的验收方案，并非历史企业内部KPI。[史料](https://www.servicenow.com/company/leadership/frederic-luddy.html)。

## 企业文化、商业地位与员工发展

强调客户成果、团队成长，销售、产品工程和客户交付共同服务流程落地。 上线、故障响应、合规测试和销售配额增加压力；没有跨团队工时代表值。

[文化、福利、晋升及风险专题](../culture/120-servicenow.md) · [中美／历史薪酬专题](../compensation/120-servicenow.md)。

## 影像与资料

**影像或档案：** [ServiceNow办公园区实拍](https://commons.wikimedia.org/wiki/File:ServiceNowGlobalHQ.jpg)。该资料为原始／馆藏图片档案，不冒充视频。

### 参考资料

- [公司／历史档案](https://www.servicenow.com/company/leadership/frederic-luddy.html)
- [最近核对节点](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
- [Levels.fyi职级年化薪酬快照](https://www.levels.fyi/companies/servicenow/salaries/software-engineer/locations/united-states)
- [ServiceNow Proxy](https://www.sec.gov/Archives/edgar/data/1373715/000137371526000039/now2026proxycourtesycopy.pdf#page=48)
- [ServiceNow职业官网](https://careers.servicenow.com/)
- [ITSM工单服务管理证据](https://www.servicenow.com/standard/resource-center/solution-brief/sb-itsm.html)
- [ITOM与CMDB证据](https://www.servicenow.com/products/it-operations-management.html)
- [HR Service Delivery与ESM证据](https://www.servicenow.com/products/enterprise-service-management.html)
- [Now Assist与AI代理证据](https://www.servicenow.com/docs/r/it-operations-management/now-assist-for-it-operations-management.html)
