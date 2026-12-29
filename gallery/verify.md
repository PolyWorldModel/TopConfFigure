[← 画廊](../README.md) · [通用提示词](../prompts.md)

### 多轮生成时，哪一步发生了回退？

[Draft &amp; Verify: Lossless Large Language Model Acceleration via Self-Speculative Decoding](https://aclanthology.org/2024.acl-long.607) · [ACL 2024 · Figure 1 · Special](https://aclanthology.org/2024.acl-long.607/) · [PDF 原页](https://aclanthology.org/2024.acl-long.607.pdf#page=2)

![多轮生成时，哪一步发生了回退？](../gallery/verify.png)

Jun Zhang, Jue Wang, Huan Li, Lidan Shou, Ke Chen, Gang Chen, Sharad Mehrotra · ACL · PDF 第 2 页 · © 2024 Association for Computational Linguistics · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 版面裁切

左边用一个窄列交代模型路径，右边每轮占一行。灰色前缀压低旧信息，绿字、带删除线的红字和蓝字分别指向接受、拒绝与验证预测。每行新增部分形成阶梯。

红色删除线保留失败痕迹，下一行的上下文能检验这一轮到底留下了什么。若只展示终稿，读者无法重建回退过程。

<details><summary>绘图与改图提示词</summary>

**绘图**

```text
请根据我提供的真实逐轮记录绘制过程图。每轮一行，重复前缀左对齐并淡化。用不同字形标出保留、撤回和新增内容。左侧只画一次共有流程，右侧配一个短图例。不要虚构中间步骤。交付文字可单独修改的 SVG。
```

**改图**

```text
把我图里多次出现的流程框合并为一列，保留每轮原始内容及顺序。给撤回项加删除线，让它在灰度下也能识别。核对每行被保留的内容是否进入下一行，对不上就报告轮次，不改记录或正文。
```

</details>

[两种架构，差别在哪条边？](layers.md) · [八条候选路径，怎样突出两条？](experts.md) · [两阶段计算如何交接？](phases.md) · [多轮生成时，哪一步发生了回退？](verify.md) · [节省的显存去了哪里，精度如何？](memory.md) · [瓶颈随批大小怎样变化？](kernels.md) · [怎样把两个指标放进一张宽表？](capacity.md) · [ACL 2024 全部分册](../browse/ACL-2024/01.md)
