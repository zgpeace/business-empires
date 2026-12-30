# 数据来源与口径

[专题目录](README.md) · [观测数据 CSV](data.csv)

资料核对：2026-12-30。来源日期为公告日期、报告期末或动态网页核对日期；精确日期无法核实处保留年月。财报发布时间和报告期并不相同。各来源可直接打开核对。产品价格可能后续变化。

| 来源 ID | 日期 | 来源 |
| --- | --- | --- |
| synergy-q2 | 2026-07-30 | [原始资料](https://www.srgresearch.com/articles/q2-cloud-market-passes-143-billion-highest-growth-rate-in-eight-years) |
| synergy-q3 | 2026-10-29 | [原始资料](https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion) |
| amazon-q3 | 2026-10-29 | [原始资料](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx) |
| ms-q1 | 2026-10-28 | [原始资料](https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast) |
| google-q3 | 2026-10-28 | [原始资料](https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx) |
| alibaba-q3 | 2026-11-19 | [原始资料](https://home.alibabagroup.com/en-US/document-2060213191907999744) |
| alibaba-report | 2026-11-19 | [原始资料](https://data.alibabagroup.com/ecms-files/1567773279/72cd036e-23ef-47fe-a49a-12053cfb7ec1/September%20Quarter%202026%20Results.pdf) |
| openai-price | 2026-12-30 | [原始资料](https://developers.openai.com/api/docs/pricing?latest-pricing-expanded=true&site_locale=en) |
| openai-astra | 2026-12-30 | [原始资料](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |
| anthropic-price | 2026-12-21 | [原始资料](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6?x=1) |
| google-helium | 2026-12-19 | [原始资料](https://blog.google/intl/en-in/products/introducing-gemini-helium/) |
| openai-business | 2025-11-05 | [原始资料](https://openai.com/index/1-million-businesses-putting-ai-to-work/) |
| anthropic-h | 2026-05-28 | [原始资料](https://www.anthropic.com/news/series-h) |
| anthropic-g | 2026-02-12 | [原始资料](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) |
| nvidia-q3 | 2026-11-17 | [原始资料](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027/) |
| amd-q3 | 2026-11-03 | [原始资料](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results) |
| amd-10q | 2026-11-04 | [原始资料](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000191/amd-20260926.htm) |
| intel-q3 | 2026-10 | [原始资料](https://www.intc.com/news-events/press-releases/detail/1786/intel-reports-third-quarter-2026-financial-results) |
| mlperf | 2026-09 | [原始资料](https://mlcommons.org/2026/09/chairs-mlperf-inference-v6-1/) |
| jd-q3 | 2026-11-17 | [原始资料](https://ir.jd.com/news-releases/news-release-details/jdcom-announces-third-quarter-2026-results) |
| pdd-q3 | 2026-11-19 | [原始资料](https://investor.pddholdings.com/news-releases/news-release-details/pdd-holdings-announces-third-quarter-2026-unaudited-financial) |
| costco-fy26 | 2026-09-24 | [原始资料](https://investor.costco.com/news/news-details/2026/Costco-Wholesale-Corporation-Reports-Fourth-Quarter-and-Fiscal-Year-2026-Operating-Results/) |
| walmart-q3 | 2026-11-19 | [原始资料](https://corporate.walmart.com/news/2026/11/walmart-releases-q3-fy27-earnings) |
| netflix-2007 | 2007-01-16 | [原始资料](https://about.netflix.com/en/news/netflix-offers-subscribers-the-option-of-instantly-watching-movies-on-their) |
| gopro-recall | 2016-11-08 | [原始资料](https://investor.gopro.com/press-releases/press-release-details/2016/GoPro-Announces-Karma-Recall-and-Refund-Program/default.aspx) |
| gopro-exit | 2018-01 | [原始资料](https://www.sec.gov/Archives/edgar/data/1500435/000150043518000002/pressreleasejanuary2018.htm) |
| nintendo-ir | 2026-09-30 | [原始资料](https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html?RewriteStatus=3) |
| cloud-map | 2026-12-08 | [原始资料](https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison) |
| ali-products | 2026-12-30 | [原始资料](https://www.alibabacloud.com/en) |

## 使用约定

- `topic/entity/period/metric/value/unit`：数据主体、观察期、指标、数值和单位；`basis` 记录适用范围和限制，`source_id/source_date/url` 保留出处。
- 所有金额按原始披露币种与单位处理；阿里云公告的美元折算与人民币原值单列（如有），不自行混用汇率。
- 份额估计、公司财报、运行率、目录数量、销量及价格分别依照其定义。模型价格是公开标价、假设任务用量产生的费用不录入真实观测 CSV。
- 云业务与芯片业务的分部收入不具备严格同质口径。PDD 集团与 Amazon 集团包含不同业务，也不直接比较GMV。
- 图中的自营/平台订单、云账单、AI任务、芯片TCO、单位经济和现金流，均是明确标注的假设示例。
