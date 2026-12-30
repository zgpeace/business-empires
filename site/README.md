# 交互式图解阅读版

网页把全书的企业故事、产品成长史、图解、时间轴、比较专题、商业模型、员工文化与数据连接起来。它不是独立维护的第二份内容：每次构建都从本仓库的 Markdown、SVG 和 CSV 读取，保留原始资料入口以及数据口径。

## 本地运行

安装 Python 3.10+、Pandoc、Graphviz（dot）及 Noto Sans CJK 中文字体。Node.js 用于前端语法检查。

```bash
python3 scripts/build_site.py
python3 scripts/check_site.py
node --check site/app.js
node --check site/article.js
python3 -m http.server 8000 --directory _site
```

打开 http://localhost:8000/。页面不依赖 API、外部字体或账号。沿用 zgpeace 首页的灰白与蓝色视觉规范，并通过同域本地偏好共享深浅模式。第三方产品图与标志仍遵循原始档案的来源标注，若外链不可用可以查看正文的原始证据；原创图解作为本地资产直接展示；原文的基础 Mermaid 流程图在构建时转换为可放大的静态图片，同时保留源码。阅读标记与 SMART 工作表仅保存在当前浏览器，工作表可导出 Markdown。

## GitHub Pages

在仓库 Settings → Pages 将 Source 设为 GitHub Actions。随后在 Actions 中执行 **Build and publish visual edition**。工作流会先严格校验网页，再部署至 Pages。即使尚未启用 Pages，构建成功也可下载名为 business-empires-website 的完整静态网页 artifact。

部署成功后访问：https://zgpeace.github.io/business-empires/

## 编辑约定

- 文章、产品、文化和薪酬仍在原目录维护；不要在生成的 _site 中修改正文。
- 企业图鉴、产品索引、图解与数据表由构建程序生成，更新源数据即可保持一致。
- 薪酬图表仅比较同口径、同币种的样本；缺失值保留为空，数据来源和限制始终可查。
- 发布前运行严格校验；GitHub Actions 还会用 Chromium 检查搜索、筛选、放大、时间轴、数据表、手机布局及工作表导出。--partial 仅用于不完整的本地预览，不用于线上构建。
