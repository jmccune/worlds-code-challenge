import uuid
from datetime import datetime, timezone

from django.db import models

# Note: This is an effective cache/capture of data we've read from the server for visualization
#   The gql server remains the authoritative source of truth for the data.

class Datasource(models.Model):
    gql_id = models.UUIDField(default=uuid.uuid4,unique=True, db_index=True)
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=200)
    zones = models.CharField(max_length=200)
    capture_date = models.DateTimeField("date captured into our local db")

    def __str__(self):
        return f"Datasource: {self.gql_id} {self.name} type: {self.type} zones: {self.zones}"


class Track(models.Model):
    cql_node = models.UUIDField(default=uuid.uuid4, editable=False)
    datasource_id = models.UUIDField(default=uuid.uuid4, db_index=False)
    video_url = models.CharField(max_length=200, null=True)
    tag = models.CharField(max_length=200,null=True)
    start_time = models.DateTimeField("date captured into our local db", db_index=True,
                                     null=True)
    end_time = models.DateTimeField("date captured into our local db",null=True)
    num_detections = models.IntegerField(null=True)
    aggregation_query = models.ForeignKey("AggregationQuery", on_delete=models.CASCADE, db_index=True, null=True, related_name="tracks")

    def __str__(self):
        return f"Track: {self.cql_node}  {self.tag} {self.start_time} {self.end_time} {self.num_detections}"

class AggregationQuery(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200, null=False)
    parameters = models.JSONField()
    start_time = models.DateTimeField("date query started",null=True)
    end_time = models.DateTimeField("date completed", null=True)
    result = models.JSONField(default=None, null=True)

    def __str__(self):
        return f"AggregationQuery: {self.name} {self.parameters}"