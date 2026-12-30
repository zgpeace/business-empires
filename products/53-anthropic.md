# Anthropic｜逐项产品故事

[全书目录](../README.md) · [产品总索引](README.md) · [产品图解阅读室](../product-visuals/README.md) · [公司案例与路线图](../cases/53-anthropic.md)

本页独立拆解 **7 项** 代表产品、业务、渠道或研究系统；不将收购标的、失败项目与自主研发混为一谈。资料核对截至 **2026-12-30**，各数据以实际可查年份为准。

**公司层面最近核实节点：** [2026-12-21 Claude 产品与企业任务方向](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)（2026-12-30 核对）。公司最新消息并不等于每个产品在该日都有新数据。

产品的选择与竞争分析为基于公开史实的复盘，涉及因果的部分是可检验判断；未披露的单项营收、利润或份额不估造，改用首发日期、已公布规格、使用量或可核实的经营证据。历史对手与现今替代方案分开看。SMART 验收应在相同业务条件下设定基线、可达目标与停损条件：软件／云先做四周试点；消费、实体及物流以一个完整销售或交付周期复核；科研按相同基准与独立复验，均不是历史内部 KPI。


**本篇图解入口：** [Claude Code](#p05) · [MCP 开放协议](#p06)。先读产品决策图与场景，再读正式产品图片、背景、完整成长史和竞争验证。

## 产品导航

1. [Claude 模型](#p01)
2. [Claude API](#p02)
3. [Claude.ai](#p03)
4. [Artifacts](#p04)
5. [Claude Code](#p05)
6. [MCP 开放协议](#p06)
7. [Claude for Enterprise](#p07)

<a name="p01"></a>

## 01 · Claude 模型

<img src="https://gihyo.jp/assets/images/ICON/2025/2515_claude-4.png" alt="Claude 模型 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：B! software Anthropic、Claude Opus 4とClaude Sonnet 4をリリース ——Claude Codeと新しい4つのAPIも一般提供開始 gi](https://b.hatena.ne.jp/entry/s/gihyo.jp/article/2025/05/claude-4)；原图及商标权利归原权利人。*

**背景与选择：** 通用模型能力增强同时暴露不可靠、遵循恶意提示等问题；Anthropic以可控性和书面原则研究构建差异。

**成长故事：** 2021创立，2022 Constitutional AI，2023 Claude，2024 Claude 3系列，后推理/多模态、工具与Claude 4等；2026-12宣布Opus5.6、Sonnet5.6，实际任务仍需独立评测。

**关键数据：** 2023首发；2026-12-21新模型公告，厂商能力描述非独立商业数据。

**竞争对手与验证：** OpenAI GPT、Gemini、Qwen等；比复杂文档、编码、拒绝误差、每任务费用和权限。

**参阅资料：** [2026-12-21 Claude 产品与企业任务方向](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [Claude 与 Artifacts 发布说明](https://www.anthropic.com/news/claude-3-5-sonnet) · [公司原章与参考资料](../cases/53-anthropic.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p02"></a>

## 02 · Claude API

<img src="https://miro.medium.com/v2/resize%3Afit%3A1400/1%2AAi0TuI8yYw4QpIUPNt7h4w.jpeg" alt="Claude API 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：What is Claude 3 and Why Did Amazon Invest Billions Into the Company Behind It? by Giancar](https://gcmori.medium.com/what-is-claude-3-and-why-did-amazon-invest-billions-into-the-company-behind-it-8a2e9474e8f7)；原图及商标权利归原权利人。*

**背景与选择：** 企业开发者要将模型嵌进已有工作流，而不是在聊天界面复制；API提供身份、消息、工具和计费。

**成长故事：** 2023 API与合作伙伴，后 Messages API、Tool Use、批处理、缓存及多供应渠道（Bedrock等）；新模型更换要回归测试。

**关键数据：** 2023首发；按输入/输出/缓存等计费，价格依型号时间；未单列API收入。

**竞争对手与验证：** OpenAI API、Gemini、Bedrock多模型或自建；比较真实任务质量、稳态时延、权限和总成本。

**参阅资料：** [Introducing Claude \ Anthropic](https://www.anthropic.com/news/introducing-claude?os=___) · [2026-12-21 Claude 产品与企业任务方向](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [公司原章与参考资料](../cases/53-anthropic.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p03"></a>

## 03 · Claude.ai

<img src="https://f.hellowork.com/blogdumoderateur/2024/10/claude-anthropic-application-desktop-mac-windows.jpg" alt="Claude.ai 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Claude lance une application sur Mac et Windows : comment la télécharger](https://www.blogdumoderateur.com/claude-lance-application-mac-windows/)；原图及商标权利归原权利人。*

**背景与选择：** 不写代码的用户需要直接阅读、撰写与对话；聊天界面让模型能力可被日常场景验证。

**成长故事：** 2023公开Claude.ai，后会员、移动端、Projects、文件与连接器、研究功能；2026模型迭代，免费/付费功能依方案。

**关键数据：** 2023公开；用户数、续费及产品收入未获得独立核实。

**竞争对手与验证：** ChatGPT、Gemini、Copilot；比文档准确、引用、交互、隐私与复购。

**参阅资料：** [Introducing Claude \ Anthropic](https://www.anthropic.com/news/introducing-claude?ftag=MSFd61514f) · [Introducing Claude \ Anthropic](https://www.anthropic.com/news/introducing-claude?os=vbkn42___) · [公司原章与参考资料](../cases/53-anthropic.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p04"></a>

## 04 · Artifacts

<img src="https://framerusercontent.com/images/zADA2b72oOjLuWUTlaJgz7qrbM.png?height=1716&amp;width=2152" alt="Artifacts 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Claude 升級Artifacts 功能｜簡單一個指令生成 APP +嵌入 AI 能力⎥DotAI 最新 AI 攻略及資訊](https://dotai.hk/blog/claude-artifacts-20250626)；原图及商标权利归原权利人。*

**背景与选择：** 聊天输出混在对话里，用户修改代码、网页或文档需要可编辑的旁侧工作区；输出应是能检视的产品。

**成长故事：** 2024随Claude3.5 Sonnet推出预览、后广泛可用，支持代码/交互图形等产物；分享、复用与安全沙箱逐步扩。

**关键数据：** 2024发布；产物创建数量不等于完成有效业务。

**竞争对手与验证：** ChatGPT Canvas、Replit、Notion等；比验收输出、可编辑、分享权限、返工。

**参阅资料：** [How we built Artifacts with Claude - YouTube](https://www.youtube.com/watch?v=vUdNaAAc4FY) · [Claude 与 Artifacts 发布说明](https://www.anthropic.com/news/claude-3-5-sonnet) · [公司原章与参考资料](../cases/53-anthropic.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p05"></a>

## 05 · Claude Code

**场景引入（虚构示例）：** 要修项目错误，聊天框里一段代码不够；助手需了解目录、执行命令、验证改动，仍需用户控制权限。

![Claude Code｜为什么把AI助手放到终端里？](../product-visuals/53-anthropic-p05.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[Introducing Claude Code - YouTube](https://www.youtube.com/watch?v=AJpK3YTTKZ4)。 [放大图](../product-visuals/53-anthropic-p05.svg)。*


<img src="https://cdn.aiwith.me/s2/screenshot_anthropic-com-claude-code.webp" alt="Claude Code 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：Claude Code: Erleben Sie das Programmieren mit der Geschwindigkeit Ihrer Gedanken mit Clau](https://aiwith.me/de/tools/anthropic-com-claude-code/)；原图及商标权利归原权利人。*

**背景与选择：** 软件工程真实缺陷横跨文件，工具需读取仓库、编辑、运行测试并让代码审查可追溯；模型智能本身不够。

**成长故事：** 2025-02研究预览，后正式推出CLI、IDE/CI及连接器、Agent工具；2026模型持续迭代，避免授权无边界和盲信测试。

**关键数据：** 2025预览；不以基准通过率承诺每仓库实际可靠。

**竞争对手与验证：** Codex、Cursor、GitHub Copilot、手工开发；比通过真实测试、回归、审查、越权和任务成本。

**参阅资料：** [Introducing Claude Code - YouTube](https://www.youtube.com/watch?v=AJpK3YTTKZ4) · [Claude 3.7 Sonnet and Claude Code \ Anthropic](https://www.anthropic.com/research/claude-3-7-sonnet) · [公司原章与参考资料](../cases/53-anthropic.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p06"></a>

## 06 · MCP 开放协议

**场景引入（虚构示例）：** 三个AI客户端连接同三个数据源，如果接口各不相同就要反复集成。标准协议试图让双方共用接口。

![MCP 开放协议｜每个AI都写一遍连接器，值不值？](../product-visuals/53-anthropic-p06.svg)

*原创产品决策与成长图：比较的是两种解决方式，并非断言旧方式被取代。历史节点和数据见下文；起点资料：[Introducing the Model Context Protocol \ Anthropic](https://www.anthropic.com/news/model-context-protocol?via=Top10SM)。 [放大图](../product-visuals/53-anthropic-p06.svg)。*


<img src="https://developer.qcloudimg.com/http-save/yehe-7271764/7fa24b0e3d1e12142b91bbbeac83457f.png" alt="MCP 开放协议 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：MCP协议爆火揭秘-腾讯云开发者社区-腾讯云](https://cloud.tencent.com/developer/article/2662634)；原图及商标权利归原权利人。*

**背景与选择：** 每个模型与数据源都要写一次自定义连接，N×M集成成本阻碍工具生态；标准接口可让一次服务给多个客户端使用。

**成长故事：** 2024-11提出Model Context Protocol，client/server与资源、工具等，生态逐步采用；身份认证、能力协商和防提示注入持续完善。

**关键数据：** 2024-11发布；协议开源，服务器数/下载不等于Anthropic收入。

![三套客户端连接三种工具，接口要写几遍？（假设演算）](../product-visuals/mcp-connector-count.svg)

*假设演算。以 C 表示客户端、T 表示工具服务；假定全互联，点对点 3×3=9 个适配，共用协议理想情况下 3+3=6 端点。右图中间的协议符号只表示共用接口规范，不是中心化代理服务器。真实 MCP 仍需能力协商、授权、不同服务的语义和安全治理；不能承诺工程量按此比例减少。 [放大图](../product-visuals/mcp-connector-count.svg)。*

**竞争对手与验证：** 各厂商函数调用、OpenAPI、自定义插件、其他Agent协议；比互操作、权限、语义兼容、安全与维护。

**参阅资料：** [Introducing the Model Context Protocol \ Anthropic](https://www.anthropic.com/news/model-context-protocol?via=Top10SM) · [Introducing the Model Context Protocol \ Anthropic](https://www.anthropic.com/news/model-context-protocol?referral=LP_Switch_and_Save_50_Promo) · [公司原章与参考资料](../cases/53-anthropic.md#参考资料)。

[返回产品导航](#产品导航)

<a name="p07"></a>

## 07 · Claude for Enterprise

<img src="https://assets.seobotai.com/aiapps.com/68ad05805d4c81d67496663a/b14e210ddabeb9b733f8ea9393d86a35.jpg" alt="Claude for Enterprise 产品／服务的视觉参考" width="460">

*产品／服务视觉参考（展示版本、实物型号或界面可能晚于首发；亦可能为历史广告、工作现场或服务场景）。[图片出处：AIapps – #1 AI Tools Directory 1,900+ Free & Paid Apps 2026](https://www.aiapps.com/blog/10-agentic-ai-tools-transforming-work-in-september-2025/)；原图及商标权利归原权利人。*

**背景与选择：** 公司要把长文档和代码助手用于组织却面临身份、审计、数据边界与采购；个人账户无法满足全组织管理。

**成长故事：** 2024企业版发布，工作区、SSO及管理、GitHub等企业协作能力逐步扩；2025/26与代码/模型产品联动，逐级验证。

**关键数据：** 2024-09推出；合同级价格和独立利润未披露。

**竞争对手与验证：** ChatGPT Enterprise、Microsoft Copilot、Gemini、私有部署；按权限与人工返工和有效产出验收。

**参阅资料：** [Claude for Enterprise Claude by Anthropic](https://claude.com/blog/claude-for-enterprise?_bhlid=982be183d41253e4284896d9fa129ae1622bd0a9) · [Claude for Enterprise Claude by Anthropic](https://claude.com/resources/articles/claude-for-enterprise?continueFlag=678947c2f28c240c180ac0d1acd5f0ed) · [公司原章与参考资料](../cases/53-anthropic.md#参考资料)。

[返回产品导航](#产品导航)
