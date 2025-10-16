from django.urls import path

from . import views

urlpatterns = [
    path("", views.aggregation_list_completed_queries, name="baseview"),
    path("aggregation/creation", views.aggregation_query_creation_view, name="aggregation_query_creation_view"),
    path("aggregation/results", views.aggregation_results_view_old, name="aggregation_results_view"),
    # Loads Data Sources when executed (if not already done)
    path("load_datasources/", views.load_datasources_page, name="load_datasources"),
    path("view_aggregation/<str:id>", views.aggregation_results_view, name="aggregation_results_view"),
    path("view_timeline/<str:id>", views.timeline_view, name="aggregation_timeline_view"),
]