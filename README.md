# Django × Snowflake サンプル

Django から **django-snowflake** で Snowflake に接続し、**connection.cursor()** で Raw SQL を発行してテーブル・ストアドプロシージャの作成・実行を行うサンプルです。

## 前提

- Python 3.10+
- Snowflake のアカウント（Warehouse / Database / Schema が利用可能なこと）

## セットアップ

### 仮想環境で動かす

```bash
cd django_snowflake_sample

# 仮想環境の作成と有効化
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt

# 環境変数（Snowflake 接続情報）
cp env.example .env
# .env を編集し、SNOWFLAKE_ACCOUNT / USER / PASSWORD / WAREHOUSE 等を設定
```

有効化されているときはプロンプト先頭に `(.venv)` と出ます。作業後は `deactivate` で抜けられます。

**direnv を使う場合**: このディレクトリに入ると自動で `.venv` が有効化されます。初回は `.venv` 作成後に `direnv allow` を実行してください。

## 導線

### 1. Web（開発サーバー）

```bash
python manage.py runserver
```

ブラウザで http://127.0.0.1:8000/ を開き、以下を順に試せます。

- **テーブル作成** … `CREATE TABLE sample_log` を cursor で実行
- **プロシージャ作成** … `CREATE PROCEDURE sample_hello`, `sample_log_message` を cursor で実行
- **プロシージャ実行** … `CALL sample_hello('World')`（クエリ `?name=xxx` で名前指定可）

### 2. 管理コマンド（CLI）

同じ処理をコマンドラインから実行できます。

```bash
# テーブル作成
python manage.py snowflake_create_table

# プロシージャ作成
python manage.py snowflake_create_procedure

# プロシージャ実行（挨拶）
python manage.py snowflake_call_procedure --name "Taro"

# プロシージャ実行（sample_log に INSERT）
python manage.py snowflake_call_procedure --log "テストメッセージ"
```

## 構成と学びのポイント

| 役割 | ファイル | 内容 |
|------|----------|------|
| 接続設定 | `config/settings.py` | `DATABASES` に `ENGINE: django_snowflake` を指定 |
| Raw SQL 実行 | `snowflake_app/snowflake_services.py` | `connection.cursor()` で `CREATE TABLE` / `CREATE PROCEDURE` / `CALL` を発行 |
| Web 導線 | `snowflake_app/views.py` | 上記サービスを呼び出すビュー |
| CLI 導線 | `snowflake_app/management/commands/snowflake_*.py` | 同じサービスを呼び出す管理コマンド |

Django の ORM にはプロシージャ用の API がないため、**cursor で生 SQL を書く**形にしています。テーブル作成も「Django から Snowflake のリソースを生成する」例として、同じく cursor で `CREATE TABLE` を実行しています。

## 作成される Snowflake リソース

- **テーブル**: `sample_log`（id, message, created_at）
- **プロシージャ**
  - `sample_hello(name VARCHAR)` … `'Hello, ' || name` を返す
  - `sample_log_message(msg VARCHAR)` … `sample_log` に 1 行 INSERT し、戻り値で確認

## 注意

- `.env` は git に含めず、本番では適切にシークレット管理してください。
- 実際の Snowflake では Warehouse の起動や権限（CREATE TABLE / CREATE PROCEDURE 等）が必要です。
