# OpenAI｜逐项产品故事

[全书目录](../README.md) · [产品总索引](README.md) · [产品图解阅读室](../product-visuals/README.md) · [公司案例与路线图](../cases/52-openai.md)

本页独立拆解 **9 项** 代表产品、业务、渠道或研究系统；不将收购标的、失败项目与自主研发混为一谈。资料核对截至 **2026-12-30**，各数据以实际可查年份为准。

**公司层面最近核实节点：** [2026-12 模型与行业工作流产品演进](https://openai.com/news/product-releases/?display=list)（2026-12-30 核对）。公司最新消息并不等于每个产品在该日都有新数据。

产品的选择与竞争分析为基于公开史实的复盘，涉及因果的部分是可检验判断；未披露的单项营收、利润或份额不估造，改用首发日期、已公布规格、使用量或可核实的经营证据。历史对手与现今替代方案分开看。SMART 验收应在相同业务条件下设定基线、可达目标与停损条件：软件／云先做四周试点；消费、实体及物流以一个完整销售或交付周期复核；科研按相同基准与独立复验，均不是历史内部 KPI。


**本篇图解入口：** [OpenAI API](#p03) · [ChatGPT](#p05) · [Codex 编程智能体](#p07)。先读产品决策图与场景，再读正式产品图片、背景、完整成长史和竞争验证。

## 产品导航

1. [Gym](#p01)
2. [GPT 模型系列](#p02)
3. [OpenAI API](#p03)
4. [DALL·E](#p04)
5. [ChatGPT](#p05)
6. [Whisper](#p06)
7. [Codex 编程智能体](#p07)
8. [ChatGPT Enterprise](#p08)
9. [ChatGPT Pro](#p09)

<a name="p01"></a>

## 01 · Gym

<img src="https://i0.wp.com/newscrewdriver.com/wp-content/uploads/2019/06/openai-gym.jpg?fit=1200%2C753&amp;ssl=1" alt="Gym 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Quick Overview: OpenAI Gym – New Screwdriver](https://newscrewdriver.com/2019/06/01/quick-overview-openai-gym/)；原图及商标权利归原权利人。*

**背景与选择：** 强化学习研究者在不同仿真/游戏和评测设置中难复现实验；统一环境接口比单个算法更有共同价值。

**成长故事：** 2016 OpenAI Gym beta，汇集环境、统一reset/step等接口；高校和开源项目广用，后维护生态演化为Gymnasium等 fork，研究工具并非商业订阅。

**关键数据：** 2016发布；环境版本和基准成绩不可跨设置盲比。

**竞争对手与验证：** DeepMind Control Suite、MuJoCo接口、PettingZoo/Gymnasium；比复现、环境覆盖和维护。

**参阅资料：** [OpenAI Gym Beta OpenAI](https://openai.com/index/openai-gym-beta/) · [Train Your Reinforcement Learning Agents at the OpenAI Gym NVIDIA Technical Blog](https://developer.nvidia.com/blog/train-reinforcement-learning-agents-openai-gym/) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p02"></a>

## 02 · GPT 模型系列

<img src="https://pbs.twimg.com/media/HDW27KNakAAX-aV.jpg" alt="GPT 模型系列 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：latentsauce (@latentsauce) on X](https://x.com/latentsauce)；原图及商标权利归原权利人。*

**背景与选择：** 语言任务往往需要逐项标注与训练，大规模预训练可复用通用表示；模型规模增长也会增加训练费用与幻觉。

**成长故事：** 2018 GPT，2019 GPT-2，2020 GPT-3/API，2023 GPT-4，2024 GPT-4o及推理模型；2026 GPT-6系列继续扩通用/代理工作，官方版本与任务表现分开。

**关键数据：** 2020 GPT-3论文最大模型1750亿参数；2026-12 GPT-6.3 Astra 官方更新；新款参数及独立收入未披露。

**竞争对手与验证：** Claude、Gemini、Llama/Qwen、DeepSeek；同任务评估准确/成本/延迟、数据安全和迁移。

**参阅资料：** [补充产品／历史资料](https://openai.com/index/chatgpt/) · [补充资料 2](https://openai.com/index/gpt-6-astra/) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p03"></a>

## 03 · OpenAI API

**场景引入（虚构示例）：** 开发团队只需要从文本中抽取字段，训练完整模型太昂贵。租用接口节省研发，也带来模型版本与数据治理风险。

![OpenAI API｜买模型API，为什么不用先训练一个模型？](../product-visuals/52-openai-p03.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[OpenAI API OpenAI](https://openai.com/index/openai-api/?trk=article-ssr-frontend-pulse_little-text-block)。 [放大图](../product-visuals/52-openai-p03.svg)。*


<img src="https://cdn.ai.cc/aitools/excel-openai-tabulate.jpg" alt="OpenAI API 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Análises do Excel (OpenAI Tabulate) 2026: Detalhes, Preços e Recursos](https://www.ai.cc/pt/app/excel-openai-tabulate/)；原图及商标权利归原权利人。*

**背景与选择：** 模型训练成本高，小团队不愿自建集群；API让开发者按实际调用付费，把研究能力变成应用层的通用部件。

**成长故事：** 2020发布API，后嵌入、代码、图像、函数调用、结构化输出与Responses/工具接口；企业加入治理/配额，模型退役使维护成为成本。

**关键数据：** 2020 API发布；token价格随模型、缓存和时间变，独立API收入未核实。

**竞争对手与验证：** Anthropic API、Gemini API、Azure托管、自建开源；比同任务通过率、单位成本、SLA、安全、退出方案。

**参阅资料：** [OpenAI API OpenAI](https://openai.com/index/openai-api/?trk=article-ssr-frontend-pulse_little-text-block) · [Introducing OpenAI OpenAI](https://openai.com/index/introducing-openai/?_sm_nck=1) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p04"></a>

## 04 · DALL·E

<img src="https://www.tutorialspoint.com/gen-ai/images/dall-e-visual-content-creation.jpg" alt="DALL·E 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Generative AI for Educators](https://www.tutorialspoint.com/gen-ai/generative-ai-for-educators.htm)；原图及商标权利归原权利人。*

**背景与选择：** 设计构思常需多轮草图和手工修改，模型从文字生成图像可让不熟工具者先表达构图；准确性、版权与安全是边界。

**成长故事：** 2021 DALL·E，2022 DALL·E 2，2023 DALL·E 3与ChatGPT集成，后统一多模态图像生成与编辑产品；不把所有后续图像模型都称DALL·E。

**关键数据：** 2021首代公布；早期模型规格和图像生成价格随版本变化，未单独披露收益。

**竞争对手与验证：** Midjourney、Stable Diffusion、Adobe Firefly、人工设计；比提示遵循、修改工时、权利与合格输出成本。

**参阅资料：** [DALL·E: Creating images from text OpenAI](https://openai.com/index/dall-e/?from=groupmessage) · [DALL·E: Creating images from text OpenAI](https://openai.com/index/dall-e/?office=6129) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p05"></a>

## 05 · ChatGPT

**场景引入（虚构示例）：** 一个不懂编程的人想改邮件。API需要另外写程序，聊天界面把模型能力直接交给普通人，也能承接用户反馈。

![ChatGPT｜为什么公众聊天框和API不是同一产品？](../product-visuals/52-openai-p05.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[2025 OpenAI 商业客户公告](https://openai.com/index/1-million-businesses-putting-ai-to-work/)。 [放大图](../product-visuals/52-openai-p05.svg)。*


<img src="https://media.licdn.com/dms/image/v2/D5622AQHonsoRFsOFqA/feedshare-shrink_800/B56ZrXUS9qHYAg-/0/1764549013804?e=2147483647&amp;t=HEW0afsENMuB7xQfrMR9sqltXM26Wsd4Dp3zm2jHG_s&amp;v=beta" alt="ChatGPT 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Today it's been three years since OpenAI launched ChatGPT. Or rather *just* three years an](https://www.linkedin.com/posts/dkundel_today-its-been-three-years-since-openai-activity-7401054989948919809-_Aza)；原图及商标权利归原权利人。*

**背景与选择：** 原GPT通过API需开发者写代码，普通人只需对话反馈即可体验；2022研究预览用指令遵循与聊天界面降低门槛。

**成长故事：** 2022-11发布，2023 Plus及插件/工具，2024多模态与记忆，后搜索、深度研究、文件、连接器和工作流。2026模型和行业版迭代，须人验收与权限。

**关键数据：** 2022-11-30首发；2026-12模型与金融行业公告不是用户量/营收证明。

**补充证据：** OpenAI 2025-11-05 公司公告披露 ChatGPT 超过 8 亿周活用户，并称全球有超过 100 万直接付费商用客户；后者包括 ChatGPT for Work 与直接 API 消费的组织，属于不同口径，不能据此计算 ChatGPT 的付费转化率。 [2025 OpenAI 商业客户公告](https://openai.com/index/1-million-businesses-putting-ai-to-work/)。

**竞争对手与验证：** Claude.ai、Gemini、Copilot、Perplexity；比真实工作、错误返工、延迟、每验收任务成本和隐私。

**参阅资料：** [Introducing ChatGPT OpenAI](https://openai.com/index/chatgpt/) · [Introducing ChatGPT OpenAI](https://openai.com/index/chatgpt/?c_correlation_id=90fe07956c9e4ac9a9e9e1518a678003&c_tenant_id=src_1kYsAcdpfzbZ8UlNLYht1RPg3m2) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p06"></a>

## 06 · Whisper

<img src="https://cdn.prod.website-files.com/6966c715bac2a445645cc57e/6966c715bac2a445645ccc0f_traditional-transcription-vs-ai-scribes.webp" alt="Whisper 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Traditional Medical Transcription vs. AI Scribes: Comparisons, Benefits, & More 2026](https://www.getfreed.ai/resources/traditional-medical-transcription-vs-ai-scribes)；原图及商标权利归原权利人。*

**背景与选择：** 音频转写要适应噪声、口音和多语，传统ASR需要针对语料训练；大规模弱监督训练希望提升跨场景泛化。

**成长故事：** 2022模型与代码公开，后API与更快速/多语言转写产品，开发者做字幕、会议与听写；人名、噪音和实时仍需验证。

**关键数据：** 2022论文训练约68万小时多语音频（研究口径）；并非每语言准确率。

**竞争对手与验证：** Google Speech-to-Text、Azure Speech、Deepgram、传统ASR；比同语料WER、专名、时延成本及数据合规。

**参阅资料：** [Introducing Whisper OpenAI](https://openai.com/index/whisper/?trk=article-ssr-frontend-pulse_little-text-block) · [Introducing Whisper OpenAI](https://openai.com/index/whisper/?_hsmi=227271652) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p07"></a>

## 07 · Codex 编程智能体

**场景引入（虚构示例）：** 一个函数生成得很漂亮，测试仍可能失败。编程代理必须读取仓库、改文件、跑测试，并把修改交给人审查。

![Codex 编程智能体｜代码会写，为什么还要会运行测试？](../product-visuals/52-openai-p07.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[Introducing Codex OpenAI](https://openai.com/index/introducing-codex/?video=1084810944)。 [放大图](../product-visuals/52-openai-p07.svg)。*


<img src="https://f005.backblazeb2.com/file/thejogroup/media/images/tools/codex_by_chatgpt_openai_com.png" alt="Codex 编程智能体 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Codex by ChatGPT - THEJO Ai](https://thejoai.com/ai-tools/codex-by-chatgpt/)；原图及商标权利归原权利人。*

**背景与选择：** 编程者从理解需求、打开仓库到运行测试反复切换；仅补全一行代码不足以完成跨文件变更。

**成长故事：** 2021 Codex模型支持代码任务，后GitHub Copilot早期应用；2025 Codex云端/本地代理工作流，2026模型、工具、验证与授权继续进化；必须区分建议与生产部署。

**关键数据：** 2021模型发布；2025产品版推出；无独立任务成功或收入证明，基准不可替代项目验收。

**竞争对手与验证：** Claude Code、GitHub Copilot、Cursor、传统工程；固定仓库缺陷，四周比测试、回归、审查、权限及成本。

**参阅资料：** [Introducing Codex OpenAI](https://openai.com/index/introducing-codex/?video=1084810944) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p08"></a>

## 08 · ChatGPT Enterprise

<img src="https://24pm.com/images/ia-generative/GPT/openai-entreprise.jpg" alt="ChatGPT Enterprise 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：ChatGPT entreprise: services, abonnement, tarifs, concurrents](https://24pm.com/gpt/1016-chatgpt-entreprise-services-abonnement-tarifs-concurrents)；原图及商标权利归原权利人。*

**背景与选择：** 企业不能把敏感材料随意放个人聊天，且需要身份管理、组织合同、权限与更可靠服务。

**成长故事：** 2023-08推出，组织管理、安全与大型上下文/数据分析；后工作区、连接器、治理与行业工具，客户需自己配置权限和审核。

**关键数据：** 2023发布；2026行业产品进展，Enterprise独立营收与每企业价格依合同。

**竞争对手与验证：** Claude Enterprise、Microsoft 365 Copilot、Gemini Workspace、自建模型；比权限、审计、实际采用、合规与每任务收益。

**参阅资料：** [Introducing ChatGPT Enterprise OpenAI](https://openai.com/index/introducing-chatgpt-enterprise/?trk=public_post_comment-text) · [Introducing ChatGPT Enterprise - ChatGPT - OpenAI Developer Community](https://community.openai.com/t/introducing-chatgpt-enterprise/335827) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p09"></a>

## 09 · ChatGPT Pro

<img src="https://www.watch.impress.co.jp/img/ipw/list/1645/401/o01.jpg" alt="ChatGPT Pro 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：OpenAI、月3万円の「ChatGPT Pro」 深く考える「o1」が無制限 - Impress Watch](https://www.watch.impress.co.jp/docs/news/1645401.html)；原图及商标权利归原权利人。*

**背景与选择：** 专业个人高频推理与研究任务需要更多资源和高级模型；统一月费相对按调用能简化预算，但重用户消耗须覆盖。

**成长故事：** 2024-12推出Pro，访问当时高级模型和推理模式；后模型、工具、限额及账户规则随期更新，不能把无限宣传当无任何限制。

**关键数据：** 2024首发美国月费200美元（历史，当前另查）；无独立利润。

**竞争对手与验证：** Claude Max、Gemini高级订阅、按量API；看月度有效任务、等待、模型选择、总花费及限额。

**参阅资料：** [Introducing ChatGPT Pro OpenAI](https://openai.com/index/introducing-chatgpt-pro/) · [How People Use ChatGPT](https://cdn.openai.com/pdf/a253471f-8260-40c6-a2cc-aa93fe9f142e/economic-research-chatgpt-usage-paper.pdf?trk=article-ssr-frontend-pulse_x-social-details_comments-action_comment-text#page=60) · [公司原章与参考资料](../cases/52-openai.md#参考资料)。

[返回产品导航](#产品导航)
