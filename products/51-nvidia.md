# NVIDIA｜逐项产品故事

[全书目录](../README.md) · [产品总索引](README.md) · [产品图解阅读室](../product-visuals/README.md) · [公司案例与路线图](../cases/51-nvidia.md)

本页独立拆解 **8 项** 代表产品、业务、渠道或研究系统；不将收购标的、失败项目与自主研发混为一谈。资料核对截至 **2026-12-30**，各数据以实际可查年份为准。

**公司层面最近核实节点：** [2026 FY27 Q3 数据中心继续大规模扩张](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027/)（2026-12-30 核对）。公司最新消息并不等于每个产品在该日都有新数据。

产品的选择与竞争分析为基于公开史实的复盘，涉及因果的部分是可检验判断；未披露的单项营收、利润或份额不估造，改用首发日期、已公布规格、使用量或可核实的经营证据。历史对手与现今替代方案分开看。SMART 验收应在相同业务条件下设定基线、可达目标与停损条件：软件／云先做四周试点；消费、实体及物流以一个完整销售或交付周期复核；科研按相同基准与独立复验，均不是历史内部 KPI。


**本篇图解入口：** [CUDA](#p03) · [DGX](#p05) · [Blackwell](#p07)。先读产品决策图与场景，再读正式产品图片、背景、完整成长史和竞争验证。

## 产品导航

1. [RIVA 128](#p01)
2. [GeForce](#p02)
3. [CUDA](#p03)
4. [Tesla 与数据中心 GPU](#p04)
5. [DGX](#p05)
6. [Mellanox 与 InfiniBand](#p06)
7. [Blackwell](#p07)
8. [Rubin](#p08)

<a name="p01"></a>

## 01 · RIVA 128

<img src="https://www.pcgameshardware.de/screenshots/1280x1024/2023/04/NVidia_Riva_128-pcgh.jpg" alt="RIVA 128 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Nvidia wird 30 - Alles Gute: Der rasche Aufstieg zum aktuell unangefochtenen GPU-Primus](https://www.pcgameshardware.de/Retrospektive-Thema-214694/Specials/Nvidia-Geforce-Grafikkarte-Ueberblick-Geschichte-1416619/)；原图及商标权利归原权利人。*

**背景与选择：** 早期PC的2D和3D加速标准变化快，NVIDIA第一代NV1走了与市场不一致的技术路线；Windows Direct3D等要求流行的三角形体系和兼容。

**成长故事：** 1997 RIVA 128改用更吻合PC游戏标准的架构，集成2D/3D，借OEM与游戏开发者扩大；收入帮助下一代GPU设计。

**关键数据：** 1997发布；RIVA 128在早期图形产品的技术和销量口径见NVIDIA历史档案，非今时收入。

**竞争对手与验证：** 3dfx Voodoo、ATI Rage、Matrox；比驱动/API兼容、画面、帧率、整机成本。

**参阅资料：** [Nvidia Corporate Timeline](https://www.nvidia.com/content/timeline/time_97.html) · [Nvidia Corporate Timeline](https://www.nvidia.com/content/timeline/time_98.html) · [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p02"></a>

## 02 · GeForce

<img src="https://image.slidesharecdn.com/sg2006kilgard-091013111546-phpapp02/75/NVIDIA-Graphics-Cg-and-Transparency-4-2048.jpg" alt="GeForce 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：NVIDIA Graphics, Cg, and Transparency PPT](https://www.slideshare.net/slideshow/nvidia-graphics-cg-and-transparency-2210014/2210014)；原图及商标权利归原权利人。*

**背景与选择：** 游戏3D模型变复杂，CPU承担几何计算消耗性能；把部分变换与光照交GPU使电脑能稳定画更多帧。

**成长故事：** 1999 GeForce 256，后可编程着色器、2006统一着色架构、RTX光追与DLSS；游戏更新要求开发者支持而非硬件参数独立。

**关键数据：** 1999发布GeForce256；2018 RTX初代；2026数据中心大幅增长非GeForce游戏收入。

**竞争对手与验证：** AMD Radeon、Intel Arc、主机；比同游戏分辨率/帧时间、功耗、售价和软件特性。

**参阅资料：** [补充产品／历史资料](https://www.nvidia.com/en-us/geforce/graphics-cards/) · [GeForce 8800 技术简报](https://www.nvidia.com/content/PDF/Geforce_8800/GeForce_8800_GPU_Architecture_Technical_Brief.pdf#page=20) · [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p03"></a>

## 03 · CUDA

**场景引入（虚构示例）：** 研究员模型跑在GPU上，不只是芯片速度重要；已经写好的库、调试经验和团队技能，也会决定下一次采购。

![CUDA｜学会一套编程工具为什么会留下来？](../product-visuals/51-nvidia-p03.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[公司原章与参考资料](../cases/51-nvidia.md#参考资料)。 [放大图](../product-visuals/51-nvidia-p03.svg)。*


<img src="https://img1.daumcdn.net/thumb/R1280x0/?fname=https%3A%2F%2Fblog.kakaocdn.net%2Fdn%2Fseb86%2FbtsMMmofRyO%2FiQSzNwONBY4sHGgbDwsZo1%2Fimg.png&amp;scode=mtistory2" alt="CUDA 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：NVIDIA Driver, CUDA, cuDNN 설치하기 in Windows :: 머가필요해](https://www.whatwant.com/entry/NVIDIA-Driver-CUDA-cuDNN)；原图及商标权利归原权利人。*

**背景与选择：** 研究者把显卡当计算阵列却需借图形API间接表达数学；若让GPU可由C/C++式工具编程，游戏以外的计算客户可复用设备。

**成长故事：** 2006 CUDA公布、2007 SDK公开；库、编译器、调试与高校教材积累，2012 AlexNet在GPU计算示范，随后cuDNN、TensorRT、NCCL及生态。代码长期兼容也形成迁移成本。

**关键数据：** 2012 AlexNet论文使用两块 GTX 580；不把CUDA安装数等同付费收入（多数工具免费使用）。

**竞争对手与验证：** AMD ROCm、OpenCL、oneAPI、专用ASIC编译栈；比同模型可跑程度、编译/调试、吞吐、迁移工时和可靠。

**参阅资料：** [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。（本项主要沿用公司原章资料；图片出处仅用于视觉核对，不代表单项数字均有独立来源。）

[返回产品导航](#产品导航)

<a name="p04"></a>

## 04 · Tesla 与数据中心 GPU

<img src="https://www.dvhardware.net/news/nvidia_tesla_c2050_s2070.jpg" alt="Tesla 与数据中心 GPU 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：NVIDIA Fermi for supercomputers unveiled today - DVHARDWARE](https://www.dvhardware.net/article39200.html)；原图及商标权利归原权利人。*

**背景与选择：** 学术研究GPU能算但消费卡内存、精度、ECC和长期维护不适合企业；NVIDIA把GPGPU包装为服务器加速器。

**成长故事：** 2007 Tesla系列，Fermi/Kepler等高性能计算；2017 Volta Tensor Core，2020 Ampere、2022 Hopper支持AI；NVLink、多GPU和推理库使采购从单卡到集群。

**关键数据：** 2026 FY27Q3数据中心收入1076亿美元+110%（包括网络及多产品），不能当Tesla旧品牌或单卡收入。

**竞争对手与验证：** AMD Instinct、Google TPU、AWS Trainium、Intel Gaudi；同模型/精度/时限比训练、推理总成本、供给与生态。

**参阅资料：** [NVIDIA Delivers Massive Performance Leap for Deep Learning, HPC Applications With NVIDIA T](https://nvidianews.nvidia.com/news/nvidia-delivers-massive-performance-leap-for-deep-learning-hpc-applications-with-nvidia-tesla-p100-accelerators-6622437) · [GeForce 8800 技术简报](https://www.nvidia.com/content/PDF/Geforce_8800/GeForce_8800_GPU_Architecture_Technical_Brief.pdf#page=20) · [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p05"></a>

## 05 · DGX

**场景引入（虚构示例）：** GPU可以买到，但怎样供电、冷却、互联、安装驱动才能让模型跑起来？集成系统出售的是更短上线时间。

![DGX｜买八块GPU就等于有一台AI服务器吗？](../product-visuals/51-nvidia-p05.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[NVIDIA Advances AI Computing Revolution with New Volta-Based DGX Systems NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-advances-ai-computing-revolution-with-new-volta-based-dgx-systems)。 [放大图](../product-visuals/51-nvidia-p05.svg)。*


<img src="https://img.cheyun.com/w3/196/large/14642326546196.jpg" alt="DGX 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：车云网](https://www.cheyun.com/articleDetail/10819)；原图及商标权利归原权利人。*

**背景与选择：** 研究团队采购单卡后还需处理主板、连线、网络、驱动和分布式系统；交付能立即上线的整机可少重复搭建。

**成长故事：** 2016 DGX-1集成多GPU、NVLink与软件；后DGX-2、A100/H100、DGX SuperPOD、云服务，系统规模从一台到集群。

**关键数据：** 2016 DGX-1 8块Tesla P100 GPU、美国公布价129000美元（历史配置）；非当前系统价格。

**竞争对手与验证：** OEM GPU服务器、自建集群、云实例及AMD平台；比端到端吞吐、利用、停机与上线时间。

**参阅资料：** [NVIDIA Advances AI Computing Revolution with New Volta-Based DGX Systems NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-advances-ai-computing-revolution-with-new-volta-based-dgx-systems) · [NVIDIA Launches World's First Deep Learning Supercomputer NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-launches-world-s-first-deep-learning-supercomputer) · [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p06"></a>

## 06 · Mellanox 与 InfiniBand

<img src="https://static.wixstatic.com/media/37bb8d_d3abfde63e3d430e9646112e4dc93579~mv2.png/v1/fit/w_500%2Ch_500%2Cq_90/file.png" alt="Mellanox 与 InfiniBand 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：NVIDIA Mellanox® MCS7500 / CS7500 130Tb/s, 648-port EDR chassis switch TES-IT](https://www.tes-itsolutions.com/product-page/nvidia-mellanox-mcs7500-130tb-s-648-port-edr-chassis-switch)；原图及商标权利归原权利人。*

**背景与选择：** 单机GPU快却等待跨服务器数据，同步会拖慢训练；高速低延迟互联是系统性能瓶颈。

**成长故事：** Mellanox自行开发InfiniBand及Ethernet，2019 NVIDIA宣布收购、2020完成；ConnectX、Spectrum-X、Quantum等连接AI/高性能集群。

**关键数据：** 2020完成收购约69亿美元（交易额非营业收入）；网络销售含数据中心分部。

**竞争对手与验证：** Broadcom/Marvell以太网、标准Ethernet/RoCE、其他高速网络；比同步延迟、拥塞、拓扑成本与可维护。

**参阅资料：** [NVIDIA Announces Mellanox InfiniBand for Exascale AI Supercomputing NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-announces-mellanox-infiniband-for-exascale-ai-supercomputing) · [NVIDIA Completes Acquisition of Mellanox, Creating Major Force Driving Next-Gen Data Cente](https://nvidianews.nvidia.com/news/nvidia-completes-acquisition-of-mellanox-creating-major-force-driving-next-gen-data-centers) · [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p07"></a>

## 07 · Blackwell

**场景引入（虚构示例）：** 模型跨多块芯片运行时，等待数据可能比计算还耗时。必须同时设计芯片、互联、供电、软件和整机。

![Blackwell｜GB200的价值为何不只在一块芯片？](../product-visuals/51-nvidia-p07.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[公司原章与参考资料](../cases/51-nvidia.md#参考资料)。 [放大图](../product-visuals/51-nvidia-p07.svg)。*


<img src="https://cdn.i-scmp.com/sites/default/files/d8/images/canvas/2025/11/07/022a13ff-03eb-4fa5-8b69-ea1e8f269d51_1126e908.jpg" alt="Blackwell 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Nvidia CEO says no ‘active discussions’ on selling advanced Blackwell chips to China South](https://www.scmp.com/tech/tech-war/article/3331916/nvidia-ceo-says-no-active-discussions-selling-advanced-blackwell-chips-china)；原图及商标权利归原权利人。*

**背景与选择：** 模型参数、长上下文和推理需求增长，单张Hopper性能不够，机架级互联、内存和功耗共同限制。

**成长故事：** 2024公布Blackwell，B200/GB200、NVLink平台与整机设计；量产及客户部署后进一步迭代Blackwell Ultra。发布与实际部署/收入必须分开。

**关键数据：** 2024首发公布，Blackwell B200双芯片设计；2026数据中心数字含多代产品，不作Blackwell独立。

**竞争对手与验证：** AMD MI300/MI350、TPU、Trainium、Hopper；固定模型输出质量对照每token总成本、供电和交付。

**参阅资料：** [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。（本项主要沿用公司原章资料；图片出处仅用于视觉核对，不代表单项数字均有独立来源。）

[返回产品导航](#产品导航)

<a name="p08"></a>

## 08 · Rubin

<img src="https://st.quantrimang.com/photos/image/2026/01/06/nvidia-gioi-thieu-nen-tang-ai-rubin1.jpg" alt="Rubin 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：NVIDIA giới thiệu nền tảng AI Rubin, Microsoft sẵn sàng triển khai](https://quantrimang.com/lang-cong-nghe/nvidia-gioi-thieu-nen-tang-ai-rubin-212980)；原图及商标权利归原权利人。*

**背景与选择：** 下一代智能体与模型推理需更高内存、CPU/GPU与网络协同；不能无限仅增GPU核心。

**成长故事：** 2024/25路线图、2026平台公告，Vera CPU/Rubin GPU与网络内存方案联动，客户是否达到量产和稳定上线须以具体交付证明。

**关键数据：** 2026路线图和产品公告为里程碑；未把预计性能/收入写成已实现数据。

**竞争对手与验证：** AMD Helios、Google TPU、AWS Trainium、Blackwell；比同业务实际可购容量、能耗、迁移和每验收token成本。

**参阅资料：** [公司原章与参考资料](../cases/51-nvidia.md#参考资料)。（本项主要沿用公司原章资料；图片出处仅用于视觉核对，不代表单项数字均有独立来源。）

[返回产品导航](#产品导航)
