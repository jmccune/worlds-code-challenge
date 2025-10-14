#
# The goal of this is to page through data of queries.
#
# The query should be structured to have a placeholder $PAGEINFO
import json
from abc import abstractmethod, ABC
from typing import Dict

from gql import gql
from jsonpath_ng import parse

from common.utils import truncate_string
from common.worlds_transport import get_graphql_client


pageinfo_hasnext = parse('$.*.pageInfo.hasNextPage')
pageinfo_endcursor = parse('$.*.pageInfo.endCursor')

class PagerHandler(ABC):
    #Return of True or None means processing should continue
    @abstractmethod
    def process_result(self, result_dict:Dict[str,any], has_more:bool) -> bool|None:
        pass



def run_query_pager(query_template: str, handler:PagerHandler):
    if query_template.find("$PAGEINFO") == -1:
        raise Exception("query_template does not contain a '$PAGEINFO' placeholder")
    if query_template.find("$AFTER") == -1:
        raise Exception("query_template does not contain a '$AFTER' placeholder")

    page_info = "pageInfo { hasNextPage endCursor }"
    query_string = query_template.replace("$PAGEINFO", page_info).replace("$AFTER", "")

    should_continue= True
    while should_continue:
        query = gql(query_string)

        #Query GraphQL
        result = get_graphql_client().execute(query)

        # Determine whether there's another page
        has_next = pageinfo_hasnext.find(result)[0].value
        # And get the end cursor
        end_cursor = pageinfo_endcursor.find(result)[0].value
        should_continue = has_next

        handler_should_continue = page_handler.process_result(result, has_next)
        if handler_should_continue is None:
            handler_should_continue = True
        should_continue = should_continue and handler_should_continue
        if should_continue:
            #set up next query
            after_str = ' after: "' + end_cursor + '" '
            query_string = query_template.replace("$PAGEINFO", page_info).replace("$AFTER", after_str)


class PagerHandlerExample(PagerHandler):
    def __init__(self):
        self.count = 0

    def process_result(self,  result:Dict[str,any], has_more:bool) -> bool|None:
        print(f"Received: {self.count}: "+truncate_string(json.dumps(result),100))
        self.count += 1
        return self.count < 50

example_query =     """
    query getTracks{ 
	tracks(first: 10     	    		     		 
    	   filter: { time: { between: ["2025-10-14T07:00:00.000+00", "2025-10-14T07:05:00.000+00"] }}
    	   $AFTER
        ) 
    {
        $PAGEINFO
        edges {
  		    node { id, tag, dataSource { id name type }, startTime, endTime 
                detections { timestamp zones { name }  }
            }
        }
    }
}"""

if __name__ == "__main__":
    page_handler = PagerHandlerExample()
    run_query_pager(example_query, page_handler)
