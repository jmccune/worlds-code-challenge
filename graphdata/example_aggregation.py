import json
import datetime
import sys
from typing import Dict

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

node_extraction = parse('$.tracks.edges[*].node')
type_extraction = parse('$.tracks.edges[*].node.dataSource.type')
tag_extraction = parse('$.tracks.edges[*].node.tag')
detection_extraction = parse('$.tracks.edges[*].node.detections')

SAFETY_LIMIT = 1000

class Aggregator(PagerHandler):
    def __init__(self, from_time: datetime.datetime, to_time: datetime.datetime):
        self.aggregation_data: Dict[str, any] = {
            'pages_processed': 0,
            'records_processed':0,
            'tag_counts': {},
            'data_source_counts':{},
            'min_per_track': 1000000,
            'max_per_track': 0,
            'total_detections': 0
        }
        self.from_time = from_time
        self.to_time = to_time

    def process_result(self, result_dict: Dict[str, any], has_more: bool) -> bool | None:
        #print(f"PROCESSING RESULTS... {has_more}")
        self.add_to_aggregation(result_dict)
        if self.aggregation_data['pages_processed'] >= SAFETY_LIMIT:
            print(f"Processed more than we should have.  Have hit the SAFETY_LIMIT of {SAFETY_LIMIT} records. Concluding aggregation!")
            self.finalize_results()
            print(f"Having displayed results, the aggregation is done.  Note: EXCEEDED SAFETY LIMIT")

        if not has_more:
            self.finalize_results()

        return self.aggregation_data['pages_processed'] < SAFETY_LIMIT

    def finalize_results(self):

        self.aggregation_data['avg_detections_per_track'] =\
            self.aggregation_data['total_detections'] / self.aggregation_data['records_processed']

        self.display_results()


    def display_results(self):
        print("========== Displaying Results =============")
        print(f"From: {self.from_time}  To: {self.to_time}")
        print("=------------------------------------------")
        print(json.dumps(self.aggregation_data))

    def add_to_aggregation(self, result_dict: Dict[str, any]):
        self.aggregation_data['pages_processed'] += 1
        #print(result_dict)

        nodes = [match.value for match in node_extraction.find(result_dict)]
        self.aggregation_data['records_processed'] += len(nodes)

        types = [match.value for match in type_extraction.find(result_dict)]
        self.increment_dictionary_counts(types, self.aggregation_data['data_source_counts'])

        tags  = [match.value for match in tag_extraction.find(result_dict)]
        self.increment_dictionary_counts(tags, self.aggregation_data['tag_counts'])

        detections_per_track = [match.value for match in detection_extraction.find(result_dict)]
        for detections_list in detections_per_track:
            num_detections = len(detections_list)
            if num_detections < self.aggregation_data['min_per_track']:
                self.aggregation_data['min_per_track'] = num_detections
            if num_detections > self.aggregation_data['max_per_track']:
                self.aggregation_data['max_per_track'] = num_detections
            self.aggregation_data['total_detections'] += num_detections


    @staticmethod
    def increment_dictionary_counts(array, dictionary):
        for item in array:
            if item not in dictionary:
                dictionary[item] = 1
            else:
                dictionary[item] = dictionary[item] + 1

def gather_aggregation_info(page_size: int, from_time: datetime.datetime, minutes: int):
    to_time = from_time + datetime.timedelta(minutes=minutes)
    query_template_with_timescope = (query_template.replace("$PAGESIZE", str(page_size))
                                     .replace("$FROM_TIME", str(from_time.isoformat(timespec='milliseconds')))
                                     .replace("$TO_TIME", str(to_time.isoformat(timespec='milliseconds')))
                                     )

    print(query_template_with_timescope)
    aggregator = Aggregator(from_time, to_time)
    run_query_pager(query_template_with_timescope, aggregator)


if __name__ == "__main__":
    try:
        time_delta_in_minutes = 180
        #from_time = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=time_delta_in_minutes)
        #from_time = datetime.datetime.fromisoformat("2025-10-14T07:01:00.000+00") - datetime.timedelta(minutes=time_delta_in_minutes)
        from_time = datetime.datetime.fromisoformat("2025-10-14T16:00:00.000+00") - datetime.timedelta(minutes=time_delta_in_minutes)
        gather_aggregation_info(200,from_time,time_delta_in_minutes)
    except:  # catch *all* exceptions
        e = sys.exc_info()[0]
        print(f"Error: {e}")


if __name__ == "__main2__":
    aggregator = Aggregator()
    aggregator.process_result(tmp_result_dict, False)
    aggregator.display_results()