"""
Snowflake にストアドプロシージャを Raw SQL で作成する管理コマンドです。
  python manage.py snowflake_create_procedure
"""
from django.core.management.base import BaseCommand

from snowflake_app import snowflake_services


class Command(BaseCommand):
    help = "Snowflake に sample_hello / sample_log_message プロシージャを cursor で作成します"

    def handle(self, *args, **options):
        try:
            snowflake_services.create_hello_procedure()
            snowflake_services.create_log_message_procedure()
            self.stdout.write(
                self.style.SUCCESS("プロシージャ sample_hello と sample_log_message を作成しました。")
            )
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"エラー: {e}"))
