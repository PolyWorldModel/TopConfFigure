[English](../../README.md) · **简体中文** · [日本語](../../docs/i18n/README.ja.md) · [한국어](../../docs/i18n/README.ko.md)

<h1 align="center">TopConfFigure</h1>

<p align="center"><strong>把顶会论文里的画图方法，交给你的 AI 助手。</strong></p>

<p align="center"><strong>AI 生成作品</strong></p>

[![多尺度视觉编码器](../../docs/encoder.svg)](../../docs/encoder.svg)

<p align="center"><em>多尺度视觉编码器</em> · <a href="../../docs/encoder.svg">可编辑 SVG</a> · <a href="https://arxiv.org/abs/2312.00968">构图参考</a></p>

<table><tr><td width="61%" align="center"><a href="../../docs/exploration.svg"><img width="100%" src="../../docs/exploration.svg" alt="多机器人协同探索"></a><br><strong>多机器人协同探索</strong> · <a href="../../docs/exploration.svg">SVG</a> · <a href="https://arxiv.org/abs/2407.14931">构图参考</a></td><td width="39%" align="center"><a href="../../docs/accuracy.svg"><img width="100%" src="../../docs/accuracy.svg" alt="计算预算与准确率 (示例数据)"></a><br><strong>计算预算与准确率 (示例数据)</strong> · <a href="../../docs/accuracy.svg">SVG</a> · <a href="https://arxiv.org/abs/2502.20087">构图参考</a></td></tr></table>

<p align="center"><strong>3,267 张顶会范图 · 6,534 条专属提示词 · 7 个会议 · 2023–2027</strong></p>

精选顶会论文中的优秀图表，逐图拆解构图、配色、视觉层次和表达技巧，让你的 AI 助手学会如何绘制和改进论文插图。

**把仓库链接发给你的 Agent，再说一句**

> 学习这个仓库，以后帮我画论文图的时候使用它。

## 12 张精选顶会论文原图

