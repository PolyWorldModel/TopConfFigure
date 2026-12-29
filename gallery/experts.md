[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 八条候选路径，怎样突出两条？

[Not All Experts are Equal: Efficient Expert Pruning and Skipping for Mixture-of-Experts Large Language Models](https://aclanthology.org/2024.acl-long.334) · [ACL 2024 · Figure 2 · Special](https://aclanthology.org/2024.acl-long.334/) · [PDF 原页](https://aclanthology.org/2024.acl-long.334.pdf#page=3)

![八条候选路径，怎样突出两条？](../gallery/experts.png)

Xudong Lu, Qi Liu, Yuhui Xu, Aojun Zhou, Siyuan Huang, Bo Zhang, Junchi Yan, Hongsheng Li · ACL · PDF 第 3 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

左边是路由器，中间八个等高横条构成候选集，右边两条实线收束到同一输出。珊瑚色连接路由器与入选项，浅蓝色保留其余专家的位置。

先数实线，再看权重。读者可以从右向左追到两个被选专家。浅底白字在缩印时偏弱，自己的图可改用深色字和额外描边。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请把我的路由过程画成“选择器、候选集、汇合点”三列。从材料读取候选数和本例选中数，逐行对齐候选与权重。所有候选都要可见，只有实际入选的路径连到汇合点。用强调色和实线双重标记，输出分层 SVG。
```

**改图**

```text
保留原图所有候选、权重和跳连。压低未选项的底色，提升小字对比度，让汇合线在输出前分开进入。转成灰度后沿输出反查，能否只靠线条找到全部入选项？不要把未选画成已删除。只改图。
```

</details>

[两种架构，差别在哪条边？](layers.md) · [八条候选路径，怎样突出两条？](experts.md) · [两阶段计算如何交接？](phases.md) · [多轮生成时，哪一步发生了回退？](verify.md) · [节省的显存去了哪里，精度如何？](memory.md) · [瓶颈随批大小怎样变化？](kernels.md) · [怎样把两个指标放进一张宽表？](capacity.md) · [ACL 2024 全部分册](../browse/ACL-2024/01.md)
