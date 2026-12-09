# 課題管理アプリ

## 概要
課題や提出物の締切日、重要度、進捗状況を管理するWebアプリケーションです。

## 開発目的
Python・Djangoの学習を目的として開発しました。
ログイン機能やデータベースを利用したCRUD処理を実装しています。

## 使用技術
- Python
- Django
- SQLite
- HTML / CSS

## 主な機能
- ユーザー登録・ログイン・ログアウト
- 課題の新規登録
- 課題一覧の表示
- 課題の編集・削除
- 締切日・重要度・メモの管理

## 起動方法

1. リポジトリをクローンする

2. 仮想環境を作成する

```powershell
python -m venv sc_env
```

3. 仮想環境を有効にする

```powershell
.\sc_env\Scripts\Activate.ps1
```

4. 必要なライブラリをインストールする

```powershell
python -m pip install -r requirements.txt
```

5. `.env` ファイルを作成し、SECRET_KEYを設定する

```text
SECRET_KEY=任意の秘密鍵
```

6. データベースを準備する

```powershell
python manage.py migrate
```

7. サーバーを起動する

```powershell
python manage.py runserver
```
