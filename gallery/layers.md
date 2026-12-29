[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 两种架构，差别在哪条边？

[Layer-Condensed KV Cache for Efficient Inference of Large Language Models](https://aclanthology.org/2024.acl-long.602) · [ACL 2024 · Figure 1 · Special](https://aclanthology.org/2024.acl-long.602/) · [PDF 原页](https://aclanthology.org/2024.acl-long.602.pdf#page=1)

![两种架构，差别在哪条边？](../gallery/layers.png)

Haoyi Wu, Kewei Tu · ACL · PDF 第 1 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

左右两幅把同一个词元放在同一列，把同一层放在同一行。两侧的蓝、绿、黄沿列重复，眼睛不用重新辨认节点，能直接对照下层节点接收的连线。

横向依赖有特定含义。按原图注，a → b 表示 b 的查询使用 a 的键和值。把箭头当成普通的执行顺序会读反这张图。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请根据我的基线与新方法画并排结构图。先列出两者共有的节点和各自的依赖边。锁定共有节点的位置、大小、颜色，只改变有依据的连线。为每种箭头写一句可核对的含义，把长解释放在图注建议里。交付可编辑 SVG。
```

**改图**

```text
把我图里两侧同名节点对齐到相同网格，保持原标签、边集合和箭头方向。只移动节点和弯折点，错开交叉线。逐条比对起点和终点，再指出读者最先应该看到的那一处差异。正文与图注不动。
```

</details>

[两种架构，差别在哪条边？](layers.md) · [八条候选路径，怎样突出两条？](experts.md) · [两阶段计算如何交接？](phases.md) · [多轮生成时，哪一步发生了回退？](verify.md) · [节省的显存去了哪里，精度如何？](memory.md) · [瓶颈随批大小怎样变化？](kernels.md) · [怎样把两个指标放进一张宽表？](capacity.md) · [ACL 2024 全部分册](../browse/ACL-2024/01.md)
