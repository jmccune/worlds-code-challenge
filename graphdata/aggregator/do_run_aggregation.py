from datetime import datetime, timedelta

from challenge.models import AggregationQuery
from graphdata.aggregator.single_run_aggregator import SingleRunAggregator

count=0

def do_small_verification_run_aggregation():
    time_delta_in_minutes = 1
    page_size = 20
    to_time =  datetime.fromisoformat("2025-10-14T07:01:00.000+00")
    from_time = to_time - timedelta(minutes=time_delta_in_minutes)

    aggregation_query= AggregationQuery()
    aggregation_query.name = "test_aggregation"+str(count)
    aggregation_query.parameters = {
        "$PAGESIZE": page_size,
        "$FROM_TIME": from_time.isoformat(timespec="milliseconds"),
        "$TO_TIME": to_time.isoformat(timespec="milliseconds"),
    }
    aggregation_query.save()

    aggregator = SingleRunAggregator(aggregation_query)
    aggregator.do_query_paging_aggregation()


