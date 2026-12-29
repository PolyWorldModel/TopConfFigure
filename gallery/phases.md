[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 两阶段计算如何交接？

[ChunkAttention: Efficient Self-Attention with Prefix-Aware KV Cache and Two-Phase Partition](https://aclanthology.org/2024.acl-long.623) · [ACL 2024 · Figure 2 · Special](https://aclanthology.org/2024.acl-long.623/) · [PDF 原页](https://aclanthology.org/2024.acl-long.623.pdf#page=5)

![两阶段计算如何交接？](../gallery/phases.png)

Lu Ye, Ze Tao, Yong Huang, Yang Li · ACL · PDF 第 5 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

左端树和索引表解释数据来自哪里。两个上括号划分按块与按序列处理的阶段，底部虚框集中存放中间结果。视线先横读阶段，再沿下方路径看结果如何复用。

全图接近黑白，层级由括号、虚框和实线承担。树、表和算子共享下标，省去了多条跨图连线。适合有明确索引关系的过程。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请把我的两阶段算法画成横向通栏图。左端放输入索引，中部和右侧各用一个括号标阶段。共享结果只画一次，标明谁写入、谁读取。相同对象全程使用原下标。先给出中间量的生产者和消费者，再交付可编辑矢量图。
```

**改图**

```text
把我图中同一个中间量的多处副本归到共享区域，保留所有读写方向。不要合并名字相似但下标不同的变量。给算子和注释留间隔，在最终栏宽检查上下标，沿一条输入追踪到最终输出。只改图。
```

</details>

[两种架构，差别在哪条边？](layers.md) · [八条候选路径，怎样突出两条？](experts.md) · [两阶段计算如何交接？](phases.md) · [多轮生成时，哪一步发生了回退？](verify.md) · [节省的显存去了哪里，精度如何？](memory.md) · [瓶颈随批大小怎样变化？](kernels.md) · [怎样把两个指标放进一张宽表？](capacity.md) · [ACL 2024 全部分册](../browse/ACL-2024/01.md)
