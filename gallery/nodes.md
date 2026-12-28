[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 同一组方法在两种设置下走势如何？

[SpecHub: Provable Acceleration to Multi-Draft Speculative Decoding](https://aclanthology.org/2024.emnlp-main.1148) · [EMNLP 2024 · Figure 1 · Special](https://aclanthology.org/2024.emnlp-main.1148/) · [PDF 原页](https://aclanthology.org/2024.emnlp-main.1148.pdf#page=2)

![同一组方法在两种设置下走势如何？](../gallery/nodes.png)

Ryan Sun, Tianyi Zhou, Xun Chen, Lichao Sun · ACL · PDF 第 2 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

两个面板共用 3、7、15、31 四个横坐标。蓝色空心方块、红色实心圆和绿色空心圆跨图复用。读者可以认准一个标记，从左图一路追到右图。

两幅图的纵轴刻度不同，适合分开观察各组方法的排名与增幅。图例靠近曲线，缩小时要检查是否遮住相邻采样点。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请把我的两组实验并排画出，按真实数值间距放置横轴采样点。每种方法固定颜色、点形和线型。标清两组的条件和纵轴单位。若目标是比较绝对差异，请用共同纵轴范围。输出脚本和矢量图。
```

**改图**

```text
请保留已有轴范围、采样点、误差棒和方法映射。把重复图例移到公共留白区，给相近曲线增加不同点形。若纵轴范围不同，在检查报告中明确说明。缩到最终栏宽后查最靠近的两个点能否分辨。
```

</details>

[一个元素为什么被删？](pruning.md) · [两个分布为什么能共用一部分？](sampling.md) · [异常集中在某一层，还是某一个头？](heads.md) · [同一组方法在两种设置下走势如何？](nodes.md) · [曲线从什么时候开始分开？](threshold.md)
