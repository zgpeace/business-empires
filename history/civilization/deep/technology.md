# 技术进化图：从机器、青霉素到基因编辑与AI

[返回新版50家首页](../../../README.md) · [专题地图](README.md)

**先理解：** 技术不按一根绳子演化。下面三条时间轴是互相支持的路线，年份代表验证、获批、上市或组织化的节点，不是公司创立年份，也不代表谁独自发现科学原理。

## 分支技术图谱：四条生命科学路线与四条数字路线

**读图方法：** 每一横排是一种解决问题的能力。不是一条技术消灭前一条技术，也不是图中公司独自完成发明。虚线是功能依赖；箭头相邻不代表直接合同。

![抗生素、疫苗、精准治疗、基因编辑（新版场景图解）](../visuals-v38/bio-evolution.jpg)

[原始详图](atlas-life.svg)

**为什么青霉素不能直接推出基因编辑？** 青霉素抑制细菌；疫苗训练人体免疫系统；测序读取遗传信息；靶向药阻断特定分子；基因编辑改变特定遗传序列。它们解决的是不同问题。癌症治疗也不是只有基因编辑：手术、放疗、化疗、靶向治疗、免疫治疗等方法各有适用条件。

| 路线 | 发现与产业化之间的难题 | 什么会限制最终效果 |
| --- | --- | --- |
| 抗生素 | 提高发酵产量、纯度及稳定性 | 耐药性、正确用药、医疗可及性 |
| 疫苗 | 把候选产品变为稳定制剂，并验证安全有效 | 接种覆盖、冷链、疫苗适用人群 |
| 测序 | 把数百万片段的数据准确拼接和解释 | 质量控制、临床解释及隐私 |
| 基因编辑 | 让修改发生在正确细胞并评估风险 | 适应证、长期随访、费用与可及性 |

![从晶体管到人工智能（新版场景图解）](../visuals-v38/digital-evolution.jpg)

[原始详图](atlas-digital.svg)

**为什么晶体管之后不是直接就有 AI？** 算法、数据、内存、并行计算、光通信和工程软件都不可缺。如果只提高计算速度却没有足够内存或网络，系统仍可能很慢。如果模型没有测试和人工验证，生成语言流畅也可能答错。

### 中学生小实验：找瓶颈

假想一张图片需要 8 MB，网络每秒只能传 2 MB，计算仅用 0.1 秒。在忽略其他开销时，最短总耗时约多少？**答案：** 8 ÷ 2 + 0.1 = 4.1 秒；此时改善网络，比把计算缩短一半更有效。现实还需考虑协议开销、排队、并行和压缩。

### 查证原始资料

