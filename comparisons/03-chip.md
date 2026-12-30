# 芯片帝国：买算力，还是买一种开发方式？

[返回专题目录](README.md) · [NVIDIA](../cases/51-nvidia.md) · [AMD](../cases/55-amd.md) · [Intel](../cases/08-intel.md)

**一句话读懂：** 芯片竞争不仅是每秒多少次运算，而是硬件、内存、网络、软件和开发者共同决定的有效算力成本。

## 故事开场：同样一个 AI 项目，为什么采购会变得这么复杂？

假设你负责一家银行的 AI 平台（虚构场景）。旧系统仍依靠 CPU 处理交易记录，新团队希望训练模型、部署推理服务。采购认为显卡越便宜越好，工程师却担心代码迁移、算子不兼容、设备闲置；安全团队担心模型答案和数据权限。三方都没有错，却各自在优化不同的东西。

![CPU、GPU和专用芯片的分工](figures/chip-stack.svg)

CPU 擅长通用控制、串行逻辑和大量已有程序；GPU 适合能高度并行化的训练与推理；ASIC 针对某类工作负载优化，常以牺牲部分通用性换取效率。它们不是简单的三代替换关系：一套 AI 集群常同时需要主机 CPU、加速器、互连和软件。

## 三家公司如何一步步建立不同的壁垒

| 公司 | 早期选择 | 重量级产品的扩展路径 | 为什么客户买单 | 必须面对的反面 |
|---|---|---|---|---|
| NVIDIA | 先用 GPU 服务图形市场，再让 GPU 可编程 | GeForce → CUDA → 数据中心 GPU → DGX/网络与整套 AI 系统 | CUDA 库、工具、人才和系统集成让模型更容易上线 | 高成本、供给约束、迁移依赖；云厂商自研芯片 |
| AMD | x86 CPU 与 GPU 双线布局 | EPYC → Instinct → ROCm → Helios 机架系统路线 | 买到 CPU、GPU 的组合；开放软件生态带来第二来源选择 | 软件成熟度、适配投入、规模与交付需实测 |
| Intel | 以通用 CPU 和制造能力满足 PC、服务器 | x86 → Xeon → 数据中心平台；Foundry 作为不同经营路径 | 企业已有 x86 软件、运维经验与兼容性 | 加速器竞争、工艺投资与代工经营挑战 |

这里的箭头表示业务演进的分析顺序，不是每项产品依赖前项才能工作。深入读：[CUDA 与 GPU](../products/51-nvidia.md)、[EPYC、Instinct、ROCm](../products/55-amd.md)、[Xeon 与制造路线](../products/08-intel.md)。

**最近进展：** NVIDIA 2026 年 11 月 17 日季度公告继续说明 Blackwell 与 Rubin 路线的交付进展；AMD 11 月 3 日财报更新 Instinct、EPYC 与 Helios/MI450 方向；Intel 三季度公告分别讨论数据中心等产品业务与 Foundry。路线图、预期出货和实际量产收入不等价，采购应单独确认交付状态。资料：[NVIDIA FY2027 Q3](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027/)、[AMD 2026 Q3](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results)、[Intel 2026 Q3](https://www.intc.com/news-events/press-releases/detail/1786/intel-reports-third-quarter-2026-financial-results)。

## 真实数据：哪一段业务正在增长？

![三家数据中心相关业务季度收入](figures/chip-revenue.svg)

| 公司 | 财报期间 | 数据中心相关业务收入（十亿美元） | 同比 | 口径 |
|---|---|---:|---:|---|
| NVIDIA | FY27 Q3，截至 2026-10-25 | 107.6 | +110% | Data Center |
| AMD | Q3，截至 2026-09-26 | 8.5 | +97% | Data Center，含 CPU 与 GPU |
| Intel | 2026 Q3 | 7.3 | +78% | Data Center and AI，含分部间交易口径 |

**不能这样读图：** 三根柱子不等于 GPU 市场份额；产品范围、期间、会计与内部交易处理不同。也不能用收入替代芯片性能、可用率或利润。来源：上列财报与 [AMD 10-Q](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000191/amd-20260926.htm)。

## 竞争的关键：便宜的芯片未必是便宜的算力

![不同有效吞吐产生不同每任务成本的示例](figures/chip-tco.svg)

假设同一模型、质量与延迟门槛不变，A 系统每小时 6 美元完成 60 个通过验收任务，B 每小时 4 美元完成 25 个，A 的每个有效任务成本 0.10 美元，B 为 0.16 美元。这里不是任何厂商报价、实际性能或跑分。部署还应计入主机、网络、存储、电力、闲置、重试、迁移及人员费用。

实际比较可借鉴 [MLPerf Inference v6.1](https://mlcommons.org/2026/09/chairs-mlperf-inference-v6-1/)：2026 年 9 月公开结果涉及 30 家提交机构、120 套系统；相同模型、质量标准、场景（Server/Interactive/Offline 等）、精度和系统配置才有比较意义。它不是业务 TCO，也不能把自由优化的结果直接与固定规则结果排名。Google TPU、AWS Trainium/Inferentia 是另一条专用加速路线，在支持的软件与工作负载成立时才是替代方案。

## SMART：四周做一个可验收的采购测试（建议值）

| 时间 | 要解决的具体问题 | 可测量交付件及停止条件 |
|---|---|---|
| 第 1 周 | 锁定业务需求 | 固定 100 个代表性输入、模型版本、输出验收规则和峰值负载 |
| 第 2 周 | 用相同条件上机 | 每方案运行 3 轮，记录 P95 延迟、有效吞吐、失败率、功耗与账单 |
| 第 3 周 | 验证长期费用及退出 | 将迁移/值班/重试列入 12 个月 TCO；估计改回另一方案的工时 |
| 第 4 周 | 以真实交付作决策 | 通过质量和安全硬门槛后，比较每验收任务总成本；超预算或不合规暂停 |

**复盘：** NVIDIA 的优势不只是造芯片，而是缩短客户从代码到可用系统的距离；AMD 与 Intel 则提醒我们，已有软件、CPU 资产与第二供应商同样是选择的一部分。这是经营逻辑分析，不是投资建议或性能排名。

[对比数据及来源](data.csv) · [云计算的竞争](01-cloud.md) · [AI 模型竞争](02-ai.md)
