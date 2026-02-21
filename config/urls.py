from django.urls import path

from snowflake_app import views

urlpatterns = [
    path("", views.home, name="home"),
    path("create-table/", views.create_table, name="create-table"),
    path("create-procedure/", views.create_procedure, name="create-procedure"),
    path("call-procedure/", views.call_procedure, name="call-procedure"),
]
