# 两张系统机制图：一项技术如何真正落地？

[返回历史旅程](journey.md) · [互动瓶颈实验](https://zgpeace.github.io/business-empires/#journey)

## 生命科学：既能读也要能验证

![一种创新药如何真正到达患者（新版场景图解）](../visuals-v38/medicine-chain.jpg)

[原始详图](journey-life-gates.svg) · [播放动图 GIF](../visuals-v38/medicine-chain.gif)

测序读取信息，药物干预疾病机制，疫苗训练免疫系统，编辑改变特定遗传信息。不是从青霉素自然地“演变”成疫苗，再变成基因编辑的单线进化。基础研究和工程是一条线，临床证据及可及性是另一条线。[NHGRI人类基因组计划](https://www.genome.gov/human-genome-project) · [FDA胰岛素历史展览](https://www.fda.gov/about-fda/fda-history-exhibits/100-years-insulin) · [FDA首个获批基因编辑疗法历史公告](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease)。

## 从晶体管到生成式AI：三层接力

![一条AI回答背后的产业接力（新版场景图解）](../visuals-v38/ai-chain.jpg)

[原始详图](journey-ai-gates.svg) · [播放动图 GIF](../visuals-v38/ai-chain.gif)

晶体管是电子元件；集成电路把元件组合成芯片；光刻等工艺用于制造；CPU/GPU等器件执行计算；网络把用户请求送到数据中心；模型推理生成输出；验收才决定答案可用性。三层不是合同关系，也不是所有应用只能使用一种芯片。[电脑历史博物馆晶体管](https://www.computerhistory.org/siliconengine/invention-of-the-point-contact-transistor/) · [CUDA编程指南](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html) · [OpenAI 2022研究预览](https://openai.com/index/chatgpt/)。

## 当一个环节提高50%，全系统也提高50%吗？

在假想稳态串行流水线中，忽略库存、并行和损耗，每个环节用完全同一口径的每单位时间合格件数度量。**总产量 = 最小环节产能**。提高所有其他环节，最窄处仍可能限制系统。教学假设仅用于算术，不是实际公司经营、设备、疗法或工业数值。

### 一颗芯片：制造系统的瓶颈

假设串行且每环节产出使用相同批次口径。数字仅是教学示例，不表示真实厂商设备产能。

| 环节 | 假设产能（合格批次/天） | 对照企业能力 |
| --- | --- | --- |
| 图案设计验证 | 60 | [Arm](journey-cards.md#journey-102-arm) |
| 光刻工艺 | 35 | [阿斯麦 ASML](journey-cards.md#journey-92-asml) |
| 后续制造和测试 | 50 | [台积电 TSMC](journey-cards.md#journey-93-tsmc) |
| 系统验收 | 45 | [英伟达 NVIDIA](journey-cards.md#journey-51-nvidia) |

问题：如果只能把一处产能提高50%（取整数向下），应升级哪里？会将系统产能提高到多少？

**参考答案：** 基线为 35 合格批次/天。升级最小环节后为 45 合格批次/天；非瓶颈升级可能不增加整体产出。现实系统受到缺陷、排队、维护或质量约束，绝不能省略验收以提高产量。

### 一项实验药：从候选到可交付

纯教学模拟，批次需通过规定质检；不得为了提高产量跳过验证或改变真实审批要求。

| 环节 | 假设产能（模拟合格批次/周） | 对照企业能力 |
| --- | --- | --- |
| 实验与样本验证 | 30 | [赛默飞 Thermo Fisher](journey-cards.md#journey-thermofisher) |
| 合格生产 | 20 | [辉瑞 Pfizer](journey-cards.md#journey-pfizer) |
| 质量抽检与放行 | 16 | [罗氏 Roche（含Genentech）](journey-cards.md#journey-roche) |
| 配送接收 | 24 | [开利 Carrier](journey-cards.md#journey-carrier) |

问题：如果只能把一处产能提高50%（取整数向下），应升级哪里？会将系统产能提高到多少？

**参考答案：** 基线为 16 模拟合格批次/周。升级最小环节后为 20 模拟合格批次/周；非瓶颈升级可能不增加整体产出。现实系统受到缺陷、排队、维护或质量约束，绝不能省略验收以提高产量。

### 一箱商品：全程物流

企业是功能类比，不表示共同参与此假设物流。串行简化模型忽略库存、批次损耗和车辆排程。

| 环节 | 假设产能（合格箱/小时） | 对照企业能力 |
| --- | --- | --- |
| 装箱 | 80 | [福特](journey-cards.md#journey-59-ford) |
| 冷藏与暂存 | 50 | [开利 Carrier](journey-cards.md#journey-carrier) |
| 运输 | 70 | [马士基](journey-cards.md#journey-84-maersk) |
| 到港与陆路交接 | 65 | [马士基](journey-cards.md#journey-84-maersk) |

问题：如果只能把一处产能提高50%（取整数向下），应升级哪里？会将系统产能提高到多少？

**参考答案：** 基线为 50 合格箱/小时。升级最小环节后为 65 合格箱/小时；非瓶颈升级可能不增加整体产出。现实系统受到缺陷、排队、维护或质量约束，绝不能省略验收以提高产量。

## 八条新增有证据的跨公司关系

公开公告和历史资料只证明其适用时间、产品和合作范围。它们不是所有关系的清单，也不是当前订单证明。之前的[20条关系台账](industry.md)继续保留。

| 两家公司 | 时间与关系 | 证据边界 | 出处 |
| --- | --- | --- | --- |
| [IBM](journey-cards.md#journey-66-ibm) ↔ [英特尔](journey-cards.md#journey-08-intel) | 1981 · 硬件历史 | IBM 5150用Intel 8088处理器；这是当年机型的历史配置，不代表IBM所有产品或现有合作。 | [原始出处](https://www.computerhistory.org/timeline/1981/) |
| [IBM](journey-cards.md#journey-66-ibm) ↔ [微软](journey-cards.md#journey-10-microsoft) | 1981 · 软件历史 | IBM PC使用微软MS-DOS，构成硬件平台与独立软件生态的历史实例。 | [原始出处](https://www.computerhistory.org/timeline/1981/) |
| [苹果](journey-cards.md#journey-03-apple) ↔ [Arm](journey-cards.md#journey-102-arm) | 1990 · 组织投资 | Arm公司由Acorn、Apple与VLSI Technology共同建立；不同伙伴提供资金、工具和团队。历史成立关系不等于当前股权比例。 | [原始出处](https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/a-brief-history-of-arm-part-1) |
| [苹果](journey-cards.md#journey-03-apple) ↔ [英特尔](journey-cards.md#journey-08-intel) | 2005 · 技术转换 | 苹果公告计划自2006年为Mac采用Intel处理器，配套开发者过渡工具。只说明当时计划，不能当作今天Mac芯片供应关系。 | [原始出处](https://www.apple.com/newsroom/2005/06/06Apple-to-Use-Intel-Microprocessors-Beginning-in-2006/) |
| [思科](journey-cards.md#journey-115-cisco) ↔ [谷歌](journey-cards.md#journey-02-google) | 2017 · 混合云 | 思科与Google Cloud公布混合云解决方案合作，连接本地环境和Google Cloud；只证实该日期公告范围。 | [原始出处](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2017/m10/cisco-and-google-partner-to-deliver-new-hybrid-cloud-solution-enabling-apps-to-span-on-premises-environments-and-google-cloud-platform.html) |
| [谷歌](journey-cards.md#journey-02-google) ↔ [英伟达 NVIDIA](journey-cards.md#journey-51-nvidia) | 2024 · AI算力 | 双方公布扩展合作，Google宣布采用Grace Blackwell及DGX Cloud等平台。公告计划不等于实际全部部署或独家。 | [原始出处](https://nvidianews.nvidia.com/news/google-cloud-ai-development) |
| [因美纳 Illumina](journey-cards.md#journey-illumina) ↔ [亚马逊／AWS](journey-cards.md#journey-01-amazon) | 合作产品页（2026查阅） · 基因数据云存储 | Illumina称AWS是其云基础设施合作伙伴，举例其Connected Analytics基于AWS。不能据此推定所有测序数据必须上云或由AWS解释。 | [原始出处](https://www.illumina.com/company/doing-business-with-illumina/partnerships/aws.html) |
| [赛默飞 Thermo Fisher](journey-cards.md#journey-thermofisher) ↔ [因美纳 Illumina](journey-cards.md#journey-illumina) | 2018 · 科研技术商业合作 | 双方公告商用协议让Illumina面向研究用户销售Ion AmpliSeq技术，用于其NGS平台；不证实临床用途或今天协议仍有效。 | [原始出处](https://www.illumina.com/company/news-center/press-releases/2018/2325616.html) |
