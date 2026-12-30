# 第二增长曲线｜怎样把旧能力变成新业务，而不是盲目多元化？

[返回模型目录](README.md) · [亚马逊AWS](../products/01-amazon.md#p05) · [Netflix](../cases/18-netflix.md) · [GoPro](../cases/49-gopro.md)

**读图重点：** 新业务通常诞生于旧业务之后，但真正关键的是旧能力能不能被新客户购买，以及新增能力能否以独立账本验证。

## 1. 故事：网上卖书的企业，怎么开始卖硬盘空间？

2006年3月，S3上线。原先应用开发者得提前处理存储设备、容量和故障；S3把部分存储基础设施封装为网络服务。AWS首发公告明确：同一分布式系统既要服务Amazon内部应用，也要允许外部开发者使用。最初按月每GB存储0.15美元、每GB传输0.20美元；这是2006历史标价，并非当前报价。[AWS S3上线公告](https://press.aboutamazon.com/2006/3/amazon-web-services-launches)。

新产品并非简单照搬零售：计费、接口、容量规划、安全隔离、运维承诺、技术支持与地域合规需要新的投入。随着EC2、RDS、Lambda等模块逐步形成，越来越复杂的外部工作负载能在其平台上运行。

![能力迁移与新增能力的双轨路线](figures/curve-transfer.svg)

## 2. 有独立客户之后：用真实分部收入核验

![AWS季度净销售与分部经营利润](figures/curve-aws.svg)

| AWS | 2025 Q3 | 2026 Q3 |
| --- | ---: | ---: |
| 分部净销售（十亿美元） | 33.006 | 45.984 |
| 分部经营利润（十亿美元） | 11.434 | 17.773 |
| 同期收入增幅 | — | 39.3% |

报告期截至9月30日的三个月；不是S3独立收入、不是年化收入、也不是净利润。[Amazon 2026 Q3分部披露（SEC）](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/R24.htm)。更多演进见[四云竞争对照](../comparisons/01-cloud.md)。

微软另一条路把既有企业IT与开发者关系延伸到云和订阅。FY2025业绩电话会称Azure全年收入超过750亿美元，增长34%；此处是特定财年公开口径，后来收入分类变更不能无条件与其拼接。[Microsoft FY2025 Q4业绩电话会](https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q4)；[微软故事](../cases/10-microsoft.md)。

## 3. 同样是相关领域，不同结果

2007年Netflix给已有用户逐步开放即时观看；最初DVD目录超过7万部、即时观看约1000部，并用了约六个月逐次开放。观众需求仍是看影视，片库授权和网络传输却需新建。[Netflix即时观看公告](https://about.netflix.com/en/news/netflix-offers-subscribers-the-option-of-instantly-watching-movies-on-their)。

GoPro从随身拍摄进入无人机，用户需求看似相邻，但安全飞控、可靠性、监管和成本结构并不简单复用。2016召回约2500架、2018公告退出；不能仅凭两项事件推断召回是唯一退出原因。[GoPro Karma召回公告](https://investor.gopro.com/press-releases/press-release-details/2016/GoPro-Announces-Karma-Recall-and-Refund-Program/default.aspx)、[GoPro退出无人机市场（SEC公告附件）](https://www.sec.gov/Archives/edgar/data/1500435/000150043518000002/pressreleasejanuary2018.htm)。

![相邻市场判断：复用能力与新增风险](figures/curve-adjacency.svg)

第二曲线并不意味着必须让原业务衰退。原产品可继续提供资源，新业务也可能反过来增加旧业务负担；只有新客户真实付费、可交付、具备成本边界，才能逐步加码。

## 4. SMART 实践：12周验证第二曲线（教学门槛）

| 时间 | 交付件与指标 | 停止/继续标准 |
| --- | --- | --- |
| 第1—2周 | 访谈20个目标客户，明确替代方案及付费场景；列出可复用资产与缺口 | 能力复用必须能写入具体功能或成本，不只写“协同” |
| 第3—6周 | 交付最小可用版本；5个客户试点，记录故障、支持工时、成本 | 不越安全和合规边界，旧业务服务不得明显下降 |
| 第7—10周 | 验证至少3个独立付费客户（示例），计算独立订单贡献 | 免费兴趣不等于付费；价格低于可变成本需有期限 |
| 第11—12周 | 比较实际需求、复用比例、新建投入和旧业务影响 | 未通过则缩小、重试或停止，新预算须重新批准 |

若行业为大型基建，试验周期和客户门槛可调整，但证据、预算、截止时间不能缺失。

[模型一：商业飞轮](01-flywheel.md) · [模型五：资本配置](05-capital.md) · [模型六：衰败与恢复](06-decline.md)
