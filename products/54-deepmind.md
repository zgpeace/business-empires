# DeepMind｜逐项产品故事

[全书目录](../README.md) · [产品总索引](README.md) · [产品图解阅读室](../product-visuals/README.md) · [公司案例与路线图](../cases/54-deepmind.md)

本页独立拆解 **6 项** 代表产品、业务、渠道或研究系统；不将收购标的、失败项目与自主研发混为一谈。资料核对截至 **2026-12-30**，各数据以实际可查年份为准。

**公司层面最近核实节点：** [2026-12-10 激酶构象研究进展](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)（2026-12-30 核对）。公司最新消息并不等于每个产品在该日都有新数据。

产品的选择与竞争分析为基于公开史实的复盘，涉及因果的部分是可检验判断；未披露的单项营收、利润或份额不估造，改用首发日期、已公布规格、使用量或可核实的经营证据。历史对手与现今替代方案分开看。SMART 验收应在相同业务条件下设定基线、可达目标与停损条件：软件／云先做四周试点；消费、实体及物流以一个完整销售或交付周期复核；科研按相同基准与独立复验，均不是历史内部 KPI。


**本篇图解入口：** [AlphaFold](#p03) · [AlphaFold DB](#p04)。先读产品决策图与场景，再读正式产品图片、背景、完整成长史和竞争验证。

## 产品导航

1. [DQN 研究系统](#p01)
2. [AlphaGo 研究系统](#p02)
3. [AlphaFold](#p03)
4. [AlphaFold DB](#p04)
5. [Gemini 模型家族](#p05)
6. [AlphaFold Kinome](#p06)

<a name="p01"></a>

## 01 · DQN 研究系统

<img src="https://tk.ismcdn.jp/mwimgs/0/1/1140/img_01de86189a65e15b733ca1c7721d125182942.jpg" alt="DQN 研究系统 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：グーグルAI幹部が明かす｢AIと共存｣に2つの道筋 ｢Google DeepMind｣で実現してきたこととは？ ライフ 東洋経済オンライン](https://toyokeizai.net/articles/-/845835?display=b)；原图及商标权利归原权利人。*

**背景与选择：** 电子游戏奖惩清晰、可反复重试，成为低成本训练环境；DeepMind测试从像素自动学习动作而非手写每个游戏策略。

**成长故事：** 2013早期DQN、2015 Nature论文在多款Atari游戏评测；经验回放、目标网络等研究推动后续 RL，游戏成功不能直接用于生产决策。

**关键数据：** 2015论文评测49款Atari游戏（实验口径）；非商业产品营收。

**竞争对手与验证：** 传统规划、其他RL方法、后续Rainbow/模型型方法；同环境/种子比较样本效率和稳健。

**参阅资料：** [公司原章与参考资料](../cases/54-deepmind.md#参考资料)。（本项主要沿用公司原章资料；图片出处仅用于视觉核对，不代表单项数字均有独立来源。）

[返回产品导航](#产品导航)

<a name="p02"></a>

## 02 · AlphaGo 研究系统

<img src="https://www.stoplusjednicka.cz/sites/default/files/clankyold/obrazky/1/4/5/7/9/1/0/0/0/1/alphago-lee-sedol-game-4-aja-huang-lee-sedol-2-99.jpg" alt="AlphaGo 研究系统 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Historické vítězství: Umělá inteligence Google porazila velmistra Go 100+1 zahraniční zají](https://www.stoplusjednicka.cz/historicke-vitezstvi-umela-inteligence-google-porazila-velmistra-go)；原图及商标权利归原权利人。*

**背景与选择：** 围棋分支巨大，传统穷举难以处理；结合神经网络策略/价值与蒙特卡洛树搜索可让计算更集中。

**成长故事：** 2015战胜樊麾，2016对李世石，2017 AlphaGo Zero使用自我对弈；后AlphaZero扩棋类，工具与科学研究方法不能混为一谈。

**关键数据：** 2016与李世石五番棋4:1；一次赛事结果非一般智能指标。

**竞争对手与验证：** 其他围棋程序、人类职业棋手、其他搜索学习；比规则一致的胜率、训练成本和可复现。

**参阅资料：** [AlphaGo: using machine learning to master the ancient game of Go](https://blog.google/innovation-and-ai/products/alphago-machine-learning-game-go/) · [AlphaGo — Google DeepMind](https://deepmind.google/research/alphago/) · [公司原章与参考资料](../cases/54-deepmind.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p03"></a>

## 03 · AlphaFold

**场景引入（虚构示例）：** 序列像一行字符；真正执行生命功能的是折叠后的分子。预测结构可以缩小实验范围，但预测不是实验本身。

![AlphaFold｜知道蛋白质序列，怎样得到三维结构？](../product-visuals/54-deepmind-p03.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[AlphaFold — Google DeepMind](https://deepmind.google/science/alphafold/)。 [放大图](../product-visuals/54-deepmind-p03.svg)。*


<img src="https://aisouken.blob.core.windows.net/article/10301/Alphafold.webp" alt="AlphaFold 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AlphaFoldとは？AIによるタンパク質構造予測の革命と今後の展望を徹底解説 AI総合研究所](https://www.ai-souken.com/article/what-is-alphafold)；原图及商标权利归原权利人。*

**背景与选择：** 实验测蛋白质结构耗时，序列可用却不等于功能已知；预测结构可帮助科学家选择值得做的实验。

**成长故事：** 2018 AlphaFold参加CASP13，2020 AlphaFold2 CASP14突破，2021开放代码和模型；2024 AlphaFold3拓分子相互作用，2026探索Kinome。

**关键数据：** 2020 CASP14指标见官方与论文；高结构置信度不代表临床有效。

**竞争对手与验证：** Rosetta、ESMFold、实验冷冻电镜/晶体学；盲测结构误差、阴性案例、实验验证。

**参阅资料：** [AlphaFold — Google DeepMind](https://deepmind.google/science/alphafold/) · [AlphaFold: Using AI for scientific discovery — Google DeepMind](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery/) · [公司原章与参考资料](../cases/54-deepmind.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p04"></a>

## 04 · AlphaFold DB

**场景引入（虚构示例）：** 研究者要看一个蛋白结构，过去可能需等待新计算。预计算资源让更多人先看到预测，再决定做哪项实验。

![AlphaFold DB｜数据库为什么能改变研究方式？](../product-visuals/54-deepmind-p04.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[AlphaFold — Google DeepMind](https://deepmind.google/science/alphafold/)。 [放大图](../product-visuals/54-deepmind-p04.svg)。*


<img src="https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0775/10767828/5974ccee23f7/gkad1011figgra1.jpg" alt="AlphaFold DB 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Checking your browser - reCAPTCHA](https://pubmed.ncbi.nlm.nih.gov/37933859/)；原图及商标权利归原权利人。*

**背景与选择：** 预测成果只在论文或服务器中，科研团队要反复运行并整理相同蛋白；公开检索数据库减少重复算力。

**成长故事：** 2021与EMBL-EBI上线数据库，初始覆盖约35万结构，2022扩大超过2亿预测结构，提供置信信息与下载。

**关键数据：** 2022超过2亿预测结构（官方数据库口径）；非已实验解析蛋白数。

**竞争对手与验证：** PDB实验结构库、其他预测数据库、自行建模；比可获得、置信、实验支持、版本可追溯。

**参阅资料：** [AlphaFold — Google DeepMind](https://deepmind.google/science/alphafold/) · [Putting the power of AlphaFold into the world’s hands — Google DeepMind](https://deepmind.google/blog/putting-the-power-of-alphafold-into-the-worlds-hands/) · [公司原章与参考资料](../cases/54-deepmind.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p05"></a>

## 05 · Gemini 模型家族

<img src="https://cdn.buttercms.com/output%3Df%3Awebp/OUFqMfdQha4FRVOGzqTb" alt="Gemini 模型家族 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：The 8 Leading AI LLM Models in 2024 Essa Mamdani Essa Mamdani](https://essamamdani.com/the-8-leading-ai-llm-models-in-2024)；原图及商标权利归原权利人。*

**背景与选择：** Google内部多个AI团队需统一研究、训练和多模态产品，既要服务搜索与云，也需外部开发接口。

**成长故事：** 2023 Google Brain与DeepMind合并，同年Gemini首发；后2.0及更新系列、工具/推理、设备侧、Vertex AI和搜索应用，评测必须按版本/场景。

**关键数据：** 2023发布Ultra/Pro/Nano；2026搜索/云业绩不归模型独立。

**竞争对手与验证：** OpenAI GPT、Claude、开源模型；比多模态、工具、上下文、成本和安全。

**参阅资料：** [Introducing Gemini: Google’s most capable AI model yet](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/) · [Introducing Gemini: our largest and most capable AI model](https://blog.google/intl/en-in/company-news/technology/introducing-gemini-our-largest-and-most-capable-ai-model/) · [公司原章与参考资料](../cases/54-deepmind.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p06"></a>

## 06 · AlphaFold Kinome

<img src="https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bd49/10238671/e4b36db6c155/nihms-1882688-f0003.jpg" alt="AlphaFold Kinome 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Checking your browser - reCAPTCHA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10238671/)；原图及商标权利归原权利人。*

**背景与选择：** 静态蛋白质结构不能直接展示激酶状态变化，药物设计可能需要候选构象；从已有预测技术延伸到实验假设。

**成长故事：** 2026-12-10官方发布研究介绍，探索激酶构象预测；后续需要独立结构与功能实验，不能以科研公告写成功药。

**关键数据：** 2026-12-10公告为研究节点，无临床结果或商业营收主张。

**竞争对手与验证：** 分子动力学、其他结构预测、实验技术；比盲测、构象覆盖、实验命中与不确定性。

**参阅资料：** [AlphaFold: Using AI for scientific discovery — Google DeepMind](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery-2020/) · [AlphaFold: Using AI for scientific discovery — Google DeepMind](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery/) · [公司原章与参考资料](../cases/54-deepmind.md#参考资料)。

[返回产品导航](#产品导航)
