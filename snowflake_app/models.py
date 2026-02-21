"""
サンプル用のモデル定義。
マイグレーションで Snowflake にテーブルを作る場合と、
cursor で Raw SQL でテーブルを作る場合の両方を学べるようにしています。
"""
from django.db import models


class SampleLog(models.Model):
    """
    Snowflake 上のサンプルテーブル（cursor で CREATE TABLE する場合は
    このスキーマに合わせた SQL を snowflake_services で発行しています）。
    """
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "sample_log"
        managed = False  # 本サンプルでは cursor で CREATE TABLE するためマイグレーションで作らない
