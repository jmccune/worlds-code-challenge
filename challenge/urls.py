from django.urls import path

from . import views

urlpatterns = [
    path("", views.baseview, name="baseview"),
    path("aggregation/", views.aggregation_query_view, name="aggregation_query"),
    path("load_datasources/", views.load_datasources_page, name="load_datasources"),
    path("do_aggregation/", views.run_aggregation_query, name="query"),
]