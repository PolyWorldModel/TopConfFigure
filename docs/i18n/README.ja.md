[English](../../README.md) · [简体中文](../../docs/i18n/README.zh-CN.md) · **日本語** · [한국어](../../docs/i18n/README.ko.md)

<h1 align="center">TopConfFigure</h1>

<p align="center"><strong>トップ国際会議の論文図を、あなたの AI アシスタントのお手本に。</strong></p>

<p align="center"><strong>AI による作例</strong></p>

[![マルチスケール視覚エンコーダー](../../docs/encoder.svg)](../../docs/encoder.svg)

<p align="center"><em>マルチスケール視覚エンコーダー</em> · <a href="../../docs/encoder.svg">編集可能な SVG</a> · <a href="https://arxiv.org/abs/2312.00968">構図の参考</a></p>

<table><tr><td width="61%" align="center"><a href="../../docs/exploration.svg"><img width="100%" src="../../docs/exploration.svg" alt="複数ロボットによる協調探索"></a><br><strong>複数ロボットによる協調探索</strong> · <a href="../../docs/exploration.svg">SVG</a> · <a href="https://arxiv.org/abs/2407.14931">構図の参考</a></td><td width="39%" align="center"><a href="../../docs/accuracy.svg"><img width="100%" src="../../docs/accuracy.svg" alt="計算量と正解率 (サンプルデータ)"></a><br><strong>計算量と正解率 (サンプルデータ)</strong> · <a href="../../docs/accuracy.svg">SVG</a> · <a href="https://arxiv.org/abs/2502.20087">構図の参考</a></td></tr></table>

<p align="center"><strong>図表 3,267 点 · 専用プロンプト 6,534 件 · 国際会議 7 件 · 2023–2027</strong></p>

各図の構図、配色、視覚的な階層、伝え方を解説。AI アシスタントがその工夫を応用して、論文図を作成・改善します。

**リンクを添えて AI エージェントにひと言**

> このリポジトリの使い方を覚えて、今後、論文の図を作るときに活用してください。

## 国際会議の論文から選んだ図 12 点

