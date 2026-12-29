<p align="center"><img src="../assets/monitor.png" width="112" alt="ZellijMonitor"></p>

# ZellijMonitor

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · **日本語** · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 概要

ZellijMonitor は模擬エージェントのツール呼び出し、結果、p95 レイテンシ、トークン、推定コストを分析します。エージェント・ツール・結果で絞り込めます。データと料金は例示であり、ライブ SDK、実際のツール実行、本番監視はありません。

**Python 3.12 · Streamlit · SQLite**

![ZellijMonitor — プロジェクト概要](../assets/desktop-light.png)

## 使い方・デモ

- [ブラウザ版デモを開く](https://abdelbarakh.github.io/ZellijMonitor/app/)
- [完全な技術ドキュメント](../README.md)

**Python 3.12 · macOS / Linux / Windows**

リポジトリのルートディレクトリで実行します：

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell alternative: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## ライセンス

[MIT](../LICENSE)

---

この日本語版は英語の完全なドキュメントを補足する紹介です。インストール、構成、テスト、セキュリティ上の制約、最新の変更は英語 README を参照してください。

[英語ドキュメント](../README.md)
