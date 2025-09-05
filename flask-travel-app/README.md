# Travel Plan Flask App

このリポジトリは、Flaskを用いて旅行プランの作成・管理・表示を行うWebアプリケーションです。ユーザーは旅行プランを登録し、詳細を閲覧したり、マイページで自分のプランを管理できます。

## ディレクトリ構成

```
flask-travel-app/
├── requirements.txt         # Flask等の必要パッケージ一覧
├── app/
│   ├── SQLite.sql           # SQLite用のDBスキーマ定義SQL
│   ├── app.py               # Flaskアプリのメインロジック
│   ├── database.db          # SQLiteデータベースファイル
│   ├── Untitled-1.py        # 補助的なスクリプト（内容は後述）
│   ├── static/
│   │   ├── css/
│   │   │   ├── 64006.jpg    # サイトで使用する画像
│   │   │   ├── 64012.jpg    # サイトで使用する画像
│   │   │   ├── images1.png  # サイトで使用する画像
│   │   │   └── styles.css   # サイト全体のスタイル定義
│   │   ├── images/          # 追加画像用ディレクトリ
│   │   └── js/              # JavaScript用ディレクトリ
│   └── templates/
│       ├── index.html       # トップページ（旅行プラン一覧表示）
│       ├── mypage.html      # マイページ（ユーザーのプラン管理）
│       ├── plan_detail.html # プラン詳細ページ
│       └── result.html      # プラン作成・編集結果表示
```

## 各ファイルの詳細

### flask-travel-app/requirements.txt
FlaskやSQLiteなど、アプリケーションの動作に必要なPythonパッケージを記載しています。

### flask-travel-app/app/SQLite.sql
旅行プラン管理用のテーブル（例：users, plans, comments等）を定義するSQLスクリプトです。

### flask-travel-app/app/app.py
Flaskアプリのメインファイル。ルーティング、DB操作、テンプレートレンダリングなどWebアプリの全体ロジックを記述しています。

### flask-travel-app/app/database.db
SQLiteのデータベースファイル。ユーザーやプラン情報が保存されます。

### flask-travel-app/app/Untitled-1.py
補助的なスクリプト。DB初期化やテスト用のコードが記載されている可能性があります。

### flask-travel-app/app/static/css/styles.css
Webサイト全体のデザイン・レイアウトを定義するCSSファイルです。

### flask-travel-app/app/static/css/64006.jpg, 64012.jpg, images1.png
サイトで使用する画像ファイルです。旅行プランのイメージや装飾に利用されます。

### flask-travel-app/app/templates/index.html
トップページ。登録済みの旅行プラン一覧を表示します。

### flask-travel-app/app/templates/mypage.html
ユーザーのマイページ。自分の旅行プランの管理・編集ができます。

### flask-travel-app/app/templates/plan_detail.html
旅行プランの詳細情報を表示するページです。

### flask-travel-app/app/templates/result.html
プラン作成・編集後の結果を表示するページです。

## 3行コミット文例
- Flaskアプリの基本構成とルーティングを実装
- SQLiteデータベースとスキーマ定義を追加
- 旅行プラン管理用のテンプレートと静的ファイルを作成

## 推奨リポジトリ名
**flask-travel-planner**

---

このREADME.mdは、プロジェクトの全体像と各ファイルの役割を詳細に説明しています。
