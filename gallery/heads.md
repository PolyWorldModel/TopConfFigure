[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 异常集中在某一层，还是某一个头？

[A Simple and Effective L₂ Norm-Based Strategy for KV Cache Compression](https://aclanthology.org/2024.emnlp-main.1027) · [EMNLP 2024 · Figure 1 · Special](https://aclanthology.org/2024.emnlp-main.1027/) · [PDF 原页](https://aclanthology.org/2024.emnlp-main.1027.pdf#page=1)

![异常集中在某一层，还是某一个头？](../gallery/heads.png)

Alessio Devoto, Yu Zhao, Simone Scardapane, Pasquale Minervini · ACL · PDF 第 1 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

每行是一层，每列是一个注意力头。深紫背景中，中段偏红的横带比单个亮格更容易先被看见。右侧连续色标把亮度还原为数值。

原图注说明指标越低，相关性越强。最亮处对应较大的指标值，读者很容易把它误读为最强相关。自己的图要让色标说明方向。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请按原始行列顺序把我的二维指标画成热力图。先确认每个轴的对象、索引起点、数值范围和指标方向。用单调亮度色带和连续色标，缺失值单独编码。保留可定位的刻度，不标满格内数字。交付脚本和矢量图。
```

**改图**

```text
保留矩阵、索引顺序、色标范围和原有归一化方式。减淡抢眼的网格线，调整色标和刻度间距。在原始数据中各选一个高值和低值，核对行列、颜色及指标含义，检查是否发生转置或上下翻转。只改图。
```

</details>

[一个元素为什么被删？](pruning.md) · [两个分布为什么能共用一部分？](sampling.md) · [异常集中在某一层，还是某一个头？](heads.md) · [同一组方法在两种设置下走势如何？](nodes.md) · [曲线从什么时候开始分开？](threshold.md)
