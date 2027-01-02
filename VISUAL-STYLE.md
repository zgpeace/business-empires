# 图解商业帝国 · 统一视觉规范

从同一套视觉语言读懂商业：图不是装饰，而是用来回答一个问题的证据。版式参考现代 Apple 产品文档的留白与层级，属于本项目的独立设计，不复制任何专有页面。

## 读图示例

![全球成年人金融账户拥有率：2011年51%，2021年74%，2024年79%](history/civilization/origins-images/money-inclusion.jpg)

一个主题、一个主要数字、一组可直接比较的柱形。颜色只用来突出最新观察；保留零起点、年份、单位、资料出处，以及仍约有21%成年人没有账户的事实。

![一笔钱怎样流动：现金、存款转账及贷款资产负债表](history/civilization/origins-images/money-mechanism.jpg)

流程图先说明关系，再解释机制：现金支付、存款转账和贷款创造存款不混为一谈。

## 规则

| 元素 | 规范 |
|---|---|
| 画布 | 冷白或浅灰（#f5f5f7），白色内容卡，不用仿纸色、厚重页脚或装饰纹理 |
| 文字 | 深灰 #1d1d1f 为主，二级说明 #6e6e73；优先系统无衬线字体，中文回退 Noto Sans CJK SC |
| 强调 | #0066cc 作为主强调；红、绿和其它色阶按风险、收益或数据类别使用，不能只靠颜色传达含义 |
| 统计图 | 尽量直接标注数字、时间与口径。柱形从零起步；不同单位独立成图，不能把变化机械相加 |
| 时间轴 | 清晰的年份、事实和含义，统一蓝色标记；时间先后不自动证明因果 |
| 流程/关系 | 留白、细线与箭头，保留节点和关系；分支、反馈和依赖不应画成虚假的单线流程 |
| 来源 | 不删来源、局限、反例、证据日期或原始单位；不能用生成图冒充真实数据 |
| 照片与场景 | 原始档案照片、公司标识、历史艺术复原和真实产品图不改颜色、不套滤镜；图源继续见 [credits.md](credits.md) |
| 动图 | 以可读静态图为默认，按需播放；动效只表现信号、流程或观察顺序 |

## 本次系统更新

- 1,691 张已有 SVG（878 张产品图、308 张企业与数据图、236 张时间轴、226 张文明专题图、19 张产业对比、18 张商业模型、1 张工业历史时间轴、5 张 AI 企业机制图）：统一色彩、字形与旧模板的深色横幅/结论卡。逐张验证文本、原始坐标、路径、链接与数据不变。
- 45 张图文组合海报与 12 张教学 GIF 重新生成，沿用原场景图片和故事数据。
- 5 张序章图解重新组织版式：账户拥有率、战争贸易、货币机制、货币演化、文明断裂与重建。新增 SVG 编辑母版，原 JPEG 路径不变。
- GitHub Pages 的 Mermaid 派生图也使用同一套配色与字体。全书精选、推荐、评分、数据时间和出处不因视觉改版而变化。

历史旧图的网格与节点位置以原始语义为准，并未宣称每一张都做了人工重构。页面和可下载源图采用同一色彩系统，打开大图更适合小屏幕阅读。

## 可复现生成

在仓库根目录执行：

```bash
# 统一已有矢量图（可重复运行，已处理文件不会再变动）
python scripts/apple_diagrams.py --write

python scripts/atlas.py  # 时间轴生成器也直接沿用统一视觉规范

# 生成新的序章母版与兼容 JPEG；需 Inkscape 与 ImageMagick
python scripts/generate_apple_charts.py

# 使用原有历史场景与清单重新生成 45 张图文海报及 12 张 GIF
python scripts/generate_visuals_v38.py --jobs 3
python scripts/generate_visuals_v39.py --jobs 3
```

[金融账户母版](history/civilization/origins-images/money-inclusion.svg) · [贸易证据母版](history/civilization/origins-images/war-trade-evidence.svg) · [货币机制母版](history/civilization/origins-images/money-mechanism.svg) · [货币演化母版](history/civilization/origins-images/money-evolution.svg) · [文明重建母版](history/civilization/origins-images/civilization-resilience.svg)

带历史场景的母版依赖同目录原始图像，使用脚本本地导出；阅读时建议使用已生成的 JPEG。更多图解见 [视觉图谱](VISUAL-ATLAS.md) · [全书精选](README.md)。

## 经典阅读版图解

[五篇20个故事的路线图](history/civilization/book/figures/overview.svg) 与各章独立机制图采用同一色彩系统，按具体设备、材料、信息或交易结构绘制，辅以来源明确的历史档案或标注的艺术复原。箭头只表达本图机制，不代表公司间精确财务流、时间或独立贡献归属。阅读版用 `python scripts/generate_book_edition.py` 生成，不改变原有63家精选排序。详见[经典阅读版](BOOK.md)。

### 第二轮精修（V4.9）

五张篇末大图可见[经典阅读版](BOOK.md)，分别使用能源流程对照、可比的生产时间条形图、历史里程碑并行时间线、依赖层级、健康能力里程碑与对数坐标。只比较有同一口径的量；明确历史值、计划、实验结果与不同技术含义。IBM与因美纳新插画明确为AI辅助艺术复原。生成器 `python scripts/generate_book_edition.py` 调用 `scripts/generate_book_spreads.py`，所有矢量图与篇末文章可离线重建。
