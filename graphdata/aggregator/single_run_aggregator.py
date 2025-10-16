"""
Builds on the example_aggregation.py to aggregate & write to the database.

This routine will gather the same metrics as the example, but will store it all for after-the-fact
visualization in the UI.
"""
import json
from datetime import timezone, datetime
from typing import Dict, Any

from jsonpath_ng import parse

from challenge.models import AggregationQuery, Track
from graphdata.aggregator.support import AggregationData
from graphdata.query_page_aggregator import PagerHandler, run_query_pager

FILTER_TERMS = "filter_terms"

query_template = """
    query getTracks { 
	tracks(first: $PAGESIZE     	    		     		 
    	   filter: { time: { between: ["$FROM_TIME", "$TO_TIME"] }}
    	   $AFTER
        ) 
    {
        $PAGEINFO
        edges {
  		    node { id, tag, dataSource { id }, startTime, endTime 
                detections { timestamp }
                video { url } 
            }
        }
    }
}"""

# Extract main record
tracks_extractor = parse("$.tracks.edges[*].node")
detection_extractor = parse("$.detections.[*]")

"""
Will aggregate results writing tracks (with detection counts) & counting tags & data sources.
"""
class SingleRunAggregator(PagerHandler):

    def __init__(self, aggregator_query:AggregationQuery):
        self.aggregator_query = aggregator_query
        self.data = AggregationData()
        self.track_records_to_write = []

        self.query_template_for_pager = query_template
        print(f"INfo: json.dumps({self.aggregator_query.parameters})")
        for k,v in aggregator_query.parameters.items():
            self.query_template_for_pager = self.query_template_for_pager.replace(f"{k}", str(v))

        self.filter_terms = aggregator_query.parameters.get(FILTER_TERMS, {})
        self.filter_expressions = {}
        if self.filter_terms is None:
            self.filter_terms = {}

        for k, v in self.filter_terms.items():
            print(f"FILTER TERMS: {k} = {v}")
            self.filter_expressions[k] = parse(k)

        # Need it to have an ID.
        aggregator_query.save()


    def do_query_paging_aggregation(self):
        print("Starting query aggregating process")
        try:
            self.aggregator_query.start_time= datetime.now(timezone.utc)
            self.aggregator_query.save()
            run_query_pager(self.query_template_for_pager,self)
        except Exception as e:
            print(f"Exception while doing aggregation occurred: {e}")


    def process_page(
        self, result_dict: Dict[str, any], has_more: bool
    ) -> bool | None:
        self.data.increment_page_count()
        self.track_records_to_write = []

        # Extract main records
        tracks = [match.value for match in tracks_extractor.find(result_dict)]
        self.data.increment_all_track_count(len(tracks))

        capture_tracks = self.__filter_out_excluded_tracks(tracks)
        for track in capture_tracks:
            self.__process_track(track)

        #Don't let this accumulate too much before we write.
        self.__write_localdb_tracks_batch()

        if not has_more:
            self.__finalize_results()

        print(f"Processed page {self.data.pages_processed}")
        return has_more

    def __filter_out_excluded_tracks(self, nodes):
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

    def __process_track(self, track:Dict[str, Any]):
        # Get pertinent Info
        num_detections = self.__get_detections(track)
        data_source_id = self.__safe_get(track, "dataSource", "id")
        self.data.add_track(track,data_source_id, num_detections)
        self.__write_track(track,data_source_id, num_detections)

    def __finalize_results(self):
        self.aggregator_query.end_time= datetime.now(timezone.utc)

        json_results = self.data.get_as_json()
        print("========== Displaying Results =============")
        print(json.dumps(self.aggregator_query.parameters))
        print("=------------------------------------------")
        print(f"Aggregation Results: {json.dumps(json_results)}")

        self.aggregator_query.result = json_results
        self.aggregator_query.save()
        pass

    @staticmethod
    def __safe_get(track:Dict[str, Any], field1:str, field2:str):
        field1 = track[field1]
        if field1 is None:
            return None
        return field1[field2]

    @staticmethod
    def __get_detections(track):
        return len([
            match.value for match in detection_extractor.find(track)
        ])

    def __write_track(self, track_node,data_source_id, num_detections):

        track_entity = Track()
        track_entity.cql_node = track_node["id"]
        track_entity.tag = track_node["tag"]
        track_entity.data_source_id = data_source_id
        track_entity.start_time = track_node["startTime"]
        track_entity.end_time = track_node["endTime"]
        track_entity.num_detections = num_detections
        track_entity.video_url = self.__safe_get(track_node, "video", "url")
        track_entity.aggregation_query = self.aggregator_query

        self.track_records_to_write.append(track_entity)

    def __write_localdb_tracks_batch(self):
        Track.objects.bulk_create(self.track_records_to_write)
