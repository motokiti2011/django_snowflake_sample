"""
Snowflake のテーブル・プロシージャを cursor（Raw SQL）で操作するサービスです。
Django ORM にはプロシージャ用メソッドがないため、connection.cursor() で生 SQL を発行します。
"""
from django.db import connection

# サンプルで使用するテーブル名・プロシージャ名
TABLE_NAME = "sample_log"
PROCEDURE_NAME = "sample_hello"
PROCEDURE_NAME_LOG = "sample_log_message"


def create_sample_table():
    """
    Snowflake に sample_log テーブルを Raw SQL で作成します。
    """
    sql = f"""
    CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
        id INT AUTOINCREMENT,
        message VARCHAR(255),
        created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
        PRIMARY KEY (id)
    )
    """
    with connection.cursor() as cursor:
        cursor.execute(sql)
    return True


def create_hello_procedure():
    """
    引数で受け取った名前に対して挨拶を返すストアドプロシージャを作成します。
    """
    # Snowflake Scripting: 引数は :arg_name で参照
    sql = f"""
    CREATE OR REPLACE PROCEDURE {PROCEDURE_NAME}(name VARCHAR)
    RETURNS VARCHAR
    LANGUAGE SQL
    AS
    $$
    BEGIN
        RETURN 'Hello, ' || :name || '!';
    END;
    $$
    """
    with connection.cursor() as cursor:
        cursor.execute(sql)
    return True


def create_log_message_procedure():
    """
    sample_log テーブルにメッセージを INSERT するストアドプロシージャを作成します。
    """
    sql = f"""
    CREATE OR REPLACE PROCEDURE {PROCEDURE_NAME_LOG}(msg VARCHAR)
    RETURNS VARCHAR
    LANGUAGE SQL
    AS
    $$
    BEGIN
      INSERT INTO {TABLE_NAME} (message, created_at) VALUES (:msg, CURRENT_TIMESTAMP());
      RETURN 'Inserted: ' || :msg;
    END;
    $$
    """
    with connection.cursor() as cursor:
        cursor.execute(sql)
    return True


def call_hello_procedure(name: str = "World"):
    """
    挨拶プロシージャを CALL で実行し、戻り値を取得します。
    """
    with connection.cursor() as cursor:
        cursor.execute(f"CALL {PROCEDURE_NAME}(%s)", [name])
        row = cursor.fetchone()
    return row[0] if row else None


def call_log_message_procedure(message: str):
    """
    ログメッセージを INSERT するプロシージャを実行します。
    """
    with connection.cursor() as cursor:
        cursor.execute(f"CALL {PROCEDURE_NAME_LOG}(%s)", [message])
        row = cursor.fetchone()
    return row[0] if row else None
