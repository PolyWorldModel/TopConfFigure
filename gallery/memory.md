[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 节省的显存去了哪里，精度如何？

[Quantized Side Tuning: Fast and Memory-Efficient Tuning of Quantized Large Language Models](https://aclanthology.org/2024.acl-long.1) · [ACL 2024 · Figure 1 · Special](https://aclanthology.org/2024.acl-long.1/) · [PDF 原页](https://aclanthology.org/2024.acl-long.1.pdf#page=2)

![节省的显存去了哪里，精度如何？](../gallery/memory.png)

Zhengxin Zhang, Dan Zhao, Xupeng Miao, Gabriele Oliaro, Zhihao Zhang, Qing Li, Yong Jiang, Zhihao Jia · ACL · PDF 第 2 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

左图用蓝、粉、黄拆分权重、优化器状态和中间激活，数字直接放进色块。右图改用圆、三角和菱形区分方法，点的大小另编码模型规模。先看组成，再看相同内存附近能达到的准确率。

左图固定为 70B，右图含三种模型规模。左侧第一根柱有断口，两侧颜色含义也不同。复用时应把条件和图例分开，避免跨图按颜色或柱高直接推断。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请从我的实验数据中选一个固定条件做资源分解，左图按互斥组成堆叠并标单位。右图用资源总量和性能作横纵轴，形状区分方法。若有多个规模，给出尺寸图例。说明两边的样本范围，缺少组成的数据不要补齐。交付脚本和矢量图。
```

**改图**

```text
核对我图中每个堆叠总量与同条件的散点横坐标。保留数据、单位和坐标范围，分开标注组成图例与方法图例，避免同色异义。若有断轴，保留并突出断口。列出无法一一匹配的条件，不改正文。
```

</details>

[两种架构，差别在哪条边？](layers.md) · [八条候选路径，怎样突出两条？](experts.md) · [两阶段计算如何交接？](phases.md) · [多轮生成时，哪一步发生了回退？](verify.md) · [节省的显存去了哪里，精度如何？](memory.md) · [瓶颈随批大小怎样变化？](kernels.md) · [怎样把两个指标放进一张宽表？](capacity.md) · [ACL 2024 全部分册](../browse/ACL-2024/01.md)
