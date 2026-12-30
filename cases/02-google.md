# 谷歌｜雅虎为什么把搜索框交给了日后的对手？

[目录](../README.md) · [大纲](../outline.md) · [视频索引](../videos.md) · [拳头产品与竞争对手](#拳头产品与竞争对手) · [先读图](#图解开场) · [公司档案](#公司档案) · [公司图鉴](../companies/README.md) · [重量级产品成长史](#重量级产品成长史) · [逐项产品故事](../products/02-google.md) · [文化与员工发展](#企业文化商业地位与员工发展) · [云计算对照](../comparisons/01-cloud.md) · [AI 模型与工作流对照](../comparisons/02-ai.md) · [商业飞轮](../frameworks/01-flywheel.md) · [护城河](../frameworks/03-moat.md)

## 图解开场

![搜索为何能养活免费服务？——普通用户不必先为每次搜索付款。](../visuals/02-google.svg)

- **读图重点：** 普通用户不必先为每次搜索付款。
- **带着问题读故事：** 广告不能让搜索质量下降。

*原创机制示意图。箭头表示本图讨论的关系或选择，不代表已量化的因果。 [资料：谷歌搜索原理](https://www.google.com/intl/en_us/search/howsearchworks/how-search-works/organizing-information/) · [放大图](../visuals/02-google.svg) · [图解阅读索引](../visuals/README.md)。*

## 案例正文

2000 年 6 月 26 日，雅虎和一家创办还不到两年的公司[一起宣布了一件事](https://googlepress.blogspot.com/2000/06/yahoo-selects-google-as-its-default.html)。以后，你在雅虎找网页，替你把结果排好队的，默认是这家叫 Google 的公司。

今天看这条消息，有点像一家百货公司把问讯处租给了隔壁刚开张的小店。每天来问东西在哪儿的人，小店先见了一遍。可你得替当时的雅虎想一想。有人来收邮件，有人看行情，有人读新闻。这么多柜台都要照看，有人愿意接下最费机器的找网页的活儿，还能做得更好，为什么不试试？

更有意思的是，同一天，谷歌还发了[另一份公告](https://googlepress.blogspot.com/2000/06/google-launches-worlds-largest-search.html)。它的索引覆盖了十亿多个网址。其中能按全文检索的约有五亿六千万页，其余还有一批仅凭别的网页指向它们的链接就能发现的地址。两份公告搁在一起，你就看清了这笔交换。**雅虎手里有一大群每天来问问题的人，谷歌手里有一门把冷门答案也找出来的手艺。**

假如两家就这么一直合作下去，谷歌很可能成为一家出色的后台供应商。后来怎么变成我们先打开谷歌，再决定去哪儿呢？咱们先回斯坦福，找两个连自己的机器账单都还没着落的学生。

## 01　Google 搜索，怎样让陌生人替网页写介绍

假设你在一家琴行当学徒。店里来了一架旧钢琴，几个琴键按下去不肯弹回来。雅虎早期的人工目录像图书馆的分类卡，顺着音乐、乐器、钢琴一层层找，很适合带你认识这个行当。可你想找的也许只是某位老师傅在个人主页上写的三行修理笔记。

换用 AltaVista 这样的全文搜索引擎，你可以直接查词。新的麻烦来了。琴行的促销页把“钢琴维修”写上二十遍，老师傅的笔记却只写了一句“遇上潮天，先别忙着换零件”。谁能替他告诉搜索引擎，这几行字值得看？

拉里·佩奇和谢尔盖·布林在斯坦福做研究时，遇到过一种熟悉的指路办法。论文题目起得不好，同行照样能在参考文献里推荐它。网页上也有这种推荐，而且常常附带一句话。假设几位同行都写了“琴键回弹故障的处理办法”，点过去恰好是那三行笔记。老师傅没写进标题的字，别人替他写了。

这儿有两件常被合在一起讲的事。[两人的论文](https://web.stanford.edu/class/archive/cs/cs240/cs240.1036/readings/google.pdf#page=4)把它们分开了。链接上的文字，帮忙解释目标页讲什么。PageRank 则看哪些网页指向它、那些网页本身有多重要、还把推荐分给了多少地方。光靠其中一项，都不能保证你修得好这架琴。

![发现网页，沿着页面中的链接爬取，建立索引，记录文字、主题与链接，匹配并排序，结合查询相关性与质量信号](../images/google.png)

```mermaid
flowchart LR
 A["钢琴技师协会"] --> B["维修手册"]
 C["琴行"] --> B
 B --> D["老师傅的笔记"]
 B --> E["零件目录"]
 F["同行的维修日志"] -->|"琴键回弹故障"| D
```

你看，从维修手册出发，笔记和目录各得一条链接。现在多了那篇日志，笔记又多了一位推荐者，连推荐的理由都有了。实际搜索还得看你输的词。要是你搜的是“琴行几点开门”，网页上的地址和营业时间又比老师傅的手艺重要。

1996 年的研究项目 BackRub，到了 1998 年有了自己的公司。1999 年，红杉和凯鹏华盈领投了[一轮 2,500 万美元的融资](https://googlepress.blogspot.com/1999/06/google-receives-25-million-in-equity.html)。买机器有了着落，可再多的钱也买不来十亿个网页的作者替它重新写标题。先让少数挑剔的搜索者愿意再用一次，再把这项本领卖给已经有访客的网站，谷歌就不用等到自己也办齐新闻、邮箱和财经频道，才有机会接大批查询。

<img src="../photos/google.jpg" alt="2003 年的谷歌联合创始人拉里·佩奇和谢尔盖·布林" width="700">

*2003 年的谷歌联合创始人拉里·佩奇和谢尔盖·布林。* Ehud Kenan · [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Google_page_brin.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)

## 02　AdWords，调琴师买得起的那几分钟

学徒学会了修琴，过几年自己开店。现在请你替他花第一笔广告费。他买不起大门户的首页横幅，况且十万个人经过，也没几家今天正好坏了一架琴。要是只在有人搜“附近上门修琴”的那几秒钟露个面呢？

这个主意早就有人做。GoTo.com，后来叫 Overture，已经让广告主竞价争取搜索流量。谷歌得同时解两道题。怎么让一个小店主不用见销售员就能登广告，又怎么防止财大气粗的外行把好位置全买走？

2000 年推出的 AdWords 让店主自己写几行字、选词、设预算。按[创始人的回忆](https://googleblog.blogspot.com/2009/05/2008-founders-letter.html)，开头只有 350 个广告主。这里要把两个年份分开。到了 [2002 年的 AdWords Select](https://googlepress.blogspot.com/2002/02/google-introduces-new-pricing-for.html)，谷歌推出按点击付费的选择，排广告时把出价和点击表现放在一起考虑。早期按展示收费的安排并没有一夜消失。

算一笔假账。搬琴公司愿意为一次点击出十块钱，每百次展示只有一人点。调琴师只肯出四块，却有五人点。假设都按出价付费，前者给平台带来十块，后者带来二十块。小店终于有机会靠“正好答到题上”争过大买家。真实拍卖的扣费更复杂，这笔账只解释为什么平台有理由关心点击率。

调琴师买到的是标为广告的展示机会。倘若他连底下那篇教人自己修琴的文章也能花钱挤掉，下回家里水管破了，你还肯上这儿找办法吗？

## 03　AdSense，把另一半生意送给写教程的人

咱们把椅子挪到老师傅这边。他的教程每个月有人读，偶尔还真有人看完就想买工具。可他白天得修琴，哪有工夫挨家挨户找工具厂谈广告？

[2003 年，谷歌把 AdSense 开放给更多网站](https://googlepress.blogspot.com/2003/06/google-expands-advertising-monetization.html)。站长留一块位置，谷歌根据页面内容等信号匹配广告，符合结算条件时双方分收入。原来在搜索框里才能遇见的广告主，现在有机会在一篇相关的文章旁边与顾客碰面。老师傅也不用为了卖一小块版面先招一个业务员。

把广告生意做到别人家的网站，谷歌遇见的对手里就有当年的大客户。翻开[谷歌 2004 年的上市文件](https://www.sec.gov/Archives/edgar/data/1288776/000119312504141762/ds1a.htm)，你会发现两件事挨得很近。雅虎收购了 Overture，能跟 AdWords 和 AdSense 争广告预算。微软则有机会把搜索放进 Windows。谷歌自己最熟悉的办法，借别人的门接待客人，碰上门的主人也想做这门生意，该怎么办？

### 雅虎收回了搜索框，谷歌怎么还长大了

把钟拨回 2002 年 5 月。另一家握着大批用户的公司 AOL 也来找谷歌。这一次，[双方公布的多年协议](https://googlepress.blogspot.com/2002/05/googles-award-winning-search-engine-to.html)里同时写进了网页搜索和付费推广。你要是管一家门户网站，这两样东西一起送来，买卖就好谈了。替你找答案的那家公司，连肯为这次见面付钱的调琴师也带来了。

到了 2004 年，雅虎真把这门手艺接了回去。[雅虎自己的年报](https://www.sec.gov/Archives/edgar/data/1011006/000104746905006235/a2153243z10-k.htm)写明当年推出了自家的算法搜索。再翻[谷歌的招股书](https://www.sec.gov/Archives/edgar/data/1288776/000119312504143377/d424b4.htm)，同一件事换了个说法。第二季度，授权及其他收入比第一季度少了 380 万美元。雅虎交来的查询变少是主要原因之一，其他客户的季节性变化也算在里面。

这下该怎么判断当年那份合同值不值？先别把一个季度的一项收入当成整个公司。按[谷歌后来可对照的年度报表](https://www.sec.gov/Archives/edgar/data/1288776/000119312506056598/d10k.htm)，2003 年的总营收约 14.66 亿美元，2004 年约 31.89 亿美元。大客户收回了一部分订单，整家公司当年的收入却翻了一倍多。

这个对照能说明谷歌此时已经经得住一家门户减少采购。它没有告诉我们有多少人从雅虎改去了谷歌。要弄清后一个问题，还得另找访客去向。能看清的是，雅虎能收回自己的搜索框，却收不回谷歌已经签下的 AOL、自己招来的商户和愿意挂上广告的那些小网站。

## 04　Gmail，先请你别再删信

这个问题有一种很昂贵的解法，自己开一家门户，把雅虎的栏目挨个做一遍。换条路试试，先挑一件自己有把握的事。你每天走以前，要不要花十分钟清邮箱？

[2004 年的发布稿](https://googlepress.blogspot.com/2004/04/google-gets-message-launches-gmail.html)里，佩奇回忆一位用户抱怨清理邮件太费事。那时 Hotmail、Yahoo Mail 已经攒下大量老用户。你用了几年的地址，印在名片上，亲友也都知道，凭什么为一个新邮箱搬家？

Gmail 一上来就给了约 1 GB 的容量。只说这个数字，很容易把它理解成一次送赠品。可把[搜索和会话归并](https://blog.google/products-and-platforms/products/gmail/hitting-send-on-the-next-15-years-of-gmail/)也算进去，工作习惯才真变了。过去得在删信前猜，三年前客户寄来的报价单还有没有用。现在先留着，等他下次来信，再把那串往来翻出来。同行可以追加容量，谷歌也得证明攒下几千封信以后，找东西依然省事。

## 05　Google Maps，打印出来的路线有个死穴

修琴师接了一单上门生意。以前他可以在 MapQuest 查好路线，打印出来，放在副驾驶座上。只要一路没走错，这张纸很好用。可前面封路了呢？

[2005 年推出的 Google Maps](https://blog.google/products-and-platforms/products/maps/look-back-15-years-mapping-world/)让人能在浏览器里拖着地图往旁边看。把刚才那条街留在眼前，再看看平行的路通到哪里。地图从一张查完就带走的结果，慢慢变成一件人在路上还要反复用的工具。

真正让另一拨同行紧张的，是 [2009 年 Google Maps Navigation 登上 Android 2.0](https://googleblog.blogspot.com/2009/10/announcing-google-maps-navigation-for.html)。手机能按路口给出语音指引，服务免费，地图和路况还能通过网络更新。站在 Garmin、TomTom 这些导航设备厂商一边看，昨天的顾客还在挑哪台导航仪好，今天先问了一句，我口袋里的手机够不够用？出国没网络、信号不好时，专用设备依然有自己的理由。

## 06　YouTube，谷歌为什么又买一家自己做过的生意

有些故障，老师傅再写三页也不如把镜头凑过去，拍一遍手指怎么动。谷歌知道网上视频有用，手里也有 Google Video。可一个人录完短片，选择上传到哪里，还得看朋友能不能顺手把它贴到博客上，观众看完能不能找到他的下一条片子。

2006 年，谷歌宣布以[价值 16.5 亿美元的股票收购 YouTube](https://googlepress.blogspot.com/2006/10/google-to-acquire-youtube-for-165_09.html)。请留意公告里那项安排，YouTube 保留自己的品牌和社区。搜索技术可以替视频找观众，要请一批已经在别处上传、留言、订阅的人搬一次家，价钱就很难算了。

[2007 年，YouTube 扩大合作伙伴计划](https://blog.youtube/news-and-events/partner-program-expands/)，让一批持续创作的人有机会分享收入。第一条修琴视频也许出于好心，第二十条要打灯、收音、剪辑，师傅少接一单活儿就少挣一笔钱。跟电视台争观众以前，YouTube 得先跟师傅星期六的工作安排争半天。

## 07　Docs，先抢走 Office 最麻烦的一次交接

同样在 2006 年，谷歌把在线文字处理工具 Writely 和电子表格放到[同一个入口](https://googleblog.blogspot.com/2006/10/better-together-docs-spreadsheets.html)。要让琴行会计把用了十年的 Excel 账本整个搬走，恐怕很难。可要是周末办音乐会，六位老师得一起改一张节目单呢？

邮件附件寄了一圈，回来的文件叫“最终版”“最终版改”“千万用这一版”。在线文档只发一个链接，大家改的是同一份。谷歌要是能先争到这张临时表格，就不必等所有复杂公式都能搬过来。等活动结束，企业愿不愿意把邮箱、文档和管理权限打包交给 Workspace，还得过安全、兼容和采购这几关。

## 08　Android，为什么没让每家手机厂都来替谷歌造同一部手机

要是你是 2007 年的手机厂商，眼看苹果把屏幕做成了随手能用的上网工具，当然也想赶快推出自己的智能手机。可苹果没打算把 iPhone 的系统交给你。自己做呢，浏览器、通讯录、开发工具，哪一样都得有人维护。那时还有 Symbian、Windows Mobile 等现成选择，谷歌得给厂商一个加入的理由。

谷歌收购了 Android 团队。到 [2007 年公布开放手机联盟](https://googleblog.blogspot.com/2007/11/wheres-my-gphone.html)时，安迪·鲁宾介绍的是一套许多公司可以一起用的平台。厂商还能在外形、价格和渠道上各做各的生意。[2008 年，Android 开放源码](https://android-developers.googleblog.com/2008/10/android-is-now-open-source.html)，搭载它的 [T-Mobile G1 与 Android Market](https://blog.google/products-and-platforms/platforms/android/celebrating-sweet-decade-android/)也来到用户面前。

硬件厂商少从头做一遍系统，开发者有机会把一款软件卖给多个品牌的用户。谷歌得到什么？昨天只能在电脑上用的搜索、地图、邮箱，今天有机会一起跟你出门。这里有一道重要的界线。能用开源代码做手机，并不自动取得谷歌商店和所有预装应用的授权。

## 09　Chrome，不能让一张坏网页拖走一封好邮件

想象你在 Gmail 里写报价，旁边开着地图和客户的网站。客户网站卡住了，整扇浏览器窗口跟着不动。你第一句话会骂浏览器，还是会想，以后重要的信还是在电脑上写好再贴吧？

桌上已经有微软的 Internet Explorer，也有 Firefox。谷歌偏偏在 2008 年又做了 Chrome。[创始人解释过设计上的取舍](https://googleblog.blogspot.com/2009/05/2008-founders-letter.html)，尽量把不同标签页隔到不同进程，让局部故障少连累别人，再用 V8 加快网页程序的运行。多开进程会多占一些资源。谷歌愿意付这个代价，因为越多人整天在网页里工作，越经不起半路丢掉一桌子的活儿。

做完这两件事再回看雅虎那份合同。当年别人决定搜索框背后由谁服务。现在谷歌自己也参与决定，顾客打开电脑和手机，第一眼看见哪个搜索框。默认位置有多值钱，后来成了[美国搜索反垄断案](https://www.justice.gov/opa/pr/department-justice-wins-significant-remedies-against-google)争论的核心之一。解释它后来的规模，只讲搜索质量就漏掉了这一大段。

## 10　Google Cloud，先把公司里的工具借给外人

跟做网站的人打交道，谷歌还有一个老对手。亚马逊从 2006 年开始把存储和计算能力往外租。两年后，谷歌拿出的 [App Engine](https://cloud.google.com/blog/products/gcp/google-cloud-platform-your-next-home-in-the-cloud) 给了开发者另一种起手式。你把程序交上来，底下机器怎么跟着访问量增减，让平台多管一点。方便的代价是开发者得接受平台对运行环境的限制。

再看一件更能看出谷歌出身的产品。假如连锁琴行攒了几年订单，只想临时问一次，哪个城市冬天修琴的单子涨得最快。为了这句话，先买机器、分数据、安排人维护，问题还没问出口，预算已经花完了。

[BigQuery 背后的 Dremel](https://cloud.google.com/blog/products/bigquery/bigquery-under-the-hood) 能把一条查询拆给许多机器并行处理，再把结果汇回来。客户可以先试着让它回答这一道题，不必把其他系统从 AWS 或微软 Azure 整体搬来。真要长住下来，还得算旧数据搬动的费用、员工会不会用、查一遍到底要花多少钱。

## 11　Google Photos，没给照片起名字，后来怎么搜

如果你还记得 Gmail 当年的难处，就能懂 [2015 年单独推出的 Google Photos](https://blog.google/products-and-platforms/products/photos/picture-this-fresh-approach-to-photos/)。邮箱里至少有标题，手机拍完一张照片，文件名可能只剩一串数字。三年后，你记得带孩子去海边，偏偏不记得是哪一年。

对着苹果设备里现成的照片应用，谷歌要说服你多装一个应用，就得把“海边”两个字也变成找照片的办法。自动整理、按事物和地点找图、跨设备备份，都让搬家有了理由。可相册攒得越久，谁能看见它、以后搬走有多麻烦，就越值得问清楚。

## 12　Google 翻译，修琴和钓鱼遇上同一个英文单词

老师傅找到一份英文维修手册，里面写着 bass。翻开双语词典，既有低音，也有鲈鱼。人读到琴弦就知道该选哪个，软件得学会看看前后几句话。早年的在线翻译已有 Babel Fish，谷歌的机会在于，手头能找到大量同一段文字用不同语言写出的样本。

2006 年上线的 Google 翻译先借统计规律找译法。到 [2016 年引入神经机器翻译](https://blog.google/products-and-platforms/products/translate/google-translate-homonyms/)，模型能更好地借整句来判断上下文。要是老师傅只想先弄清这份手册值不值得读，粗略翻译已经省了工夫。真要照着手册拆一架昂贵的钢琴，螺丝该拧紧还是松开，还得找懂行的人复核。

## 13　Google Play，一家店为什么要管这么多部手机

假设你写了个听音高的调音器。把它装到自己手机上很容易，要让不同国家、不同厂牌的琴行都能找到、更新、付钱给你，靠一个下载地址就有点费劲了。

2008 年随 G1 来的是 Android Market。[2012 年，Google Play 开张](https://blog.google/products-and-platforms/platforms/google-play/google-play-turns-5-today/)，把应用、游戏和多种数字内容放进一家店。苹果 App Store 服务的是苹果自己的设备，谷歌要把很多厂牌的用户带给同一个开发者。遇到一部新手机，他到底要不要再为它改一遍程序？设备越多，商店越有用，适配和审核的麻烦也越多。

## 14　Pixel，为什么又跟自己的伙伴卖起同一种货

手机系统有那么多厂商在用，谷歌自己做一部手机，最先犯嘀咕的恐怕就是替它把 Android 带到世界各地的伙伴。买走一部 Pixel 的人，本来也可能买三星。

看一看 [2016 年第一代 Pixel 的发布介绍](https://blog.google/products-and-platforms/devices/pixel/introducing-pixel-our-new-phone-made-google/)。助手怎样叫出来，拍完照片怎样备份，软件更新怎么送到手机上，这一回谷歌能把每一步放在同一台机器上试。跟苹果竞争时，这让它有机会把相机、系统和云服务一起交给用户。对照先前的 Android 联盟，自己管得越细，就越得向伙伴解释哪些本事大家还能一起用。

## 15　TPU，假如每个人都多问一句

到这里，咱们一直在替用户省工夫，忘了替谷歌看一眼电表。一项语音功能试用时只有几个人开口，全国用户每天多说一句，服务器每天就得再算许多遍。跟第一次训练模型比起来，已经会的事一遍遍做，到底要花多少钱？

[谷歌在 2016 年公开了 TPU](https://cloud.google.com/blog/products/ai-machine-learning/google-supercharges-machine-learning-tasks-with-custom-chip)。最早的芯片针对神经网络推理，专门做大量反复出现的计算，后来又有云端产品。英伟达 GPU 的长处在能适应许多任务，程序员也熟悉它。谷歌先有自己的大批工作可喂给芯片，才有理由为某类计算单独设计机器。要是算法改得太快，专门造的机器也可能先闲下来。

## 16　Gemini，搜索框第一次得认真考虑要不要替人答完

现在，咱们那位学徒带着同样的问题回来了。他拍一段卡住的琴键，问助手，能不能先告诉我哪些地方别乱碰？ChatGPT 给用户养成了一个新习惯，第一遍没讲清，接着问就行。给十个链接让他自己翻，未必还是他最想要的服务。

2023 年谷歌推出 Bard。[2024 年，Bard 改名 Gemini](https://blog.google/intl/en-africa/products/explore-get-answers/bard-becomes-gemini-try-ultra-10-and-a-new-mobile-app-today/)。这里要分清[谷歌 DeepMind](54-deepmind.md)训练的模型、面向用户的助手，以及接到办公软件里的功能。比如那位调琴师让助手找出去年的报价，拟一封回信。谁能在得到允许后找到正确的旧邮件，谁就替他省了一趟复制粘贴。可要是把甲客户的折扣写给乙客户，省下的五分钟还不够打一通道歉电话。

## 拳头产品与竞争对手

下面按顾客原来靠什么解决问题来读。对手列也列出后来出现的替代选择。谷歌收购过 Android 团队和 YouTube，Google Play 从 Android Market 等服务演变而来。把这些来历分开，才知道哪些用户是随交易一起来的，哪些人得靠新产品慢慢争取。

| 产品或业务 | 当时的对手或替代选择 | 从哪里打开局面，又遇到什么限制 |
| --- | --- | --- |
| **Google 搜索** · [故事](../products/02-google.md#p01) | 雅虎目录、AltaVista | 借链接和锚文本找冷门资料，再由雅虎等门户把真实查询带来。 |
| **AdWords（今 Google Ads）** · [故事](../products/02-google.md#p02) | GoTo／Overture、门户横幅 | 小商户自己选词设预算，按点击付费和相关表现争位置。 |
| **AdSense** · [故事](../products/02-google.md#p03) | 网站自己卖广告、雅虎广告网络 | 把一批广告主带到众多小网站，按页面内容匹配广告。 |
| **Gmail** · [故事](../products/02-google.md#p04) | Hotmail、Yahoo Mail | 大容量留住旧信，用搜索、会话把往来找回来。 |
| **Google Maps** · [故事](../products/02-google.md#p05) | MapQuest、Garmin | 从可拖动的网页地图走到手机语音导航，出发后还能改路。 |
| **YouTube** · [故事](../products/02-google.md#p06) | Google Video、电视台，后来有 TikTok | 收购已有创作社区，让作者靠分享、订阅与分成持续供片。 |
| **Docs 与 Workspace** · [Google Docs](../products/02-google.md#p07) · [Google Workspace](../products/02-google.md#p08) | 微软 Office | 多人改同一份在线文件，先解决附件来回传的问题。 |
| **Android** · [故事](../products/02-google.md#p09) | Symbian、Windows Mobile、苹果 iOS | 让多家手机厂共用系统基础，硬件各自竞争，开发者能向更多厂牌提供应用。 |
| **Chrome** · [故事](../products/02-google.md#p10) | Internet Explorer、Firefox | 用进程隔离与更快的网页脚本执行，争取整天在浏览器工作的人。 |
| **Google Cloud** · [故事](../products/02-google.md#p11) | AWS、Azure、企业自建机房 | App Engine 托管程序，BigQuery 让企业先从一条数据查询试起。 |
| **Google Photos** · [故事](../products/02-google.md#p12) | 苹果照片、手工整理的相册 | 用户没给照片贴标签，也能按内容找回旧照。 |
| **Google 翻译** · [故事](../products/02-google.md#p13) | Babel Fish、双语词典 | 从整段外文的大意切入，用上下文改善歧义，保留专业复核的需要。 |
| **Google Play** · [故事](../products/02-google.md#p14) | 手机厂商商店、直接下载安装 | 跨品牌分发、更新和收款，给开发者一个长期维护应用的理由。 |
| **Pixel 手机** · [故事](../products/02-google.md#p15) | iPhone、三星 Galaxy | 自己安排硬件、助手与照片备份，换取从拍照到存图的一整段体验。 |
| **TPU** · [故事](../products/02-google.md#p16) | 通用 CPU、英伟达 GPU | 先用内部重复工作验证专用芯片的效率，再把算力交给云客户。 |
| **Gemini** · [故事](../products/02-google.md#p17) | ChatGPT、Claude、微软 Copilot | 把对话和多模态能力带到用户已有的邮箱、文档与手机，得先赢得使用私人资料的信任。 |

## 十六件产品，哪几件真能彼此帮忙

```mermaid
flowchart TD
 A["门户目录与全文检索留下的难题"] --> B["Search 帮用户筛答案"]
 B -->|"有人正好要买"| C["AdWords 商家出价"]
 C -->|"广告也能匹配网页"| D["AdSense 作者分成"]
 D -.->|"作者还肯继续写吗"| B
 E["Android 与 Chrome"] -->|"浏览器和手机入口"| B
 E --> F["Gmail、地图、Docs、相册和翻译"]
 E -->|"分发应用"| L["Google Play"]
 M["Pixel 手机"] -->|"整合硬件和系统"| E
 N["TPU 专用芯片"] -->|"提供计算能力"| I["Google Cloud"]
 G["YouTube"] -->|"视频与创作者"| H["用户直接来找内容"]
 I -->|"算力与查询工具"| J["企业付费"]
 K["Gemini"] -->|"直接代办"| F
 K -.->|"还会点进原文吗"| D
```

实线表示一种可说明的用途，虚线是有待验证的影响。有人买云服务，未必就会多点广告。有人只上 YouTube 看视频，也可能根本不经过网页搜索。把这些分支分开，才能读懂[Alphabet 年报](https://www.sec.gov/Archives/edgar/data/1652044/000165204425000014/goog-20241231.htm)里为什么既要讲广告，又要讲订阅、设备和企业云。

![谷歌的发展历程。1998 年搜索公司起步，2000 年与雅虎合作，2008 年 Android 与 Chrome 争取入口，2024 年 Gemini 走向助手](../atlas/02-google.svg)

[全景图](../atlas/README.md) · [放大路线图](../atlas/02-google.svg) · [对照阅读 · Facebook的社交关系与信息流广告](./04-facebook.md)

## 还记得替学徒写下那三行字的人吗

二十多年前，雅虎把找网页这件事交给了谷歌。现在，写网页的人也在做一道相似的选择。谷歌能替我找到读者，我愿意让它读我的笔记。要是它读完以后，直接把最有用的三行交给学徒呢？

换成你是老师傅，下个月还要不要花半天拍一段拆琴的视频？不妨对照三笔数。教程被看见多少次，真正来店里预约多少次，还有多少收入能付得起下一次拍摄。哪怕访问量少了，若留下的是更多肯付钱的客户，师傅仍有理由接着写。反过来，哪怕答案被看见一百万次，他也可能把下一段经验留给自己的徒弟。

这也是我想从谷歌的故事里带走的一个问题。**当你终于有本事替合作伙伴把顾客接待到底，你给对方留下了什么理由，让他明天还愿意开门？**

---

## 公司档案

<img src="../logos/google.svg" alt="Google 谷歌 单色品牌标志" width="120">

*单色品牌标志 · [标志来源](https://github.com/simple-icons/simple-icons/blob/develop/icons/google.svg)。商标归相应权利人所有。*

**Google 谷歌**　｜　**起点：1998 年**　｜　美国｜搜索、广告、云计算与 AI

拉里·佩奇和谢尔盖·布林创建搜索公司。其业务覆盖信息检索、数字广告、移动生态、办公工具和云计算；2015 年起为 Alphabet 旗下主要公司。

### 主要产品与服务

<img src="https://ares.shiftdelete.net/2024/12/google-pixel-1.png" alt="Pixel 手机（展示版本不一定为首次推出版本）" width="460">

*Pixel 手机（展示版本不一定为首次推出版本） · 产品／服务视觉参考（第三方外链） · [图片来源](https://shiftdelete.net/urun-detay/google-pixel)。*

代表产品：Pixel 手机。 完整产品组合及同期竞争对手参见下文[拳头产品与竞争对手](#拳头产品与竞争对手)。

### 关键时间点

- 1998 搜索公司成立
- 2000 AdWords
- 2004 Gmail
- 2006 收购 YouTube
- 2008 Android、Chrome
- 2008 App Engine、2010 BigQuery
- 2015 Alphabet 重组
- 2016 起 TPU 进入计算体系
- 2023 Gemini 发布
- **最新核对节点**：[2026 Q3 搜索与云并行成长](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm)（2026-12-30 核对）

### 商业亮点

用搜索意图连接广告主；Android、Chrome 等扩大入口；云和 AI 需要另外赢得企业客户。

*档案与时间点依据：[原有发展路线图](../atlas/02-google.svg) · [重量级产品成长史](#重量级产品成长史) · [本篇参考资料](#参考资料)。*

## 重量级产品成长史

### 从雅虎的搜索供应商到 AI 答案与云算力

当雅虎把搜索交给谷歌时，谷歌先争取的是用户相信结果，而不是把每一次访问都变成广告。2000 年 AdWords 把这份需求变成可竞价的商业意图；2003 年 AdSense 让外部站点也分享广告收入，2006 年收购 YouTube 延伸到视频。2008 年 Android 和 Chrome 则解决另一件事：如果入口由手机厂或浏览器掌管，搜索做得再好，也可能见不到用户。

这套入口积累了计算、索引和数据处理能力。与其仅把它用在自己的搜索上，2008 年 App Engine、2010 年 BigQuery 让企业购买托管计算与分析能力；2016 年后 TPU 逐步成为云算力的一部分，2023 年 Gemini 令模型成为联系搜索、办公和云的下一层产品。客户也从广告主扩大到企业开发团队。但 AI 答案若挤压内容网站的收益，搜索生态可能反过来削弱自己。

**最新可核实的经营或产品节点（截至 2026-12-30）。** 2026 年三季度 Alphabet 披露 Google Cloud 收入 307 亿美元，同比增长 103%；Google Search & other 收入增长 12%。这说明两个业务都在增长，不等于 Gemini 单独有同样的收入。 11 月 12 日，Google 又宣布将 Gemini 4 Hydrogen 用于 Search 的升级；这是产品更新，不等于独立收入。 [最新资料](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm) · [补充资料 2](https://blog.google/products-and-platforms/products/search/gemini-4-hydrogen-search-upgrade/)。

### SMART 产品选择与验收（复盘）

以下是根据该产品路径提出的可检验决策，并非企业当时公开承诺的 KPI；具体阈值需按试点基线和风险设定。

- **S · Specific（具体）：** 让搜索者更快找到可核实答案。
- **M · Measurable（可衡量）：** 对照答案准确率、用户复访、发布者转介价值及每次查询成本。
- **A · Achievable（可实现）：** 先用已有搜索流量和 TPU 小范围试验。
- **R · Relevant（相关）：** 保护搜索的信任而不是单追广告曝光。
- **T · Time-bound（有时限）：** 按季度比较实验组与保留传统结果的对照组，错误及成本恶化则收缩。

## 企业文化、商业地位与员工发展

**商业地位：** 搜索、数字广告、Android、YouTube 与云的关键平台型企业；研究和基础设施职位具有稀缺技术场景，广告收入与 AI 投资周期影响团队机会。

**员工视角：** 成长支持明确，技术门槛和组织调整风险并存。

**晋升信息：** 部分岗位/规则可查。详见[文化、待遇、晋升级别及难度独立研究](../culture/02-google.md)，含公开制度、职务路径、适用范围、劳动争议和可核对来源。

## 影像与资料

**[Google 官方五分钟搜索课 · YouTube](https://www.youtube.com/watch?v=0eKVizvYSUQ)**

看清抓取、建索引和排序分别发生在哪一步。

### 参考资料
- [Google 官方公司故事](https://about.google/company-info/our-story/)

- [布林与佩奇的搜索引擎论文](https://web.stanford.edu/class/archive/cs/cs240/cs240.1036/readings/google.pdf#page=4)
- [Google 搜索如何组织信息](https://www.google.com/intl/en_us/search/howsearchworks/how-search-works/organizing-information/)

---

上一篇 · [亚马逊](01-amazon.md)　｜　下一篇 · [苹果](03-apple.md)　｜　[回到目录](../README.md)
