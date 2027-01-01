# 人工智能第一课：为什么 AI 能回答没见过的问题，却也会犯错？

[返回精选 50 家首页](../../README.md) · [英伟达](../../cases/51-nvidia.md) · [Google DeepMind](../../cases/54-deepmind.md) · [OpenAI](../../cases/52-openai.md) · [Anthropic](../../cases/53-anthropic.md)

![AI怎么学会回答，为什么还要验收？（新版场景图解）](visuals-v38/ai-101.jpg)

[原始详图](lesson-ai.svg) · [播放动图 GIF](visuals-v38/ai-101.gif)

## 从教一个简单的规则开始
假设你观察到小明每小时读 2 页：1 小时 2 页，2 小时 4 页，3 小时 6 页。这些是假设的训练样本。一个简单模型先猜每小时 1 页，比较样本后发现误差，继续调整规则，最终学到每小时 2 页。它就能对未见过的 4 小时预测 8 页。

这叫**训练**：依据样本及目标调整模型内部的参数。对新输入使用这些参数得到预测，叫**推理**。在真实世界，小明也许会累、休息、遇到难读的章节，所以预测需要新数据检验。

## 大语言模型又是什么？
许多大语言模型会把文字切成 token（文字的片段或编码单元），学习根据上下文预测后续单元；训练还可能包含其他目标和人类反馈。2017 年发表的 Transformer 架构是现代语言模型的重要基础。AI 能处理语言，但生成的答案不必然真实；检索来源、调用工具与人工复核仍重要。

## 谁让它成为产品？
英伟达 GPU 与 CUDA 支持大量并行计算；Google DeepMind 探索学习、搜索及科学预测；OpenAI 通过 ChatGPT 让公众直接体验语言模型；Anthropic 推进模型安全与连接工具的开放接口。各种研究者、公共科研、数据、云计算与电力同样是基础。

## 小实验：别只看 AI 答得像不像
老师要求 AI 总结一篇文章。你先列出 5 条必须准确的事实，再让 AI 总结，逐条回到原文找证据。一次评估发现 4 条正确、1 条错误，事实正确率是多少？你会直接提交作业吗？

**参考答案：** 4 ÷ 5 = 80%，不能把错误事实直接提交。还要看是否漏掉关键内容、是否按要求完成，并记录人工修正时间。这是小样本练习，不代表任何商业模型的真实准确率。

## 查证与继续阅读

- [Google 机器学习教程：梯度下降](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent)
- [Transformer 原论文](https://arxiv.org/abs/1706.03762)
- [OpenAI：ChatGPT](https://openai.com/index/chatgpt/)
- [Anthropic：MCP](https://www.anthropic.com/news/model-context-protocol)

**阅读口径：** 原创教学示意，不按实际尺度绘制；练习数字皆是假设。
