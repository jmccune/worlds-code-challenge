from django.contrib import admin

from challenge.models import Datasource, Track, AggregationQuery

admin.site.register(Datasource)
admin.site.register(Track)
admin.site.register(AggregationQuery)