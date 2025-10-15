import json
import datetime
import sys
from array import ArrayType
from typing import Dict, Any, List

from jsonpath_ng import parse

from graphdata.query_pager import PagerHandler, run_query_pager
from graphdata.tmp_result import tmp_result_dict

query_template = """
    query getTracks { 
	tracks(first: $PAGESIZE     	    		     		 
    	   filter: { time: { between: ["$FROM_TIME", "$TO_TIME"] }}
    	   $AFTER
        ) 
    {
        $PAGEINFO
        edges {
  		    node { id, tag, dataSource { id name type }, startTime, endTime 
                detections { timestamp }
            }
        }
    }
}"""

# Example Response (for understanding the jsonPath expressions)
# See file: aggregation_verification_info.json

# Extract main record
node_extraction = parse("$.tracks.edges[*].node")

# All of these are based on the main record extractions (e.g. an array of tracks/nodes)
datasource_extraction = parse("$.[*].dataSource.id")
tag_extraction = parse("$.[*].tag")
detection_extraction = parse("$.[*].detections")


SAFETY_LIMIT = 1000


class Aggregator(PagerHandler):
    def __init__(
        self,
        from_time: datetime.datetime,
        to_time: datetime.datetime,
        filter_terms: Dict[str, List[Any]] | None = None,
    ):
        self.aggregation_data: Dict[str, any] = {
            "pages_processed": 0,
            "records_processed": 0,
            "tracks_processed": 0,
            "tag_counts": {},
            "data_source_counts": {},
            "min_per_track": 1000000,
            "max_per_track": 0,
            "total_detections": 0,
        }
        self.filter_terms = filter_terms
        self.from_time = from_time
        self.to_time = to_time
        self.filter_expressions = {}
        for k, v in filter_terms.items():
            self.filter_expressions[k] = parse(k)

    def process_result(
        self, result_dict: Dict[str, any], has_more: bool
    ) -> bool | None:
        # print(f"PROCESSING RESULTS... {has_more}")
        self.add_to_aggregation(result_dict)
        if self.aggregation_data["pages_processed"] >= SAFETY_LIMIT:
            print(
                f"Processed more than we should have.  Have hit the SAFETY_LIMIT of {SAFETY_LIMIT} records. Concluding aggregation!"
            )
            self.finalize_results()
            print(
                f"Having displayed results, the aggregation is done.  Note: EXCEEDED SAFETY LIMIT"
            )

        if not has_more:
            self.finalize_results()

        return self.aggregation_data["pages_processed"] < SAFETY_LIMIT

    def finalize_results(self):

        self.aggregation_data["avg_detections_per_track"] = (
            self.aggregation_data["total_detections"]
            / self.aggregation_data["tracks_processed"]
        )

        self.display_results()

    def display_results(self):
        print("========== Displaying Results =============")
        print(f"From: {self.from_time}  To: {self.to_time}")
        if self.filter_terms is not None:
            print("Filtering by: ")
            for k, v in self.filter_terms.items():
                print(f"{k}: {v}")
        print("=------------------------------------------")
        print(json.dumps(self.aggregation_data))

    def add_to_aggregation(self, result_dict: Dict[str, any]):
        self.aggregation_data["pages_processed"] += 1
        # print(result_dict)

        # Extract main records
        nodes = [match.value for match in node_extraction.find(result_dict)]
        self.aggregation_data["records_processed"] += len(nodes)

        nodes = self.filter_nodes(nodes)

        self.aggregation_data["tracks_processed"] += len(nodes)
        self.process_filtered_nodes(nodes)

    def process_filtered_nodes(self, nodes):
        data_sources = [match.value for match in datasource_extraction.find(nodes)]
        self.increment_dictionary_counts(
            data_sources, self.aggregation_data["data_source_counts"]
        )

        tags = [match.value for match in tag_extraction.find(nodes)]
        self.increment_dictionary_counts(tags, self.aggregation_data["tag_counts"])

        detections_per_track = [
            match.value for match in detection_extraction.find(nodes)
        ]
        for detections_list in detections_per_track:
            num_detections = len(detections_list)
            if num_detections < self.aggregation_data["min_per_track"]:
                self.aggregation_data["min_per_track"] = num_detections
            if num_detections > self.aggregation_data["max_per_track"]:
                self.aggregation_data["max_per_track"] = num_detections
            self.aggregation_data["total_detections"] += num_detections

    def filter_nodes(self, nodes):
        def apply_filter_expressions(node):
            for k, v in self.filter_terms.items():
                node_value = self.filter_expressions[k].find(node)
                if len(node_value) == 0:
                    return False
                else:
                    node_value = node_value[0].value
                    if node_value not in v:
                        return False
            return True

        return list(filter(apply_filter_expressions, nodes))

    @staticmethod
    def increment_dictionary_counts(array, dictionary):
        for item in array:
            if item not in dictionary:
                dictionary[item] = 1
            else:
                dictionary[item] = dictionary[item] + 1


def gather_aggregation_info(
    page_size: int, from_time: datetime.datetime, minutes: int, data_source_id: str = ""
):
    to_time = from_time + datetime.timedelta(minutes=minutes)
    query_template_with_timescope = (
        query_template.replace("$PAGESIZE", str(page_size))
        .replace("$FROM_TIME", str(from_time.isoformat(timespec="milliseconds")))
        .replace("$TO_TIME", str(to_time.isoformat(timespec="milliseconds")))
    )

    filter_terms: Dict[str, List[Any]] = {
        "$.tag": ["black_and_yellow_vest", "safety_barrier"],
        "$.dataSource.id": ["4ae953d5-d3a6-4f70-8b5a-0873a40f518b"],
    }
    # print(query_template_with_timescope)
    aggregator = Aggregator(from_time, to_time, filter_terms)
    print("Starting query aggregating process")
    run_query_pager(query_template_with_timescope, aggregator)


if __name__ == "__main__":
    try:
        time_delta_in_minutes = 20
        # from_time = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=time_delta_in_minutes)
        # from_time = datetime.datetime.fromisoformat("2025-10-14T07:01:00.000+00") - datetime.timedelta(minutes=time_delta_in_minutes)
        # from_time = datetime.datetime.fromisoformat("2025-10-14T16:00:00.000+00") - datetime.timedelta(minutes=time_delta_in_minutes)
        from_time = datetime.datetime.fromisoformat(
            "2025-09-14T16:00:00.000+00"
        ) - datetime.timedelta(minutes=time_delta_in_minutes)
        gather_aggregation_info(200, from_time, time_delta_in_minutes)
    except:  # catch *all* exceptions
        e = sys.exc_info()[0]
        print(f"Error: {e}")


# For manual regression testing...
if __name__ == "__main2__":
    aggregator = Aggregator(
        from_time=datetime.datetime.now(datetime.timezone.utc),
        to_time=datetime.datetime.now(datetime.timezone.utc)
        + datetime.timedelta(minutes=10),
    )
    aggregator.process_result(tmp_result_dict, False)
    aggregator.display_results()
