import uuid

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
    gql_id = models.UUIDField(default=uuid.uuid4, db_index=True)
    datasource_id = models.UUIDField(default=uuid.uuid4, db_index=False)
    video_url = models.CharField(max_length=200)
    tag = models.CharField(max_length=200)
    start_time = models.DateTimeField("date captured into our local db", db_index=True)
    end_time = models.DateTimeField("date captured into our local db")
    num_detections = models.IntegerField()
    capture_date = models.DateTimeField("date captured into our local db")
    aggregation_query = models.ForeignKey("AggregationQuery", on_delete=models.CASCADE, null=True)

class AggregationQuery(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, db_index=True)
    name = models.CharField(max_length=200, null=False)
    parameters = models.JSONField()
    start_time = models.DateTimeField("date query started")
    end_time = models.DateTimeField("date completed")
    result = models.JSONField(default=None)