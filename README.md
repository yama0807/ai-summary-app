# 文章要約Webアプリ（無料版）

Hugging Face の日本語要約モデルを使って、入力した文章を要約する Streamlit アプリです。  
OpenAI API などの有料APIを使わずにローカルで動作します（クレカ不要）。

## デモ
- 文章を入力 → 「要約する」ボタン → 要約結果を表示

## 特徴
- **無料で動作**（OpenAI API 不使用）
- Streamlit によるシンプルなUI
- 文字数カウンター＆入力上限（2000文字）

## 注意点（品質について）
- 使用しているモデルは軽量なため、**短文（1〜2文）だと要約が不自然になったり、事実を補完してしまう**ことがあります。
- 要約モデルはニュース記事などの**ある程度長い文章**で性能を発揮しやすいです。

## 使用技術
- Python
- Streamlit
- transformers / torch
- Hugging Face model: `Zolyer/ja-t5-base-summary`

## セットアップ手順（Windows）
### 1. リポジトリを取得
```bash
git clone https://github.com/yama0807/ai-summary-app.git
cd ai-summary-app
