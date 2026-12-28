# Using TopConfFigure

Agents start at [agent.json](../agent.json) and the [operating guide](../AGENT_GUIDE.md). The HTML instructions below are for optional visual review.

[English](../README.md) · [简体中文](i18n/README.zh-CN.md) · [日本語](i18n/README.ja.md) · [한국어](i18n/README.ko.md)

## Offline use

**English** — Extract the entire archive. After publication you can also use GitHub’s Code → Download ZIP. Open **index.html** in a browser. Keep catalog.js and gallery/ next to it. Use the language selector at the top or in the detail window. Select a picture, switch between neighbors with the left and right arrows, and press Escape to close. If copying is blocked, copy the selected text manually. Only external links need the network.

**简体中文** — 解压整个压缩包。正式发布后也可从 GitHub 的 Code → Download ZIP 下载。用浏览器打开 **index.html**，保留同级 catalog.js 与 gallery/。在首页或详情中切换语言，左右键切换图片，Esc 关闭。复制受限时手动复制已选文字。外部论文链接需联网。

**日本語** — アーカイブ全体を展開してください。公開後は GitHub の Code → Download ZIP からも取得できます。catalog.js と gallery/ を移動せず、**index.html** をブラウザで開きます。言語は一覧と詳細で変更できます。左右キーで移動し、Esc で閉じます。自動コピーが使えない場合は選択された文章を手動でコピーしてください。外部リンクの閲覧には通信が必要です。

**한국어** — 압축 파일 전체를 풀어 주세요. 공개 후에는 GitHub의 Code → Download ZIP에서도 받을 수 있습니다. catalog.js와 gallery/를 옮기지 말고 브라우저에서 **index.html**을 여세요. 목록과 상세 화면에서 언어를 바꿀 수 있습니다. 방향키로 이동하고 Esc로 닫으세요. 자동 복사가 차단되면 선택된 텍스트를 직접 복사하세요. 외부 링크는 인터넷 연결이 필요합니다.

## Rebuild and check

Use Python 3.10 or newer from the repository root. No server, model key or package installation is needed.

```sh
python -B scripts/build.py
python -B scripts/check.py
python -B scripts/test_gate.py
python -B scripts/test_agent.py
```

Edit figure content in data/figures.json. The language dictionaries in data/interface.json and data/readme.json contain interface labels and editorial copy only. Do not hand-edit agent.json, data/agent/, catalog.js or the generated README and figure pages. A reviewed content change requires an updated integrity record. After rechecking the sources and languages, run `python -B scripts/check.py --record-review` and inspect the resulting diff. Never use that command just to make a failure disappear.

The technical check and negative tests do not authorize publication. The separate `python -B scripts/check.py --release` command also requires final terms and a local approval record for the exact file manifest. Review records and working copies are kept outside the public tree. No workflow deploys this site.
