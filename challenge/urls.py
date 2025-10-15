from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("load_datasources/", views.load_datasources_page, name="load_datasources"),
]