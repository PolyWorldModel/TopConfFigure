[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 两个分布为什么能共用一部分？

[SpecHub: Provable Acceleration to Multi-Draft Speculative Decoding](https://aclanthology.org/2024.emnlp-main.1148) · [EMNLP 2024 · Figure 3 · Special](https://aclanthology.org/2024.emnlp-main.1148/) · [PDF 原页](https://aclanthology.org/2024.emnlp-main.1148.pdf#page=3)

![两个分布为什么能共用一部分？](../gallery/sampling.png)

Ryan Sun, Tianyi Zhou, Xun Chen, Lichao Sun · ACL · PDF 第 3 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

两组柱子共用横坐标。蓝色和红色表示各自高出的部分，紫色从零起画到两者中较低的一边。黑叉和黄星把读者的注意力从整体分布引向具体采样位置。

紫色高度是逐点最小值。把两组数据直接堆叠会得到总和，改变图意。图中的交集规则比配色更值得借鉴。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请按我的两组同口径分布画重叠柱图。先对齐类别和计量单位，再将每个类别较小的值画成公共底段，上方只画各自超出部分。图例注明交集定义。只有提供了实际样本时才标注样本点。交付绘图脚本和矢量图。
```

**改图**

```text
检查我图中的重叠色是否能从数据复算。将透明叠色换成明确的交集色，保留两组原始柱高、轴范围和样本位置。抽查两组大小关系相反的类别，分别还原两边数值。缺数据时只标出疑点，不估读重画。
```

</details>

[一个元素为什么被删？](pruning.md) · [两个分布为什么能共用一部分？](sampling.md) · [异常集中在某一层，还是某一个头？](heads.md) · [同一组方法在两种设置下走势如何？](nodes.md) · [曲线从什么时候开始分开？](threshold.md)
