from jsonpath_ng import parse


class NumericalStatsData:
    def __init__(self, field_name: str):
        self.field_name = field_name
        self.min = 1000000
        self.max = -1
        self.num_seen = 0
        self.sum_total = 0

    def add(self, value:int):
        if value < self.min:
            self.min = value
        if value > self.max:
            self.max = value
        self.num_seen += 1
        self.sum_total += value

    def get_as_json(self):

        return {
            "min": self.min,
            "max": self.max,
            "num_seen": self.num_seen,
            "sum_total": self.sum_total,
            "average": self.sum_total / self.num_seen
        }


class AggregationData:
    def __init__(self):
        #
        self.pages_processed = 0
        # Note some tracks are filtered out, so we process records and then ignore them...
        # A consequence of poor filtering.
        self.all_tracks_processed = 0
        self.filtered_tracks_processed = 0

        self.tag_counts = {}
        self.data_source_counts = {}
        self.detection_stats = NumericalStatsData("detections")

    def increment_page_count(self):
        self.pages_processed += 1

    def increment_all_track_count(self, amount:int = 1):
        self.all_tracks_processed += amount

    def add_track(self, track, data_source_id:str, num_detections:int):
        self.filtered_tracks_processed += 1
        self.__safe_add(self.tag_counts,track['tag'])
        self.__safe_add(self.data_source_counts, data_source_id)
        self.detection_stats.add(num_detections)

    @staticmethod
    def __safe_add(dictionary, item):
        if item is None:
            return

        if item not in dictionary:
            dictionary[item] = 1
        else:
            dictionary[item] = dictionary[item] + 1

    def get_as_json(self):
        return {
            "pages_processed": self.pages_processed,
            "all_tracks: ": self.all_tracks_processed,
            "processed_tracks": self.filtered_tracks_processed,
            "tag_counts": self.tag_counts,
            "data_source_counts": self.data_source_counts,
            "detection_stats": self.detection_stats.get_as_json()
        }
