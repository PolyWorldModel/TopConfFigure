[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 一个元素为什么被删？

[Attention Score is not All You Need for Token Importance Indicator in KV Cache Reduction: Value Also Matters](https://aclanthology.org/2024.emnlp-main.1178) · [EMNLP 2024 · Figure 2 · Special](https://aclanthology.org/2024.emnlp-main.1178/) · [PDF 原页](https://aclanthology.org/2024.emnlp-main.1178.pdf#page=3)

![一个元素为什么被删？](../gallery/pruning.png)

Zhiyu Guo, Hidetaka Kamigaito, Taro Watanabe · ACL · PDF 第 3 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

上方黄色向量、下方粉色键与中间词元按列对齐。右侧把两个分量汇成分数，最上方虚线再把结果带回左边。读者沿虚线就能找到被删的那一列。

红叉同时落在键和值上，蓝色虚框圈住同一词元。这里的红叉表达成对移除，不能简化成只删一个数值。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请从我的材料中选取一个有完整依据的筛选例子。输入对象按列排，每一列对齐其属性。把评分过程放右侧，用一条回指线从决策结果连到受影响对象，并标清保留或移除。没有实例数值时用符号。交付可编辑 SVG。
```

**改图**

```text
检查我图中输入列、分数列和最终标记是否指向同一对象。对齐错位的外框，把回指线移到矩阵外侧，让运算符与箭头分离。不要改数值、排序或选择结果。若三者矛盾，列出位置，保留原意待核。
```

</details>

[一个元素为什么被删？](pruning.md) · [两个分布为什么能共用一部分？](sampling.md) · [异常集中在某一层，还是某一个头？](heads.md) · [同一组方法在两种设置下走势如何？](nodes.md) · [曲线从什么时候开始分开？](threshold.md)
