# 零售帝国：同一笔订单，为什么赚的是不同的钱？

[返回专题目录](README.md) · [Amazon](../cases/01-amazon.md) · [Walmart](../cases/32-walmart.md) · [Costco](../cases/33-costco.md) · [JD](../cases/06-jd.md) · [阿里巴巴](../cases/07-alibaba.md) · [拼多多](../cases/28-pdd.md)

**一句话读懂：** 有的企业赚进销差价，有的赚服务费，有的靠会员关系降低零售利润要求；收入大不必然表示订单多、利润高或用户体验好。

## 故事开场：六家公司都卖纸巾，谁承担库存和配送？

假设一位顾客花 100 元买一箱纸巾。你做自营商时，先买入商品再卖给客户；你做平台时，由商家持有货并成交，平台可能只确认佣金、广告和其他服务收入；你做会员仓储店时，会员费还能提供另一条收入线。购物看起来相似，背后的钱流、货流与责任却不同。

![自营与平台同一笔100元交易的教学例子](figures/retail-basket.svg)

假设自营采购 70 元、履约和支付 15 元，留下 15 元贡献；平台取得 12 元服务费，直接成本 4 元，留下 8 元贡献，剩余成本由商家承担（尚未计算商家的商品、履约等账目）。两个贡献额均未扣除固定费用、税、退货或其他费用，不是公司财报，也不是完整损益表。

![六家零售公司的商业模式](figures/retail-models.svg)

## 为什么六条路都能长出重量级产品？

| 公司 | 早期难题与选择 | 扩大后的产品组合 | 主要优势 | 需要付出的代价 |
|---|---|---|---|---|
| Amazon | 线上选品与交付 | 自营、Marketplace、Prime、卖家服务、广告；AWS 属另一业务 | 复购、仓配、卖家及基础设施形成互补 | 重资产投入、品类竞争、卖家治理 |
| Walmart | 用门店和采购规模压低价格 | Supercenter、线上下单、门店取货、Marketplace、广告 | 实体网络贴近居民，可跨渠道履约 | 门店固定成本、数字化及配送投资 |
| Costco | 让顾客为持续的低价与品质付会费 | 会员仓储、Kirkland、自有品牌与低 SKU | 批量采购、会员续费及高频购物 | 商品毛利空间窄、仓储布局与会员体验 |
| JD | 解决线上购物正品与到货的不确定 | 自营商品、京东物流、开放平台与服务 | 对货和履约链的控制更强 | 库存、固定资产、配送成本 |
| 阿里巴巴 | 让商家在网上找到顾客 | 淘宝、天猫、1688、商家营销及交易服务 | 商家网络、交易工具和用户流量 | 竞争补贴、平台规则与商家关系 |
| PDD | 借助社交传播和价格吸引需求 | 拼多多、营销服务、交易服务、Temu | 供需匹配与交易规模 | 质量治理、商家利润、跨境履约及政策不确定性 |

这些是主要机制而非完整业务清单。依次看独立故事：[Prime 和 Marketplace](../products/01-amazon.md)、[Supercenter](../products/32-walmart.md)、[会员费与 Kirkland](../products/33-costco.md)、[京东物流](../products/06-jd.md)、[淘宝与天猫](../products/07-alibaba.md)、[拼团和 Temu](../products/28-pdd.md)。

## 读真实的收入结构，而不是给六家公司排营收名次

![三家公司在各自财报中的收入构成](figures/retail-mix.svg)

- **京东** 2026 Q3 净收入 3095.93 亿元人民币，其中商品 2331.75 亿元（75.3%）、服务 764.18 亿元（24.7%）：看的是确认收入，不是订单金额。[京东 Q3 财报](https://ir.jd.com/news-releases/news-release-details/jdcom-announces-third-quarter-2026-results)。
- **PDD Holdings** 同期收入 1083.41 亿元人民币，其中在线营销及其他 598.19 亿元（55.2%）、交易服务 485.22 亿元（44.8%）。集团含国际业务，不能当作中国拼多多 GMV 或直接推算抽成率。[PDD Q3 财报](https://investor.pddholdings.com/news-releases/news-release-details/pdd-holdings-announces-third-quarter-2026-unaudited-financial)。
- **Amazon** 同期集团收入分项（十亿美元）：在线商店 68.470、实体商店 5.710、第三方卖家服务 46.492、广告 19.637、订阅 14.006、AWS 45.984、其他 1.645，共 201.944。图将线上/实体商店合并，AWS 独列，避免把云收入误认为零售。[Amazon Q3 财报](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx)。
- **Walmart** FY27 Q3 全球电商销售同比 +17%，美国 Marketplace 及履约服务净销售同比 +49%。并非同一指标，也不是利润增长率。[Walmart 三季度公告](https://corporate.walmart.com/news/2026/11/walmart-releases-q3-fy27-earnings)。
- **阿里巴巴** 截至 2026 年 9 月季度，电商集团收入同比 +2%，88VIP 会员约 6600 万，采用新分部披露口径；并非单一 APP 的完整收入。[阿里巴巴季度公告](https://home.alibabagroup.com/en-US/document-2060213191907999744)。

## Costco：会费就是所有利润吗？

![Costco FY2026 财务桥](figures/retail-costco.svg)

截至 2026-08-30 的 52 周，Costco 净销售 2972.47 亿美元、会费 59.07 亿美元，总收入 3031.54 亿美元；商品成本 2642.79 亿美元、销售及管理费用 271.90 亿美元，经营利润 116.85 亿美元。会员费约占总收入 1.95%，并不是经营利润。用会费直接替换利润会漏掉商品毛利和各类费用。[Costco FY2026 年度业绩](https://investor.costco.com/news/news-details/2026/Costco-Wholesale-Corporation-Reports-Fourth-Quarter-and-Fiscal-Year-2026-Operating-Results/)。

## SMART：用 28 天决定下一条零售增长路线（教学方案）

1. 第 1 周锁定目标：同一商品组、同一客户群、交付范围，明确是提高复购还是改善订单贡献。
2. 第 2 周小规模对照：测到货承诺达成率、退款率、订单贡献及库存周转，而不仅是券后成交量。
3. 第 3 周回看成本：把营销、缺货、退货、商品损耗、履约及资金占用录入同一账本，平台与商家分账。
4. 第 4 周扩张决策：质量、合规和贡献门槛都达标才放量；没有足够数据则延长试验而不将补贴销量包装为成功。

**带走的启示：** 先辨认谁拥有商品、谁负责履约、谁支付服务费，再谈规模、壁垒和利润。

[对比数据及来源](data.csv) · [成功与失败的共同规律](05-success-failure.md)
