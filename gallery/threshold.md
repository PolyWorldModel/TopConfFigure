[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 曲线从什么时候开始分开？

[A Simple and Effective L₂ Norm-Based Strategy for KV Cache Compression](https://aclanthology.org/2024.emnlp-main.1027) · [EMNLP 2024 · Figure 3 · Special](https://aclanthology.org/2024.emnlp-main.1027/) · [PDF 原页](https://aclanthology.org/2024.emnlp-main.1027.pdf#page=3)

![曲线从什么时候开始分开？](../gallery/threshold.png)

Alessio Devoto, Yu Zhao, Simone Scardapane, Pasquale Minervini · ACL · PDF 第 3 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

三幅图按模型分列，横轴都是输入长度，纵轴都是 log PPL。红色基线和不同颜色的压缩策略贯穿三图，前段重叠与后段分离形成视觉重点。

横轴终点和纵轴范围都不完全一致。读分叉位置时要看实际刻度。左图图例附近有曲线穿过，复用时宜把图例移出数据区。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请用我的原始数据按模型横排曲线图，固定基线样式和各策略映射，保留真实横坐标与指标变换。仅在实验设置给出明确阈值时标参考线。若需要报告首次分离点，先说明判定标准，不能目测后当作测量结果。交付绘图脚本和矢量图。
```

**改图**

```text
把我图中每个面板的图例移到公共区域，保留每条曲线的采样点、范围、线性或对数变换。重叠曲线用线型区分，不人为平移。检查图例文字、模型名和横轴终点，核对差异发生在相同的真实坐标还是相同的相对位置。
```

</details>

[一个元素为什么被删？](pruning.md) · [两个分布为什么能共用一部分？](sampling.md) · [异常集中在某一层，还是某一个头？](heads.md) · [同一组方法在两种设置下走势如何？](nodes.md) · [曲线从什么时候开始分开？](threshold.md)
