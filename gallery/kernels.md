[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 瓶颈随批大小怎样变化？

[ChunkAttention: Efficient Self-Attention with Prefix-Aware KV Cache and Two-Phase Partition](https://aclanthology.org/2024.acl-long.623) · [ACL 2024 · Table 1 · Special](https://aclanthology.org/2024.acl-long.623/) · [PDF 原页](https://aclanthology.org/2024.acl-long.623.pdf#page=2)

![瓶颈随批大小怎样变化？](../gallery/kernels.png)

Lu Ye, Ze Tao, Yong Huang, Yang Li · ACL · PDF 第 2 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

左侧一个批大小跨四行，右侧三个算子并列，指标按固定顺序重复。黑白表格用组间细线划分条件，粗体把目光带到自注意力的算术强度与延迟。

粗体所在列并非每行最大值。它强调的是关注对象。沿同一列向下读时，应隔四行比较同一指标，避免把单位不同的相邻行拿来排序。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请把我的测量数据整理成 LaTeX 表格。外层按实验条件分组，组内依次列相同的指标和单位，各模块横向并列。用组间细线和合并单元格减少重复。注明加粗代表研究重点还是最优值，未经指定不自动加粗。交付可编辑表格源码。
```

**改图**

```text
保留我表里的全部数字、精度、单位与脚注。固定每组的指标顺序，对齐小数点，避免组间横线切过合并单元格。按“条件、指标、模块”三项逐格回查，特别核对加粗项。编译到实际栏宽检查溢出，不改正文。
```

</details>

[两种架构，差别在哪条边？](layers.md) · [八条候选路径，怎样突出两条？](experts.md) · [两阶段计算如何交接？](phases.md) · [多轮生成时，哪一步发生了回退？](verify.md) · [节省的显存去了哪里，精度如何？](memory.md) · [瓶颈随批大小怎样变化？](kernels.md) · [怎样把两个指标放进一张宽表？](capacity.md) · [ACL 2024 全部分册](../browse/ACL-2024/01.md)
