# 谷歌｜搜索引擎怎样给网页排座次？

[目录](../README.md) · [大纲](../outline.md) · [视频索引](../videos.md)

![发现网页，沿着页面中的链接爬取，建立索引，记录文字、主题与链接，匹配并排序，结合查询相关性与质量信号](../images/google.png)

## 两个都写着“咖啡”的网页

你搜“咖啡怎么烘”。一页来自咖啡协会，另一页来自刚开的咖啡馆。两页都反复出现“咖啡”和“烘焙”。如果只数关键词，店主多写几遍就可能赢。谷歌早期的研究者把注意力放到了网页之间的关系上。

## 链接能告诉我们什么

布林和佩奇在早期论文里借用了学术引用的思路。网页甲链接到网页乙，甲就给乙提供了一条关于网页重要性的线索。PageRank 还会考虑甲自身的重要性，以及甲指向多少其他页面。一个受到广泛引用、只推荐少数资料的网站，可能给目标页带来更大的权重。

### 一个简化的链接网络

下面的箭头代表网页之间的引用。甲把读者引向乙，丙也推荐乙。乙又指向两份资料。

```mermaid
flowchart LR
    A["甲 · 咖啡协会"] --> B["乙 · 烘焙教程"]
    C["丙 · 咖啡馆"] --> B
    B --> D["丁 · 温度记录"]
    B --> E["戊 · 器材说明"]
```

如果乙只推荐丁一篇资料，丁从这条链接获得的权重就会改变。实际排序还要结合搜索词。

<img src="../photos/google.jpg" alt="2003 年的谷歌联合创始人拉里·佩奇和谢尔盖·布林" width="700">

*2003 年的谷歌联合创始人拉里·佩奇和谢尔盖·布林。* Ehud Kenan · [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Google_page_brin.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)

## 搜索框背后的准备工作

搜索时，谷歌先查询事先建立的索引，再根据这次提问挑选结果。回到咖啡馆的例子，搜“附近几点开门”时，店铺地址和营业时间可能比协会的权威性更有用。网页的重要性和它能否回答眼前的问题，是两个维度。

## 影像与资料

**[Google 官方五分钟搜索课 · YouTube](https://www.youtube.com/watch?v=0eKVizvYSUQ)**

看清抓取、建索引和排序分别发生在哪一步。

### 参考资料

- [布林与佩奇的搜索引擎论文](https://web.stanford.edu/class/archive/cs/cs240/cs240.1036/readings/google.pdf#page=4)
- [Google 搜索如何组织信息](https://www.google.com/intl/en_us/search/howsearchworks/how-search-works/organizing-information/)

---

上一篇 · [亚马逊](01-amazon.md)　｜　下一篇 · [苹果](03-apple.md)　｜　[回到目录](../README.md)
