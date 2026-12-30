# 六大模型的证据与口径

[模型目录](README.md) · [数据 CSV](data.csv)

资料核对截至 2026-12-30。这里收录本阶段整理使用的58条公开观测（既有历史数据复用，也有新增核查），不计示例数字；不是全部55家财务档案的新一轮更新。日期是公告/报告日期或动态文档核对日期，精确日期不明确时保留年月或年。图中推导与假设例子均在正文注明。

| ID | 公布/核对日期 | 来源 |
| --- | --- | --- |
| amz-letter | 2019-04-11 | [Amazon 2018年度股东信](https://www.aboutamazon.com/news/company-news/2018-letter-to-shareholders) |
| aws-launch | 2006-03-14 | [AWS S3上线公告](https://press.aboutamazon.com/2006/3/amazon-web-services-launches) |
| aws-q3 | 2026-10-29 | [Amazon 2026 Q3分部披露（SEC）](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/R24.htm) |
| netflix-launch | 2007-01-16 | [Netflix即时观看公告](https://about.netflix.com/en/news/netflix-offers-subscribers-the-option-of-instantly-watching-movies-on-their) |
| apple-store | 2008-07-14 | [Apple App Store首周末公告](https://www.apple.com/newsroom/2008/07/14iPhone-App-Store-Downloads-Top-10-Million-in-First-Weekend/) |
| cuda | 2026-12-30 | [CUDA开发指南（动态页核对日期）](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html) |
| costco | 2026-09-24 | [Costco FY2026业绩](https://investor.costco.com/news/news-details/2026/Costco-Wholesale-Corporation-Reports-Fourth-Quarter-and-Fiscal-Year-2026-Operating-Results/) |
| starbucks | 2026-12-30 | [星巴克Bean Stock历史档案（核对日期）](https://about.starbucks.com/history/from-employees-to-partners/) |
| scap | 2026-12-11 | [星巴克美国教育项目资格](https://about.starbucks.com/press/2026/do-partners-have-to-work-full-time-to-qualify-for-the-starbucks-college-achievement-plan/) |
| walmart25 | 2025 | [沃尔玛FY2025 ESG报告](https://corporate.walmart.com/content/dam/corporate/documents/esgreport/2025/FY2025-Walmart-ESG-Report.pdf#page=15) |
| walmart26 | 2026-07 | [沃尔玛FY2026 ESG报告（报告镜像）](https://cdn.financialreports.eu/financialreports/media/filings/29743/2026/RNS/29743_rns_2026-07-25_d57ef396-e596-48ac-8ec0-011d81209214.pdf#page=20) |
| berk24 | 2025 | [伯克希尔2024年报](https://www.berkshirehathaway.com/2024ar/2024ar.pdf#page=77) |
| berk25 | 2026 | [伯克希尔2025年10-K](https://mail.berkshirehathaway.com/2025ar/202510-k.pdf#page=58) |
| berk26 | 2026-11 | [伯克希尔2026 Q3 10-Q](https://berkshirehathaway.com/qtrly/3rdqtr26.pdf#page=50) |
| gopro-recall | 2016-11-08 | [GoPro Karma召回公告](https://investor.gopro.com/press-releases/press-release-details/2016/GoPro-Announces-Karma-Recall-and-Refund-Program/default.aspx) |
| gopro-exit | 2018-01 | [GoPro退出无人机市场（SEC公告附件）](https://www.sec.gov/Archives/edgar/data/1500435/000150043518000002/pressreleasejanuary2018.htm) |
| gopro-2019 | 2020 | [GoPro 2019年10-K](https://www.sec.gov/Archives/edgar/data/1500435/000150043520000013/gpro2019-12x3110xk.htm) |
| lego05 | 2006 | [LEGO 2005年报（采用同表的重述历史）](https://www.lego.com/cdn/cs/aboutus/assets/blt6eacf5a8b7af1359/Annual_Report_2005_ENG.pdf#page=3) |
| lego26 | 2026-08-25 | [LEGO 2026上半年业绩](https://www.lego.com/en-us/aboutus/news/2026/august/strong-demand-and-brand-relevance-drive-lego-group-revenue-up-21-operating-profit-up-22-in-h1-2026) |
| ms25 | 2025-07-30 | [Microsoft FY2025 Q4业绩电话会](https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q4) |
| walmart26-entry | 2026-07-29 | [沃尔玛FY2026 ESG官方发布入口](https://corporate.walmart.com/news/2026/07/29/walmart-publishes-fy2026-esg-report) |

## 口径规则

- 市场占比是有明示分母的估计或企业自报，不等于营收份额。App Store下载次数不等于用户数。售价为历史公开标价。
- 财报单位保持原币种；期间、分部与集团各自标明。经营利润、经营现金流、资本开支及应付负债不同。不同财年/半年/九个月不直接同比。
- 雇主披露晋升均值不能外推每个雇员，岗位范围、样本及删失须检查。公司文化并不代表所有地区的员工体验。
- 第三方或镜像仅用于核对对应版本的公司报告，保留原始公开入口。未核实的细节不补造；乐高历史经营利润统一取2005年报内的历史重述栏。
- `data.csv` 中 topic、entity、period、metric、value、unit、basis、source_id、source_date、url 保留独立定义。重复于其他专题的事实可以复用于教学，不应作为全书独立新增数据累计。
