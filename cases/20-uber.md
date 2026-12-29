# Uber｜下雨时叫车，为什么价格会变？

[目录](../README.md) · [大纲](../outline.md) · [视频索引](../videos.md)

![需求突然增加，同一区域里叫车的人变多，价格上升，一部分人等待，司机看到热区，供需重新匹配，可用车辆增加或需求回落](../images/uber.png)

## 同一个路口，两种价格

下午三点，路口有好几辆空车。半小时后下起大雨，商场里的人同时打开打车软件。即使再派一辆车过来，仍然会有人等。此时，平台得决定谁先上车，以及怎样让更多司机愿意过来。

## 价格同时影响两群人

Uber 介绍的动态定价机制会向司机展示繁忙区域和加价信息。乘客看到价格后，有人接受，有人等雨停。附近的司机也可能改变路线。两种反应都能缓解供需差距，但需要观察各自发生得有多快。

```mermaid
flowchart TD
    A["局部叫车需求突然增加"] --> B["车费上升"]
    B --> C["部分乘客选择等待"]
    B --> D["附近司机看到繁忙区域"]
    C --> E["即时需求可能下降"]
    D --> F["可用车辆可能增加"]
    E --> G["供需差距缩小"]
    F --> G
```

<img src="../photos/uber.jpg" alt="哥伦比亚波哥大的一次 Uber 行程" width="250">

*哥伦比亚波哥大的一次 Uber 行程。* Alexander Torrenegra · [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Uber_ride_Bogota_%2810277864666%29.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)

## 价格变了，距离还在

假设附近有十辆车，三十个人同时叫车。加价后，十个人决定等一等，仍然有二十个人需要车。即便有司机愿意从别处赶来，也要花时间。评价这套安排，除了看等车时长，还要看有多少人因为价格放弃了行程。

## 影像与资料

**[Uber 研究人员讲司机与乘客的匹配 · YouTube](https://www.youtube.com/watch?v=GyPq2joHZv4)**

听研究者解释等待时间，想想给你派最近的车是否总能让所有人等得更短。

### 参考资料

- [Uber 的动态定价说明](https://www.uber.com/us/en/marketplace/pricing/surge-pricing/)

---

上一篇 · [Y Combinator](19-yc.md)　｜　下一篇 · [PayPal](21-paypal.md)　｜　[回到目录](../README.md)
