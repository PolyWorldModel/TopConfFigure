[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 怎样把两个指标放进一张宽表？

[Layer-Condensed KV Cache for Efficient Inference of Large Language Models](https://aclanthology.org/2024.acl-long.602) · [ACL 2024 · Table 1 · Special](https://aclanthology.org/2024.acl-long.602/) · [PDF 原页](https://aclanthology.org/2024.acl-long.602.pdf#page=5)

![怎样把两个指标放进一张宽表？](../gallery/capacity.png)

Haoyi Wu, Kewei Tu · ACL · PDF 第 5 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

最左三列确定 GPU、模型和序列长度，右侧两大列组分别给出批大小与吞吐量。每组内基线与两种设置顺序完全相同。黑白横线只跨它负责的列，读者可以从任一数字向上找到条件。

括号中的倍数紧跟绝对值。它的分母是同一行、同一指标下的基线。序列长度里的加号表示两个阶段的长度，不能把相同总长度当作同一实验。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请为我的结果生成双层表头的 LaTeX 表格。左侧放完整实验条件，右侧每个指标各占一组，组内使用相同方法顺序。单位写入组表头。仅在分母明确且非零时列倍率，注明基线与计算方向。保留原有精度和缺失项。
```

**改图**

```text
检查我表里的每个子列是否归到正确的组表头。统一组内列次序并连同数值一起移动，调整局部横线和间距。抽取首行、换组行与末行，按同条件基线复核倍率，考虑原始精度。发现不一致时列出位置，不擅自改值。
```

</details>

[两种架构，差别在哪条边？](layers.md) · [八条候选路径，怎样突出两条？](experts.md) · [两阶段计算如何交接？](phases.md) · [多轮生成时，哪一步发生了回退？](verify.md) · [节省的显存去了哪里，精度如何？](memory.md) · [瓶颈随批大小怎样变化？](kernels.md) · [怎样把两个指标放进一张宽表？](capacity.md) · [ACL 2024 全部分册](../browse/ACL-2024/01.md)