| [![学習したモデルをどこで使うか](../../gallery/2026/ICLR/a5e00b759e6b.png)](https://arxiv.org/abs/2602.00737)<br>[ICLR 2026](https://arxiv.org/abs/2602.00737) · [解説](../../browse/ICLR-2026/01.md) | [![クラス別件数から局所分布をたどる](../../gallery/2025/CVPR/0150ce467c18.png)](https://arxiv.org/abs/2503.06457)<br>[CVPR 2025](https://arxiv.org/abs/2503.06457) · [解説](../../browse/CVPR-2025/01.md) | [![同じモデルを二組の指標で比べる](../../gallery/2024/ICLR/1f4343db09a1.png)](https://arxiv.org/abs/2310.02255)<br>[ICLR 2024](https://arxiv.org/abs/2310.02255) · [解説](../../browse/ICLR-2024/01.md) |
| :---: | :---: | :---: |
| [![反復する除去処理から二色の融合層へ](../../gallery/2024/NeurIPS/e6b8f5f18563.png)](https://arxiv.org/abs/2406.08773)<br>[NeurIPS 2024](https://arxiv.org/abs/2406.08773) · [解説](../../browse/NeurIPS-2024/01.md) | [![四つのヒートマップで尺度を共有する](../../gallery/2024/CVPR/cf78bce36ddf.png)](https://arxiv.org/abs/2403.02241)<br>[CVPR 2024](https://arxiv.org/abs/2403.02241) · [解説](../../browse/CVPR-2024/01.md) | [![長い処理で戻り矢印をどこに通すか](../../gallery/2026/NeurIPS/1b8702bf7a9c.png)](https://arxiv.org/abs/2605.19338)<br>[NeurIPS 2026](https://arxiv.org/abs/2605.19338) · [解説](../../browse/NeurIPS-2026/01.md) |
| [![同じマスを異なる軸で読む](../../gallery/2026/CVPR/7e51ff09094f.png)](https://arxiv.org/abs/2603.03960)<br>[CVPR 2026](https://arxiv.org/abs/2603.03960) · [解説](../../browse/CVPR-2026/01.md) | [![どの層を飛ばし、どの層を再利用するか](../../gallery/2026/ICML/102253c978fe.png)](https://proceedings.mlr.press/v306/li26cq.html)<br>[ICML 2026](https://proceedings.mlr.press/v306/li26cq.html) · [解説](../../browse/ICML-2026/01.md) | [![三つの微調整法はどの辺が違うか](../../gallery/2025/ICML/040fa17789f4.png)](https://proceedings.mlr.press/v267/zhang25au.html)<br>[ICML 2025](https://proceedings.mlr.press/v267/zhang25au.html) · [解説](../../browse/ICML-2025/01.md) |
| [![学習中の揺れと最終的な差を分ける](../../gallery/2025/NeurIPS/901ccd127de3.png)](https://arxiv.org/abs/2508.13144)<br>[NeurIPS 2025](https://arxiv.org/abs/2508.13144) · [解説](../../browse/NeurIPS-2025/01.md) | [![三つの環境変化を横に並べる](../../gallery/2024/ICML/ea35c30614ba.png)](https://proceedings.mlr.press/v235/luo24d.html)<br>[ICML 2024](https://proceedings.mlr.press/v235/luo24d.html) · [解説](../../browse/ICML-2024/01.md) | [![選好データはどこで学習に使われるか](../../gallery/2025/ICLR/898dfb875008.png)](https://arxiv.org/abs/2406.04412)<br>[ICLR 2025](https://arxiv.org/abs/2406.04412) · [解説](../../browse/ICLR-2025/01.md) |

画像を選ぶと原論文、解説を選ぶと著者を明記した中国語の分冊が開きます。図は CC BY 4.0 に基づく切り出しです。各言語のプロンプトはギャラリーでご覧ください。

[ダウンロード手順](../../docs/USAGE.md) · [共通プロンプト（中国語）](../../prompts.md)

## 冒頭の図ができるまで

> 同じ山の画像から局所的な細部と全体の文脈を抽出し、交差注意で融合して空間特徴マップを得る流れを編集可能な図にしてください。

AI は参考図のトークンの色分けを応用し、山頂の細部をオレンジ、全景を青で表現しました。山の絵はオリジナルのベクター図です。注意の接続と特徴量は模式的に示しています。

<details><summary>構図の参考 · CVPR 2024 · Figure 1</summary>

[![Omni-SMoLA: Boosting Generalist Multimodal Models with Soft Mixture of Low-rank Experts](../../gallery/2024/CVPR/99783f72006d.png)](https://arxiv.org/abs/2312.00968)

Jialin Wu, Xia Hu, Yaqing Wang, Bo Pang, Radu Soricut · [Omni-SMoLA: Boosting Generalist Multimodal Models with Soft Mixture of Low-rank Experts](https://arxiv.org/abs/2312.00968) · [CVPR 2024 · Figure 1](https://arxiv.org/abs/2312.00968) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

[解説](../../browse/CVPR-2024/01.md)

</details>

## 会議別の収録数

| 会議 | 2023 | 2024 | 2025 | 2026 | 2027 | 合計 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ICLR | [15](../../browse/ICLR-2023/01.md) | [151](../../browse/ICLR-2024/01.md) | [334](../../browse/ICLR-2025/01.md) | [211](../../browse/ICLR-2026/01.md) | [406](../../browse/ICLR-2027/01.md) | 1117 |
| ICML | [35](../../browse/ICML-2023/01.md) | [207](../../browse/ICML-2024/01.md) | [267](../../browse/ICML-2025/01.md) | [353](../../browse/ICML-2026/01.md) | — | 862 |
| NeurIPS | [36](../../browse/NeurIPS-2023/01.md) | [186](../../browse/NeurIPS-2024/01.md) | [259](../../browse/NeurIPS-2025/01.md) | [373](../../browse/NeurIPS-2026/01.md) | — | 854 |
| CVPR | [6](../../browse/CVPR-2023/01.md) | [56](../../browse/CVPR-2024/01.md) | [64](../../browse/CVPR-2025/01.md) | [68](../../browse/CVPR-2026/01.md) | — | 194 |
| ACL | [61](../../browse/ACL-2023/01.md) | [50](../../browse/ACL-2024/01.md) | [81](../../browse/ACL-2025/01.md) | [15](../../browse/ACL-2026/01.md) | — | 207 |
| EMNLP | — | [5](../../gallery/pruning.md) | — | — | — | 5 |
| AAAI | [5](../../browse/AAAI-2023/01.md) | [7](../../browse/AAAI-2024/01.md) | [15](../../browse/AAAI-2025/01.md) | [1](../../browse/AAAI-2026/01.md) | — | 28 |
| 合計 | 158 | 662 | 1020 | 1021 | 406 | **3267** |

図表の点数を集計しています。数字から該当の分冊を開けます。発表区分は受賞を意味しません。 年は会議の開催年です。採択論文の投稿版やプレプリントを使った場合、図番号とページは記載の版に対応します。 ACL の合計には、本会議と区別して Findings と明記した図表が 94 点含まれます。

## 読者の疑問から設計を選ぶ

- **構造の違いは？** — ネットワーク構造 · 構造の比較 · グラフと幾何
- **処理の流れは？** — アルゴリズムの流れ · 学習と推論 · エージェント間のやり取り · 手法と過程
- **何を測ったか？** — タスクの説明 · 実験と分析 · 複数指標の比較 · 実験結果
- **何を優先したか？** — 資源と性能 · 分布と散布図 · 学習と収束
- **群をどう比べるか？** — ヒートマップ · レーダーチャート · 論文の表

## 選定基準

具体的な工夫を説明でき、関係が読み取れ、出典を追跡できる図を選びます。再配布の条件が不明なものや公開に適さないものは除きます。

[選定基準](../../docs/CURATION.md)

## プロンプトの使い方

新規作図には手法とデータを、修正には編集可能な元ファイル、図注、本文の該当箇所を添えます。変更しないラベル、数値、関係を指定し、利用する作図ツールで実行した後、掲載時の大きさで確認してください。ギャラリー内で画像生成は行いません。

README、操作画面、厳選した 12 例は英・中・日・韓の4言語に対応しています。残りの 3255 例の解説とプロンプト、Markdown 分冊は中国語です。

<details><summary>エージェントの設定とコマンド</summary>

[機械可読マニフェスト](../../agent.json) · [操作ガイド](../../AGENT_GUIDE.md)

ライブラリを覚えるだけの依頼なら、まず一例を開き、いつ利用するかを伝えます。保存が許可された環境でのみ参照先を記録し、次のセッションで利用できるかを明示してください。

読み取り専用の場合は agent.json で用途を選び、対応する JSON の最初のページを開きます。画像と解説を確認し、draw または revise を使います。インストールやブラウザ、モデル用の鍵は不要です。

信頼できるローカルコピーでは、ルートから Python 3.10 以上で次の例を実行できます。ID は選んだ図に置き換え、修正には revise を使います。

```sh
python -B scripts/agent.py describe
python -B scripts/agent.py search "one scale for four heatmaps" --lang ja
python -B scripts/agent.py get cf78bce36ddf --mode draw --lang ja
```

編集可能な成果物、出典、検証結果を返します。ラベル、接続、数値と描画結果を確認し、画像を開けない場合や描画できない場合は未検証の箇所を明記します。

</details>

## 権利表示と引用

コードには MIT ライセンス、独自に作成した文書とプロンプトには [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) を適用します。論文の図表には各出典のライセンスが適用されます。

図を参照・再利用する際は原論文を引用し、著者、使用した版、図番号、ライセンス、変更点を記載してください。本ライブラリを利用した場合は別途引用できます。第三者の素材には異なる条件が適用される場合があります。

[LICENSE](../../LICENSE) · [画像の権利と削除](../../docs/IMAGE_RIGHTS.md) · [CITATION.cff](../../CITATION.cff)

## 提案・訂正・フィードバック

推薦時には論文の URL、図番号、解決する表現上の課題を添えてください。訂正時には項目、根拠、修正案を明記します。公開後は Issues をご利用ください。未公開原稿や個人情報は投稿しないでください。
