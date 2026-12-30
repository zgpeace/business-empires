# AMD｜逐项产品故事

[全书目录](../README.md) · [产品总索引](README.md) · [产品图解阅读室](../product-visuals/README.md) · [公司案例与路线图](../cases/55-amd.md)

本页独立拆解 **8 项** 代表产品、业务、渠道或研究系统；不将收购标的、失败项目与自主研发混为一谈。资料核对截至 **2026-12-30**，各数据以实际可查年份为准。

**公司层面最近核实节点：** [2026 Q3 CPU 与 AI 加速器共同发展](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results)（2026-12-30 核对）。公司最新消息并不等于每个产品在该日都有新数据。

产品的选择与竞争分析为基于公开史实的复盘，涉及因果的部分是可检验判断；未披露的单项营收、利润或份额不估造，改用首发日期、已公布规格、使用量或可核实的经营证据。历史对手与现今替代方案分开看。SMART 验收应在相同业务条件下设定基线、可达目标与停损条件：软件／云先做四周试点；消费、实体及物流以一个完整销售或交付周期复核；科研按相同基准与独立复验，均不是历史内部 KPI。


**本篇图解入口：** [EPYC 霄龙](#p05) · [ROCm](#p08)。先读产品决策图与场景，再读正式产品图片、背景、完整成长史和竞争验证。

## 产品导航

1. [兼容 x86 处理器](#p01)
2. [Opteron](#p02)
3. [Athlon 64](#p03)
4. [Ryzen 锐龙](#p04)
5. [EPYC 霄龙](#p05)
6. [Radeon](#p06)
7. [Instinct](#p07)
8. [ROCm](#p08)

<a name="p01"></a>

## 01 · 兼容 x86 处理器

<img src="https://image.jimcdn.com/app/cms/image/transf/none/path/s674ac0b1a38a76e3/image/i3923e9e95b505928/version/1494177754/image.jpg" alt="兼容 x86 处理器 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AMD K5 - CPU MUSEUM - MUSEUM OF MICROPROCESSORS & DIE PHOTOGRAPHY](https://cpumuseum.jimdofree.com/museum/amd/k5/)；原图及商标权利归原权利人。*

**背景与选择：** 计算机厂需要第二来源和价格竞争，AMD可从已验证的兼容芯片进入，不必先发明全新软件生态。

**成长故事：** 早期Intel相关第二来源，1990年代Am386等兼容产品，后自研K5/K6；架构许可和研发争议要求合规。

**关键数据：** 1991 Am386推出；不同代指令/性能不可直接连算。

**竞争对手与验证：** Intel、Cyrix、其他CPU；比软件兼容、价格、供货和良率。

**参阅资料：** [处理器产品沿革](https://www.amd.com/content/dam/amd/en/documents/corporate/cr/cr2014-global-high-res.pdf#page=3) · [AMD64 兼容模式说明](https://www.amd.com/content/dam/amd/en/documents/processor-tech-docs/programmer-references/40332.pdf#page=37) · [公司原章与参考资料](../cases/55-amd.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p02"></a>

## 02 · Opteron

<img src="https://s3.amazonaws.com/s3.timetoast.com/public/uploads/photo/13978675/image/55b9a14a491b616de32b75cd7b6fb7ff" alt="Opteron 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Timeline: Evolucion Histórica de la PC Timetoast](https://www.timetoast.com/timelines/evolucion-historica-de-la-pc-e6d7f13d-d925-4c74-bf2e-e779f7ade1d6)；原图及商标权利归原权利人。*

**背景与选择：** 服务器用户要更大内存但不愿抛弃既有32位x86应用；AMD以64位扩展保留软件搬迁路径。

**成长故事：** 2003 Opteron发布，AMD64与集成内存控制器获得部分服务器客户端；后多核，性能与制造竞争变化，最终EPYC接续。

**关键数据：** 2003-04推出；64位架构非应用速度翻倍。

**竞争对手与验证：** Intel Xeon、Itanium、RISC服务器；比兼容、每瓦吞吐、服务器认证和成本。

**参阅资料：** [AMD Introduces the World's Most Advanced x86 Processor, Designed for the Demanding Datacen](https://ir.amd.com/news-events/press-releases/detail/180/amd-introduces-the-worlds-most-advanced-x86-processor-designed-for-the-demanding-datacenter) · [公司原章与参考资料](../cases/55-amd.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p03"></a>

## 03 · Athlon 64

<img src="https://www.techspot.com/articles-info/2043/images/2020-06-28-image-3.jpg" alt="Athlon 64 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：The Rise, Fall and Revival of AMD TechSpot](https://www.techspot.com/article/2043-amd-rise-fall-revival-history/)；原图及商标权利归原权利人。*

**背景与选择：** 消费PC需要更多计算与可兼容Windows应用；服务器64位路线可复用于桌面，降低软件生态起步成本。

**成长故事：** 2003 Athlon64及FX，后双核X2，游戏与桌面竞争；功耗/制程跌后后续Zen复苏，而旧系列退出。

**关键数据：** 2003-09发布；AMD64兼容32/64位程序，支持视OS而定。

**竞争对手与验证：** Pentium 4/Pentium D、Core；比同游戏应用的性能、功耗和整机价。

**参阅资料：** [公司原章与参考资料](../cases/55-amd.md#参考资料)。（本项主要沿用公司原章资料；图片出处仅用于视觉核对，不代表单项数字均有独立来源。）

[返回产品导航](#产品导航)

<a name="p04"></a>

## 04 · Ryzen 锐龙

<img src="https://cdn.mos.cms.futurecdn.net/RohTj8oDVEWTues9BjBu4W.jpg" alt="Ryzen 锐龙 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AMD Ryzen 7000 delivers on Zen 4's promise to outperform Intel Windows Central](https://www.windowscentral.com/hardware/amd-turns-up-the-heat-on-intel-with-performance-packed-ryzen-7000-processors)；原图及商标权利归原权利人。*

**背景与选择：** AMD此前CPU性能和能效承压，自有制造拆分后可把资源集中架构；Zen需给PC用户真实升级理由。

**成长故事：** 2017 Ryzen推出，Zen迭代与chiplet扩大核心和良率取舍；桌面、移动、集成图形和工作站版本扩，生态/主板支持影响复购。

**关键数据：** 2017首批Ryzen7含8核系列（官方发布）；2026 AMD收入134亿美元非Ryzen。

**竞争对手与验证：** Intel Core/Core Ultra、Apple Silicon；同比应用吞吐、功耗、主板总价、软件兼容。

**参阅资料：** [第一代锐龙发布](https://ir.amd.com/news-events/press-releases/detail/753/amd-ryzentm-7-desktop-processors-featuring-record-breaking-overclocking-performance-available-worldwide-today) · [公司原章与参考资料](../cases/55-amd.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p05"></a>

## 05 · EPYC 霄龙

**场景引入（虚构示例）：** 数据中心有大量软件授权与认证。芯片价格便宜并不够，换平台必须可预测且能运行原来应用。

![EPYC 霄龙｜服务器客户为什么愿意换CPU供应商？](../product-visuals/55-amd-p05.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[AMD为现代数据中心带来第四代AMD EPYC处理器，可提供卓越的性能、业界领先的能效和下一代架构 AMD](https://www.amd.com/zh-cn/newsroom/press-releases/2022-11-10-amd-amd-epyc.html)。 [放大图](../product-visuals/55-amd-p05.svg)。*


<img src="https://i.ebayimg.com/images/g/D7YAAOSwcpxhTat4/s-l500.jpg" alt="EPYC 霄龙 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AMD EPYC 7763 cpu processor 64 core 128 threads 2.45GHz 280W up to3.5GHz eBay](https://www.ebay.com/itm/174951544943)；原图及商标权利归原权利人。*

**背景与选择：** 云客户重视服务器多核、内存带宽、IO、长期供货与能效；Zen可利用多die扩规模。

**成长故事：** 2017 Naples，2019 Rome，后Milan、Genoa、Turin等；chiplet与代工分工让不同配置维持成本，企业认证需多年。

**关键数据：** 2017首发；2026Q3数据中心收入同比+97%，含Instinct等，不等于EPYC独立。

**竞争对手与验证：** Xeon、Arm Graviton/Axion等；比真实吞吐每瓦、迁移许可、SLA与采购。

**参阅资料：** [AMD为现代数据中心带来第四代AMD EPYC处理器，可提供卓越的性能、业界领先的能效和下一代架构 AMD](https://www.amd.com/zh-cn/newsroom/press-releases/2022-11-10-amd-amd-epyc.html) · [AMD推出第五代AMD EPYC CPU，延续现代数据中心性能和特性的领导地位](https://www.amd.com/zh-cn/newsroom/press-releases/2024-10-10-amd-launches-5th-gen-amd-epyc-cpus-maintaining-le.html) · [公司原章与参考资料](../cases/55-amd.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p06"></a>

## 06 · Radeon

<img src="https://c.nau.ch/i/9QpDQD/900/radeon-rx.jpg" alt="Radeon 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AMD enthüllt Radeon RX 9000: Neue Ära der Grafikleistung Nau.ch](https://www.nau.ch/news/digital/amd-enthullt-radeon-rx-9000-neue-ara-der-grafikleistung-66929548)；原图及商标权利归原权利人。*

**背景与选择：** AMD原主业CPU无法覆盖游戏图形加速，ATI有独立GPU和驱动技术；图形可同CPU、游戏主机协同。

**成长故事：** ATI早期Radeon，2006 AMD收购，后RDNA、光追、FSR、主机APU等；驱动和开发生态影响游戏体验。

**关键数据：** 2006 ATI交易约54亿美元（公告）；非Radeon单独收入。

**竞争对手与验证：** NVIDIA GeForce、Intel Arc、主机；比同画质帧时间、功耗、显存/价格和驱动稳定。

**参阅资料：** [25 Years of Radeon™ Innovation](https://www.amd.com/content/dam/amd/en/documents/products/graphics/radeon/amd-radeon-rx-9000-series-keynote.pdf#page=4) · [公司原章与参考资料](../cases/55-amd.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p07"></a>

## 07 · Instinct

<img src="https://cdn.mos.cms.futurecdn.net/TpxaQV55sV3hKGninY6uwi.jpg" alt="Instinct 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AMD Reveals Instinct MI210 PCIe Card for Exascale HPC Tom's Hardware](https://www.tomshardware.com/news/amd-launches-instinct-mi210-pcie-card)；原图及商标权利归原权利人。*

**背景与选择：** 机器学习及高性能计算需要并行GPU，AMD可复用图形架构经验但要打造服务器内存、互联与软件。

**成长故事：** 2016 Radeon Instinct公布，后MI100/CDNA、MI200、MI300，2020年代与ROCm平台和系统合作扩训练/推理，多集群容错和框架支持关键。

**关键数据：** 2023 MI300系列发布；2026 Q3数据中心+97%含EPYC等，单型号营收未知。

**竞争对手与验证：** NVIDIA H/B系列、TPU、Trainium；同任务/质量比每token成本、训练吞吐、供给和迁移。

**参阅资料：** [AMD introduces Radeon Instinct: Accelerating Machine Intelligence :: Advanced Micro Device](https://ir.amd.com/news-events/press-releases/detail/740/amd-introduces-radeon-instinct-accelerating-machine-intelligence) · [Instinct 与 ROCm 公告](https://www.amd.com/en/newsroom/press-releases/2023-12-6-amd-delivers-leadership-portfolio-of-data-center-a.html) · [公司原章与参考资料](../cases/55-amd.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p08"></a>

## 08 · ROCm

**场景引入（虚构示例）：** 一家公司购买GPU，千行CUDA代码未必能原样运行在另一种平台。软件库和工具决定换硬件的时间成本。

![ROCm｜为什么有了AI芯片还需要软件栈？](../product-visuals/55-amd-p08.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[ROCm release history — AMD ROCm 10.2.0](https://rocm.docs.amd.com/en/latest/release/versions.html)。 [放大图](../product-visuals/55-amd-p08.svg)。*


<img src="https://cdn.neowin.com/news/images/uploaded/2026/01/1767690408_amd_ces_2026_30.webp" alt="ROCm 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AMD ROCm, open source Nvidia CUDA rival, gets massive Windows & Linux improvements - Softw](https://nsaneforums.com/news/software-news/amd-rocm-open-source-nvidia-cuda-rival-gets-massive-windows-linux-improvements-r33094/)；原图及商标权利归原权利人。*

**背景与选择：** 有加速器但开发者已有CUDA代码；开放编译库和主流框架适配是迁移关键，不仅价格。

**成长故事：** 2016 ROCm开放平台，HIP移植、数学/通信库、PyTorch等持续适配；现代Instinct与部分Radeon支持按硬件/系统矩阵变化。

**关键数据：** 2016公开推出；版本支持范围与性能依官方文档，无独立许可收入。

**竞争对手与验证：** CUDA、oneAPI、OpenCL、JAX/XLA；跑实际客户模型、比编译/调试、算子覆盖和长期维护。

**参阅资料：** [ROCm release history — AMD ROCm 10.2.0](https://rocm.docs.amd.com/en/latest/release/versions.html) · [ROCm release history — AMD ROCm 10.1.0](https://rocmdocs.amd.com/en/latest/release/versions.html) · [公司原章与参考资料](../cases/55-amd.md#参考资料)。

[返回产品导航](#产品导航)
