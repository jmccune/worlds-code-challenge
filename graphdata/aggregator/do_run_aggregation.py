from datetime import datetime, timedelta

from challenge.models import AggregationQuery
from graphdata.aggregator.single_run_aggregator import SingleRunAggregator, FILTER_TERMS


def do_general_run_aggregation(job_data):
    aggregation_query = AggregationQuery()
    aggregation_query.name = job_data["queryName"]
    from_time = datetime.fromisoformat(job_data["startTime"]+"+00")
    to_time = from_time + timedelta(minutes=int(job_data["duration"]))
    aggregation_query.parameters = {
        "$PAGESIZE": job_data["pageSize"],
        "$FROM_TIME": from_time.isoformat(timespec="milliseconds"),
        "$TO_TIME": to_time.isoformat(timespec="milliseconds")
    }

    if 'filterTerms' in job_data:
        aggregation_query.parameters[FILTER_TERMS] = job_data["filterTerms"]

    print(f"Saving Aggregation Query: {aggregation_query}")
    aggregation_query.save()

    aggregator = SingleRunAggregator(aggregation_query)
    aggregator.do_query_paging_aggregation()