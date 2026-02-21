"""
Snowflake のテーブル・プロシージャ操作の導線（Web）です。
管理コマンドでも同じ操作ができます。
"""
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from . import snowflake_services

RESULT_TEMPLATE = "snowflake_app/result.html"


def home(request: HttpRequest) -> HttpResponse:
    """トップ: 各操作へのリンク"""
    return render(request, "snowflake_app/home.html")


def create_table(request: HttpRequest) -> HttpResponse:
    """テーブル作成（cursor で CREATE TABLE）"""
    try:
        snowflake_services.create_sample_table()
        message = "テーブル sample_log を作成しました。"
    except Exception as e:
        message = f"エラー: {e}"
    return render(request, RESULT_TEMPLATE, {"message": message})


def create_procedure(request: HttpRequest) -> HttpResponse:
    """プロシージャ作成（cursor で CREATE PROCEDURE）"""
    try:
        snowflake_services.create_hello_procedure()
        snowflake_services.create_log_message_procedure()
        message = "プロシージャ sample_hello と sample_log_message を作成しました。"
    except Exception as e:
        message = f"エラー: {e}"
    return render(request, RESULT_TEMPLATE, {"message": message})


def call_procedure(request: HttpRequest) -> HttpResponse:
    """プロシージャ実行（cursor で CALL）"""
    name = request.GET.get("name", "World")
    try:
        result = snowflake_services.call_hello_procedure(name=name)
        message = f"実行結果: {result}"
    except Exception as e:
        message = f"エラー: {e}"
    return render(request, RESULT_TEMPLATE, {"message": message})
