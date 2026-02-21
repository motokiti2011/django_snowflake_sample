"""
Snowflake のストアドプロシージャを cursor で CALL する管理コマンドです。
  python manage.py snowflake_call_procedure
  python manage.py snowflake_call_procedure --name "Taro"
  python manage.py snowflake_call_procedure --log "テストメッセージ"
"""
from django.core.management.base import BaseCommand

from snowflake_app import snowflake_services


class Command(BaseCommand):
    help = "Snowflake のプロシージャを CALL で実行します（--name または --log を指定）"

    def add_arguments(self, parser):
        parser.add_argument("--name", type=str, default=None, help="sample_hello に渡す名前")
        parser.add_argument("--log", type=str, default=None, help="sample_log_message に渡すメッセージ")

    def handle(self, *args, **options):
        name = options.get("name")
        log_msg = options.get("log")

        if log_msg is not None:
            try:
                result = snowflake_services.call_log_message_procedure(log_msg)
                self.stdout.write(self.style.SUCCESS(f"結果: {result}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"エラー: {e}"))
            return

        try:
            result = snowflake_services.call_hello_procedure(name=name or "World")
            self.stdout.write(self.style.SUCCESS(f"結果: {result}"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"エラー: {e}"))