- [史密森尼博物馆：1944 辉瑞工业发酵实物](https://www.americanhistory.si.edu/collections/object/nmah_1912347)
- [NHGRI：人类基因组计划（1990–2003）](https://www.genome.gov/human-genome-project)
- [FDA：2023年首个获批 CRISPR 编辑疗法](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-to-treat-patients-sickle-cell-disease)
- [CUDA 编程指南：2006 CUDA](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html)
- [AWS：早期 S3 与 EC2](https://aws.amazon.com/about-aws/our-origins/)
- [Transformer 原论文（2017）](https://arxiv.org/abs/1706.03762)
- [ASML：EUV 光刻技术发展](https://www.asml.com/en/en/products/euv-lithography-systems)
- [台积电：纯晶圆代工历史](https://www.tsmc.com/english/aboutTSMC)
- [Computer History Museum：半导体发展时间线](https://www.computerhistory.org/siliconengine/)

## 从青霉素到基因编辑

[新版场景图解](../visuals-v38/bio-evolution.jpg) · [原始详图](tech-bio.svg)

| 节点 | 能力变化 | 代表企业（阅读案例） |
| --- | --- | --- |
| 1923 治疗：工业胰岛素 | 礼来与科研团队合作，药品发现需经过纯化和量产。 | [礼来 Eli Lilly](../../../history/civilization/companies/lilly.md) |
| 1940年代 抗生素：青霉素规模化 | 辉瑞及其他组织把微量实验室发现变成大规模发酵产品；不是发明者。 | [辉瑞 Pfizer](../../../history/civilization/companies/pfizer.md) |
| 1957 医疗器械：电池起搏器 | 美敦力将电子工程与临床需求结合；与药物是并行路线。 | [美敦力 Medtronic](../../../history/civilization/companies/medtronic.md) |
| 1998–2001 靶向治疗：Herceptin、Gleevec | 罗氏/Genentech和诺华等针对特定肿瘤异常，临床获益以适应证为准。 | [罗氏 Roche（含Genentech）](../../../history/civilization/companies/roche.md)、[诺华 Novartis](../../../history/civilization/companies/novartis.md) |
| 2003–2007 读DNA：基因组计划、并行测序 | 公共科研计划提供参考基因组；因美纳发展读取工具，赛默飞等提供实验工具。 | [因美纳 Illumina](../../../history/civilization/companies/illumina.md)、[赛默飞 Thermo Fisher](../../../history/civilization/companies/thermofisher.md) |
| 2006–2014 预防与免疫治疗：HPV疫苗、PD-1 | 默沙东的两条路线分别面向预防和治疗，不能混作同一机制。 | [默沙东 Merck & Co.](../../../history/civilization/companies/merck.md) |
| 2017 改造细胞：CAR-T | 诺华Kymriah初始获批：将患者细胞加工成特定治疗产品。 | [诺华 Novartis](../../../history/civilization/companies/novartis.md) |
| 2020–2021 mRNA：短暂指令 | BioNTech、辉瑞合作疫苗；mRNA传递信息而非必然编辑DNA。 | [BioNTech](../../../history/civilization/companies/biontech.md)、[辉瑞 Pfizer](../../../history/civilization/companies/pfizer.md) |
| 2023 基因编辑：Casgevy | CRISPR Therapeutics和Vertex合作疗法获FDA批准，需医疗中心交付和长期安全监测。 | [CRISPR Therapeutics](../../../history/civilization/companies/crispr.md) |

## 从晶体管到AI

[新版场景图解](../visuals-v38/digital-evolution.jpg) · [原始详图](tech-digital.svg)

| 节点 | 能力变化 | 代表企业（阅读案例） |
| --- | --- | --- |
| 1947 电子开关 | 贝尔实验室团队验证晶体管：小型电子开关和放大能力。 | [贝尔电话体系／贝尔实验室](../../../cases/57-bell-system.md) |
| 1958–1959 集成电路与平面工艺 | 德州仪器基尔比与仙童不同研究路线推动电路集成和制造。 | [德州仪器 TI](../../../cases/95-texas-instruments.md)、[仙童半导体](../../../cases/96-fairchild.md) |
| 1964–1971 通用电脑与微处理器 | IBM兼容机家族，Intel微处理器，让程序和处理器更易复制。 | [IBM](../../../cases/66-ibm.md)、[英特尔](../../../cases/08-intel.md) |
| 1970–1980年代 光学与网络 | 休斯实验室1960激光、康宁1970光纤；思科与华为网络设备把信息送远。 | [休斯飞机／休斯研究实验室](../../../cases/195-hughes.md)、[康宁 Corning](../../../history/civilization/corning.md)、[思科](../../../cases/115-cisco.md)、[华为](../../../cases/113-huawei.md) |
| 1977–1990 大众电脑与低功耗设计 | 苹果整机、微软软件、Arm指令集许可，让更多人使用计算。 | [苹果](../../../cases/03-apple.md)、[微软](../../../cases/10-microsoft.md)、[Arm](../../../cases/102-arm.md) |
| 1984–2000年代 设备、制造和存储生态 | ASML光刻、TRUMPF激光、台积电代工、三星存储与显示共同支撑芯片产业。 | [阿斯麦 ASML](../../../cases/92-asml.md)、[通快 TRUMPF](../../../history/civilization/trumpf.md)、[台积电 TSMC](../../../cases/93-tsmc.md)、[三星电子](../../../cases/94-samsung.md) |
| 1998–2006 互联网、云与并行计算 | Google检索、腾讯通信、AWS租用算力；NVIDIA CUDA使GPU并行计算可编程。 | [谷歌](../../../cases/02-google.md)、[腾讯](../../../cases/05-tencent.md)、[亚马逊／AWS](../../../cases/01-amazon.md)、[英伟达 NVIDIA](../../../cases/51-nvidia.md) |
| 2017–2022 Transformer与对话AI | Google团队提出Transformer；OpenAI把生成模型产品化为ChatGPT。 | [谷歌](../../../cases/02-google.md)、[OpenAI](../../../cases/52-openai.md) |

## 从蒸汽到现代制造与能源

![工业化如何把能力变成日常服务（新版场景图解）](../visuals-v38/material-evolution.jpg)

[原始详图](tech-material.svg)

| 节点 | 能力变化 | 代表企业（阅读案例） |
| --- | --- | --- |
| 1771–1775 机器化：水轮与蒸汽 | 纺纱工厂与改良蒸汽机把机器和动力组织成生产系统。 | [阿克莱特纺纱工厂](../../../cases/80-arkwright.md)、[博尔顿与瓦特](../../../cases/60-boulton-watt.md) |
| 1837–1870 农业、化工和资源 | 钢犁、煤焦油化工、炼油分工帮助大规模供给材料和产品。 | [约翰迪尔](../../../cases/82-john-deere.md)、[巴斯夫](../../../cases/70-basf.md)、[标准石油](../../../cases/56-standard-oil.md) |
| 1847–1890年代 电气化与公共水务 | 电报、交流输配电、GE互补设备与供水公共设施。 | [西门子](../../../cases/62-siemens.md)、[西屋电气 / 西屋技术传承](../../../cases/69-westinghouse.md)、[通用电气 GE](../../../cases/58-general-electric.md)、[威立雅 Veolia](../../../history/civilization/companies/veolia.md) |
| 1901–1922 钢铁、流水线与温控 | 钢铁、福特装配线、开利空气调节与离心式制冷。 | [卡内基钢铁／美国钢铁](../../../cases/64-us-steel.md)、[福特](../../../cases/59-ford.md)、[开利 Carrier](../../../history/civilization/companies/carrier.md) |
| 20世纪中后期 跨洲流动 | 集装箱运输、喷气航空、跨行支付与银行金融。 | [马士基](../../../cases/84-maersk.md)、[波音](../../../cases/73-boeing.md)、[Visa](../../../cases/137-visa.md)、[摩根大通](../../../cases/78-jpmorgan.md) |
| 21世纪 低碳电力与可复用工程 | 太阳能、电池储能与火箭复用，仍需安全、成本和环境验证。 | [隆基绿能 LONGi](../../../history/civilization/companies/longi.md)、[宁德时代](../../../cases/126-catl.md)、[SpaceX](../../../cases/43-spacex.md) |

## 三个不能混淆的概念

- **测序与基因编辑**：读取一本书和修改书中特定位置不同；基因检测还包括样本、分析及临床解释，编辑还涉及安全与交付。
- **晶体管与芯片**：晶体管像开关；集成电路像一块布置了大量开关和连线的板；CPU/GPU是不同用途的处理器，AI是由软件、数据与算力共同形成的系统。
- **发明与产业化**：科学家发现原理，工程师证明能稳定生产，企业提供制造及渠道，社会通过法律、标准、公共科研等使技术可用。

## 小实验

如果把测序价格看成读取DNA文本的费用，为什么不能把价格直接当成疾病诊断费用？答：诊断还要取样、做质量控制、解释结果、由专业人员结合临床证据判断。

## 查证及真实历史照片

- [来源 1](https://www.acs.org/education/whatischemistry/landmarks/penicillin.html)
- [来源 2](https://www.lilly.com/about/history)
- [来源 3](https://www.genome.gov/about-genomics/educational-resources/fact-sheets/human-genome-project)
- [来源 4](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease)
- [来源 5](https://www.computerhistory.org/siliconengine/timeline/)
- [来源 6](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html)
- [来源 7](https://research.google/pubs/attention-is-all-you-need/)
- [来源 8](https://openai.com/index/chatgpt/)
- [来源 9](https://www.asml.com/en/products/euv-lithography-systems)
- [来源 10](https://www.who.int/news-room/spotlight/history-of-vaccination/history-of-polio-vaccination)

上列 WHO、Lilly、博物馆、ASML 等原页包含实物照片或历史档案。本站的时间轴为原创图解，未复制第三方照片。


## V3.2 进阶：从器件到可用系统的两张机制图

[继续阅读历史旅程进阶内容](journey-mechanisms.md) · [全部50张因果卡](journey-cards.md)。
