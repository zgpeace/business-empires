# Stripe｜为什么几行代码就能打开全球收款？

[目录](../README.md) · [历史地图](../history/README.md) · [拳头产品与竞争对手](#拳头产品与竞争对手) · [先读图](#图解开场) · [公司档案](#公司档案) · [重量级产品成长史](#重量级产品成长史) · [逐项产品故事](../products/131-stripe.md) · [文化与员工发展](#企业文化商业地位与员工发展) · [护城河](../frameworks/03-moat.md) · [第二增长曲线](../frameworks/02-second-curve.md)

## 图解开场

![一次刷卡的全球支付产业链](../visuals/payments-value-chain.svg)

![为什么几行代码就能打开全球收款？](../visuals/131-stripe.svg)

- **读图重点：** 把收款的复杂性封装成API，再把风险、账单、平台分账和线下终端变成可组合能力。
- **带着问题读故事：** 为什么几行代码就能打开全球收款？

*原创商业机制示意；不是定量因果。[历史资料](https://stripe.com/sessions/2024/opening-keynote) · [放大图](../visuals/131-stripe.svg)。*

## 案例正文

### 从开发者的痛点开始

线上商户面对银行接入、交易安全和繁琐接口，创业团队选择把复杂流程封装成稳定API。

### 支付只是起点

平台需要分账，订阅需要续费，线下需要终端；同一基础设施逐步扩大可服务的交易。

### 规模与风险共同成长

支付额不是营业收入，支付失败、欺诈、地域合规和收购商户的成本决定可持续性。

## 拳头产品与竞争对手

这些不是同一年度的产品清单。先明确需求，顺着每条选择与产品成长史，看实际证据能不能支撑当时的判断。

| 产品或业务 | 同时期或该市场对手／替代方案与验证 | 关键数据或限制 |
| --- | --- | --- |
| [Payments API与Checkout](../products/131-stripe.md#p01) | Adyen、PayPal Braintree、Checkout.com；按地区和支付方式比较。 | 2025全平台支付量1.9万亿美元，非API营收。 |
| [Stripe Connect](../products/131-stripe.md#p02) | Adyen for Platforms、PayPal Commerce Platform、Mangopay。 | 未独立披露Connect收入；平台总支付量不是Connect专属。 |
| [Radar风险识别](../products/131-stripe.md#p03) | Adyen Protect、Forter、Riskified、Sift。 | 未披露独立收入；不能把集团规模视为拦截金额。 |
| [Billing订阅计费](../products/131-stripe.md#p04) | Chargebee、Zuora、Recurly、Paddle。 | 2025年度更新介绍收入产品套件，未单拆Billing收入。 |
| [Terminal线下终端](../products/131-stripe.md#p05) | Adyen POS、Square、Clover；本地支付方式和读卡器认证。 | 未单拆终端营收；硬件售出和支付处理金额不同。 |

![Stripe历史路线](../atlas/131-stripe.svg)

[放大路线图](../atlas/131-stripe.svg) · 对照阅读 · [工业革命后企业帝国历史地图](../history/README.md)

![工业革命以来的产业接力](../images/industrial-timeline.svg)

这张原创历史图把不同产业放在一条接力线上，并不表示单向必然因果。可沿上游动力、运输、材料和信息基础设施继续读其他企业。

## 公司档案

<img src="https://upload.wikimedia.org/wikipedia/commons/b/ba/Stripe_Logo%2C_revised_2016.svg" alt="Stripe：历史或较后时期的品牌标志，非必然创立时版本" width="120">

**起点：** 2010 年；美国。案例围绕 支付基础设施 展开，年份指历史案例起点，而非所有现有法律实体的注册时间。

**标志来源：** [历史或较后时期的品牌标志，非必然创立时版本](https://commons.wikimedia.org/wiki/File:Stripe_Logo%2C_revised_2016.svg)。

<img src="https://upload.wikimedia.org/wikipedia/commons/7/7e/Stripe_Headquarters.jpg" alt="Stripe办公楼" width="480">

**图片来源：** [Stripe办公楼](https://commons.wikimedia.org/wiki/File:Stripe_Headquarters.jpg)（Wikimedia Commons 原始文件页含作者与许可，远程引用不复制原文件；展示版本不一定为首发）。

### 主要产品与服务

- [Payments API与Checkout](../products/131-stripe.md#p01) — 将支付请求抽象为API和托管页面，用测试环境和文档缩短接入时间。
- [Stripe Connect](../products/131-stripe.md#p02) — 将平台账户、付款和合规流程编排为组件，支持平台业务而非只收自己的款。
- [Radar风险识别](../products/131-stripe.md#p03) — 利用平台级交易信号和机器学习做风险评分，并允许规则与人工复核。
- [Billing订阅计费](../products/131-stripe.md#p04) — 把复杂订阅账单抽象为计费规则，减少重复开发。
- [Terminal线下终端](../products/131-stripe.md#p05) — 将读卡设备与开发者熟悉的支付API连接。

### 关键时间点

- 2010 创立：开发者优先
- 2011 上线支付：统一API
- 2012 Connect：平台分账
- 2016 Radar：风控
- 2018 Billing和Terminal：订阅与线下
- 2025 支付额1.9万亿美元：规模

**最新核对节点：** 2025年处理支付额1.9万亿美元，同比增长34%；2026年员工等股东的股票收购计划估值1590亿美元，不是营收。。[资料](https://stripe.com/annual-updates/2025)。

### 商业亮点

把收款的复杂性封装成API，再把风险、账单、平台分账和线下终端变成可组合能力。

## 重量级产品成长史

**资料核对：2026-12-31。** 本章独立拆解 5 项重量级产品与业务制度。[完整逐产品故事](../products/131-stripe.md)。历史主体已退出或拆分时，仅叙述可核对的历史终点，并标记后续继承者；不能把现在继承公司的规模当原公司的规模。

- [Payments API与Checkout](../products/131-stripe.md#p01) — 将支付请求抽象为API和托管页面，用测试环境和文档缩短接入时间。
- [Stripe Connect](../products/131-stripe.md#p02) — 将平台账户、付款和合规流程编排为组件，支持平台业务而非只收自己的款。
- [Radar风险识别](../products/131-stripe.md#p03) — 利用平台级交易信号和机器学习做风险评分，并允许规则与人工复核。
- [Billing订阅计费](../products/131-stripe.md#p04) — 把复杂订阅账单抽象为计费规则，减少重复开发。
- [Terminal线下终端](../products/131-stripe.md#p05) — 将读卡设备与开发者熟悉的支付API连接。

### SMART 产品选择与验收

- **Specific（具体）：** 为什么几行代码就能打开全球收款？
- **Measurable（可衡量）：** 四周用1000笔沙盒订单测接入时间、成功率、异常恢复和成本。
- **Achievable（可实现）：** 先验证最小可交付产品／工程，核对资金、技能、供货及安全条件。
- **Relevant（相关）：** Adyen、PayPal Braintree、Checkout.com；按地区和支付方式比较。
- **Time-bound（时限）：** 按产品场景设一段完整试验或运营周期；设退出条件。
- 这是读者复盘的验收方案，并非历史企业内部KPI。[史料](https://stripe.com/sessions/2024/opening-keynote)。

## 企业文化、商业地位与员工发展

强调用户、速度和专业工艺；鼓励直接解决客户问题。 支付可靠性、风控和节日交易高峰可能产生值班；无统一工时。

[文化、福利、晋升及风险专题](../culture/131-stripe.md) · [中美／历史薪酬专题](../compensation/131-stripe.md)。

## 影像与资料

**影像或档案：** [Stripe办公楼](https://commons.wikimedia.org/wiki/File:Stripe_Headquarters.jpg)。该资料为原始／馆藏图片档案，不冒充视频。

### 参考资料

- [公司／历史档案](https://stripe.com/sessions/2024/opening-keynote)
- [最近核对节点](https://stripe.com/annual-updates/2025)
- [Levels.fyi职级年化薪酬快照](https://www.levels.fyi/companies/stripe/salaries/software-engineer/locations/united-states)
- [Stripe工作文化](https://stripe.com/careers/compatibility)
- [Stripe员工等股东的收购股权安排](https://stripe.com/newsroom/news/stripe-2025-update)
- [Payments API与Checkout证据](https://stripe.com/annual-updates/2025)
- [Stripe Connect证据](https://stripe.com/connect)
- [Radar风险识别证据](https://stripe.com/radar)
- [Billing订阅计费证据](https://stripe.com/billing)
- [Terminal线下终端证据](https://stripe.com/newsroom/news/stripe-launches-terminal)
