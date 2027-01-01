# AI与前沿工程｜从算力到科学与大众智能

[返回AI分类](https://zgpeace.github.io/business-empires/#selection-ai) · [完整91项排名](impact-ranking.md) · [Google原案例](../../cases/02-google.md) · [OpenAI原案例](../../cases/52-openai.md)

## 三家公司，三种不同的文明能力

| 层级 | 企业 | 核心能力 | 不能混为一谈 |
|---|---|---|---|
| 算力与软件基础 | 英伟达 NVIDIA | GPU、CUDA、AI训练与推理平台 | 不等于独家创造所有AI模型 |
| 科学智能 | Google DeepMind／Isomorphic Labs | AlphaGo、AlphaFold系列，计算与生物科学协作 | 结构预测不是药物临床效果 |
| 大众及企业生成式AI | OpenAI | ChatGPT、GPT系列、API、Codex | 生成结果不保证正确；长期效应未验证 |

这三层相互促进。Google的广告、搜索和云仍在原企业档案；首页只在AI主类展示一次。OpenAI作为另一个前沿专题例外，73分及并列第83名不变。

<a name="google-deepmind"></a>

## Google DeepMind｜从围棋走向生命分子

![AlphaFold 3分子相互作用的计算科学场景](ai-frontier/google-alphafold3.jpg)

*原创科学场景示意（2024年）。分子画面并非具体实测结构、真实AlphaFold 3输出或历史照片。*

### 背景：为什么研究蛋白质结构？

DNA提供编码信息，蛋白质像人体的分子机器。一个蛋白质的氨基酸排列像文字顺序，实际折叠成的三维形状影响它怎样发挥功能。实验方法如X射线晶体学、冷冻电镜等非常重要，但研究单个目标可能需要昂贵设备、专业技能和较长周期。如何用计算预测这些结构、减少盲目试验，是一个长期科学问题。并非所有蛋白质问题都可仅靠静态结构解决。

### 发展时间轴与关键选择

| 时间 | 技术事件 | 商业文明含义 |
|---|---|---|
| 2016 | AlphaGo在首尔挑战赛中以4比1战胜李世石 | 展示深度神经网络与搜索等方法可以在复杂决策中工作 |
| 2018 | 初版AlphaFold在CASP13结构预测竞赛中领先 | 把AI投入真正的科学难题，而不只做游戏演示 |
| 2020 | AlphaFold 2在CASP14取得结构预测突破 | 从蛋白质序列预测其三维结构，支持科研 |
| 2024-05-08 | Google DeepMind与Isomorphic Labs共同发布AlphaFold 3，论文发表于Nature | 扩展到蛋白质、DNA、RNA、小分子、离子等复合物的联合结构预测 |
| 2024-10-09 | Demis Hassabis和John Jumper共同获得诺贝尔化学奖的一半，另一半授予David Baker | 奖项表彰蛋白质结构预测和计算蛋白质设计的突破，并非仅授予AlphaFold 3 |

### AlphaFold 3到底改变了什么？

- **过去：** 研究者必须通过实验获得分子结构，或针对不同分子类型使用不同计算工具。
- **AlphaFold 2：** 在已知序列、训练数据和方法基础上，预测蛋白质可能的三维结构。
- **AlphaFold 3：** 在同一个模型框架中预测多种生物分子形成的复合物结构，研究者可借此提出更有针对性的假设。
- **价值链：** 蛋白质靶点与配体假设 → 计算预测/筛选 → 实验测定和验证 → 优化 → 体内研究、安全性及临床试验。AI可以辅助若干步骤，不能跳过实验。

### 证据与竞争

同行评审论文：[Abramson等，Accurate structure prediction of biomolecular interactions with AlphaFold 3，Nature 630 (2024), 493–500](https://doi.org/10.1038/s41586-024-07487-w)。[Google DeepMind与Isomorphic Labs发布公告](https://blog.google/innovation-and-ai/products/google-deepmind-isomorphic-alphafold-3-ai-model/)；[DeepMind AlphaFold历史](https://deepmind.google/science/alphafold/)；[诺贝尔奖官方公告](https://www.nobelprize.org/prizes/chemistry/2024/press-release/)；[AlphaGo](https://deepmind.google/research/alphago/)。

竞争与协作来自实验结构生物学、公开蛋白质结构数据库、Rosetta等计算方法及其他研究团队。AlphaFold 3预测的结构是科研线索，不保证具体药物有效、安全或最终获批。数据覆盖、构象变化、配体适用性和不确定性仍需检查。Google不是唯一推动科学AI的企业，也没有因未来药物潜力提高已有91分。

[原搜索引擎经典故事](deep/classic-stories.md#classic-02-google) · [Google产品成长史](../../products/02-google.md) · [原企业经营档案](current-business.md#current-02-google) · [员工文化](../../culture/02-google.md) · [薪酬与晋升](../../compensation/02-google.md) · [六维评分](impact-ranking.md#impact-02-google)

<a name="openai"></a>

## OpenAI｜ChatGPT如何让大众直接使用生成式AI

![ChatGPT公众使用场景，原创历史复原](deep/scene-images/52-openai-scene.jpg)

*原创历史场景复原，非发布会或产品实拍。*

### 背景：研究成果为什么需要产品化？

大型语言模型可以根据上下文生成文字和代码，但只有研究论文或复杂接口，普通人仍难以使用。OpenAI将对话模型、产品界面、人类反馈与快速迭代结合，降低首次使用门槛。2022年11月30日ChatGPT以研究预览推出，用户可以在自然语言对话中尝试写作、学习、代码与知识问答。这不意味着OpenAI独自发明了生成式AI。

### 从模型到产品和商业生态

| 时间 | 决策与产品 | 影响 |
|---|---|---|
| 2020 | 通过API提供语言模型能力 | 开发者不必从头训练大型模型 |
| 2022-11-30 | ChatGPT研究预览 | 普通用户可用对话界面尝试模型，反馈暴露错误与不足 |
| 2023 | GPT-4等模型、订阅及API服务发展 | 从免费试验到面向个人、开发者与企业的商业产品 |
| 后续 | 模型、工具调用、编程产品与工作流扩展 | 生成式AI从单点问答进入更复杂的任务，但需验证产出 |

- **ChatGPT：** 面向用户的交互式产品。
- **GPT系列与API：** 底层模型和开发者接口，允许其他公司在自己的产品中接入AI。
- **Codex：** 面向软件开发的编程工具。生成代码之后仍需运行测试与安全审查。

### 商业文明影响与不确定性

生成式AI有望减少某些重复性的文字加工、编程和信息整理工作，并改变人机交互方式。能否提高长期生产率、如何影响就业、教育、版权、隐私、能耗与公平获取，不能凭热度断言。Google、Anthropic、开源研究社区及其他企业参与竞争；Transformer、GPU、科学与工程共同构成基础。产品输出存在幻觉、偏差及不可靠性，必须让验证、人工判断、安全治理跟上。

[ChatGPT初次发布](https://openai.com/index/chatgpt/) · [OpenAI API发布](https://openai.com/index/openai-api/) · [GPT-4论文及发布](https://openai.com/index/gpt-4-research/) · [原经典故事](deep/classic-stories.md#classic-52-openai) · [核心产品成长史](../../products/52-openai.md) · [经营资料](current-business.md#current-52-openai) · [员工文化](../../culture/52-openai.md) · [薪酬与晋升](../../compensation/52-openai.md) · [六维评分及反例](impact-ranking.md#impact-52-openai)

**选题说明：** OpenAI依照编辑要求作为前沿专题纳入首页，当前已实现影响评分仍为73，排名并列83。82分评分线和其他对象分数不变。它的选题价值与未来真实影响不能混用。