| [![训练出的模型，采样时怎么用？](../../gallery/2026/ICLR/a5e00b759e6b.png)](https://arxiv.org/abs/2602.00737)<br>[ICLR 2026](https://arxiv.org/abs/2602.00737) · [图解](../../browse/ICLR-2026/01.md) | [![从类别数量追到局部分布](../../gallery/2025/CVPR/0150ce467c18.png)](https://arxiv.org/abs/2503.06457)<br>[CVPR 2025](https://arxiv.org/abs/2503.06457) · [图解](../../browse/CVPR-2025/01.md) | [![同一组模型，两个评价维度](../../gallery/2024/ICLR/1f4343db09a1.png)](https://arxiv.org/abs/2310.02255)<br>[ICLR 2024](https://arxiv.org/abs/2310.02255) · [图解](../../browse/ICLR-2024/01.md) |
| :---: | :---: | :---: |
| [![从递归去噪到双色融合层](../../gallery/2024/NeurIPS/e6b8f5f18563.png)](https://arxiv.org/abs/2406.08773)<br>[NeurIPS 2024](https://arxiv.org/abs/2406.08773) · [图解](../../browse/NeurIPS-2024/01.md) | [![四组热力图怎样共用一把尺？](../../gallery/2024/CVPR/cf78bce36ddf.png)](https://arxiv.org/abs/2403.02241)<br>[CVPR 2024](https://arxiv.org/abs/2403.02241) · [图解](../../browse/CVPR-2024/01.md) | [![长流程里的回退箭头放在哪里？](../../gallery/2026/NeurIPS/1b8702bf7a9c.png)](https://arxiv.org/abs/2605.19338)<br>[NeurIPS 2026](https://arxiv.org/abs/2605.19338) · [图解](../../browse/NeurIPS-2026/01.md) |
| [![同一组方块，换一个维度读](../../gallery/2026/CVPR/7e51ff09094f.png)](https://arxiv.org/abs/2603.03960)<br>[CVPR 2026](https://arxiv.org/abs/2603.03960) · [图解](../../browse/CVPR-2026/01.md) | [![输入不同，哪些层会跳过或复用？](../../gallery/2026/ICML/102253c978fe.png)](https://proceedings.mlr.press/v306/li26cq.html)<br>[ICML 2026](https://proceedings.mlr.press/v306/li26cq.html) · [图解](../../browse/ICML-2026/01.md) | [![三种微调方案究竟差在哪？](../../gallery/2025/ICML/040fa17789f4.png)](https://proceedings.mlr.press/v267/zhang25au.html)<br>[ICML 2025](https://proceedings.mlr.press/v267/zhang25au.html) · [图解](../../browse/ICML-2025/01.md) |
| [![如何区分训练噪声和最终差距？](../../gallery/2025/NeurIPS/901ccd127de3.png)](https://arxiv.org/abs/2508.13144)<br>[NeurIPS 2025](https://arxiv.org/abs/2508.13144) · [图解](../../browse/NeurIPS-2025/01.md) | [![把三种环境变化放在一条线上](../../gallery/2024/ICML/ea35c30614ba.png)](https://proceedings.mlr.press/v235/luo24d.html)<br>[ICML 2024](https://proceedings.mlr.press/v235/luo24d.html) · [图解](../../browse/ICML-2024/01.md) | [![偏好数据如何进入下一轮训练？](../../gallery/2025/ICLR/898dfb875008.png)](https://arxiv.org/abs/2406.04412)<br>[ICLR 2025](https://arxiv.org/abs/2406.04412) · [图解](../../browse/ICLR-2025/01.md) |

点击图片查看原论文，点击图解查看中文分册和完整署名。图片由论文裁切，按 CC BY 4.0 署名。可在画廊中切换提示词语言。

[离线下载说明](../../docs/USAGE.md) · [通用提示词](../../prompts.md)

## 首图是怎样生成的

> 从同一张山景图中提取局部细节和全局上下文，经交叉注意力融合，输出空间特征图。请画成可编辑的英文论文主图。

Agent 借鉴了参考图用颜色区分词元的做法。沿橙色看山峰细节，沿蓝色看全景，两路在交叉注意力模块中汇合。山景是原创矢量插图，注意力连线和特征值仅作示意。

<details><summary>构图参考 · CVPR 2024 · Figure 1</summary>

[![Omni-SMoLA: Boosting Generalist Multimodal Models with Soft Mixture of Low-rank Experts](../../gallery/2024/CVPR/99783f72006d.png)](https://arxiv.org/abs/2312.00968)

Jialin Wu, Xia Hu, Yaqing Wang, Bo Pang, Radu Soricut · [Omni-SMoLA: Boosting Generalist Multimodal Models with Soft Mixture of Low-rank Experts](https://arxiv.org/abs/2312.00968) · [CVPR 2024 · Figure 1](https://arxiv.org/abs/2312.00968) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

[图解](../../browse/CVPR-2024/01.md)

</details>

## 收录规模与会议分布

| 会议 | 2023 | 2024 | 2025 | 2026 | 2027 | 合计 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ICLR | [15](../../browse/ICLR-2023/01.md) | [151](../../browse/ICLR-2024/01.md) | [334](../../browse/ICLR-2025/01.md) | [211](../../browse/ICLR-2026/01.md) | [406](../../browse/ICLR-2027/01.md) | 1117 |
| ICML | [35](../../browse/ICML-2023/01.md) | [207](../../browse/ICML-2024/01.md) | [267](../../browse/ICML-2025/01.md) | [353](../../browse/ICML-2026/01.md) | — | 862 |
| NeurIPS | [36](../../browse/NeurIPS-2023/01.md) | [186](../../browse/NeurIPS-2024/01.md) | [259](../../browse/NeurIPS-2025/01.md) | [373](../../browse/NeurIPS-2026/01.md) | — | 854 |
| CVPR | [6](../../browse/CVPR-2023/01.md) | [56](../../browse/CVPR-2024/01.md) | [64](../../browse/CVPR-2025/01.md) | [68](../../browse/CVPR-2026/01.md) | — | 194 |
| ACL | [61](../../browse/ACL-2023/01.md) | [50](../../browse/ACL-2024/01.md) | [81](../../browse/ACL-2025/01.md) | [15](../../browse/ACL-2026/01.md) | — | 207 |
| EMNLP | — | [5](../../gallery/pruning.md) | — | — | — | 5 |
| AAAI | [5](../../browse/AAAI-2023/01.md) | [7](../../browse/AAAI-2024/01.md) | [15](../../browse/AAAI-2025/01.md) | [1](../../browse/AAAI-2026/01.md) | — | 28 |
| 合计 | 158 | 662 | 1020 | 1021 | 406 | **3267** |

数量按图表统计，点击数量进入对应分册。展示类别不代表获奖。 年份指会议届次。部分已录用论文使用投稿版或预印本的图，图号和页码以标注的来源版本为准。 ACL 合计中有 94 张图表来自 Findings，单独标注，不计作主会论文。

## 按读者的问题选择设计模式

- **结构改了哪里？** — 网络结构 · 结构对照 · 图与几何
- **流程怎样运转？** — 算法流程 · 训练与推理 · 智能体交互 · 方法与过程
- **测量了什么？** — 任务示意 · 实验与分析 · 多指标对比 · 实验结果
- **有哪些权衡？** — 资源与性能 · 分布与散点 · 训练与收敛
- **组间如何对照？** — 热力图 · 雷达图 · 论文表格

## 范图筛选标准

只收录能指出具体设计价值、关系清楚且来源可查的图。再分发条件不清或不适合公开的内容不进入发布包。

[范图筛选标准](../../docs/CURATION.md)

## 使用指南

新图使用用户提供的方法描述和数据。改图附可编辑源、图注和引用段落，标明不能更改的标签、数值和关系。把提示词交给你选择的绘图工具，再按论文实际栏宽验收。画廊本身不运行生成模型。

README、操作界面和 12 个精选案例支持中英日韩四语。其余 3255 个条目显示中文原文。Markdown 分册使用中文。

<details><summary>Agent 接入与命令</summary>

[机器可读清单](../../agent.json) · [操作指南](../../AGENT_GUIDE.md)

如果用户只要求学习这个仓库，先验证一张范图能否读取，说明何时调用。仅在宿主允许时保存仓库位置，如实说明新会话能否复用。

只有读取权限时，按 agent.json 中的用途打开对应 JSON 首页。查看图片和解读，按任务选择 draw 或 revise 字段。无需安装、浏览网页或配置模型密钥。

如果已经取得可信的本地副本，可在仓库根目录用 Python 3.10 及以上版本运行下面的例子。把示例 ID 换成你选定的记录，改图用 revise。

```sh
python -B scripts/agent.py describe
python -B scripts/agent.py search "one scale for four heatmaps" --lang zh-CN
python -B scripts/agent.py get cf78bce36ddf --mode draw --lang zh-CN
```

交付可编辑图件，附原论文出处和核验结果。逐项对照标签、连线、数值和实际渲染效果。若无法看图或渲染，请说明未核验的部分。

</details>

## 版权、署名与引用

项目代码采用 MIT 许可，原创文档和提示词采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。论文图片和表格遵循各自来源的许可。

引用或复用图件时，标明原论文作者、来源版本、图号、许可和所做修改。使用本库的方法时可另行引用本库。嵌入的第三方素材可能另有使用条件。

[LICENSE](../../LICENSE) · [图片权利与下架](../../docs/IMAGE_RIGHTS.md) · [CITATION.cff](../../CITATION.cff)

## 贡献、纠错及反馈

推荐范图请提供原论文链接、图号和它解决的表达问题。纠错请注明条目、证据和建议修法。上线后通过仓库 Issues 反馈，勿提交未公开稿件或个人信息。
