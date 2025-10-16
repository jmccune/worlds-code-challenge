from django.urls import path

from . import views

urlpatterns = [
    path("", views.baseview, name="baseview"),
    path("aggregation/", views.aggregation_query_generation_view, name="aggregation_query"),
    path("load_datasources/", views.load_datasources_page, name="load_datasources"),
    path("do_aggregation/", views.run_aggregation_query, name="query"),
    path("view_aggregation/<str:id>", views.aggregation_results_view, name="aggregation_results_view"),
    path("view_timeline/<str:id>", views.timeline_view, name="aggregation_timeline_view"),
]