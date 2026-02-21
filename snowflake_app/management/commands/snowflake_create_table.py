"""
Snowflake にサンプルテーブルを Raw SQL で作成する管理コマンドです。
  python manage.py snowflake_create_table
"""
from django.core.management.base import BaseCommand

from snowflake_app import snowflake_services


class Command(BaseCommand):
    help = "Snowflake に sample_log テーブルを cursor で作成します"

    def handle(self, *args, **options):
        try:
            snowflake_services.create_sample_table()
            self.stdout.write(self.style.SUCCESS("テーブル sample_log を作成しました。"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"エラー: {e}"))
