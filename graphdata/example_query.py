from gql import Client, gql

from common.worlds_transport import get_graphql_client

queries = [
    """
    query getTracks{ 
	tracks(first: 40,     	    		     		 
    		 filter: { time: { between: ["2025-10-14T07:00:00.000+00", "2025-10-14T10:01:00.000+00"] }}
        ) 
    {
        pageInfo {
            hasNextPage      
            endCursor   
        }   
        edges {
  		    node { id  tag dataSource { id name type } startTime, endTime 
                detections { timestamp zones { name }  }
            }
        }
    }
}""",
    # Next Page (indicated by after using the given cursor value)
    """
       query getTracks{ 
       tracks(first: 10,     	    		     		 
              filter: { time: { between: ["2025-10-14T07:00:00.000+00", "2025-10-14T10:01:00.000+00"] }}
              after: "eyJ0cmFja1N0YXJ0VGltZSI6IjIwMjUtMTAtMTRUMDc6MDA6MjcuNTgyWiIsImlkIjoiMDE5OWUxODUtNTAxMi03N2EwLTkxMGYtZmQ3ZGI5OGY3MjRiIn0"
           ) 
       {
           pageInfo {
               hasNextPage,      
               endCursor   
           }   
           edges {
                 node { id, tag, dataSource { id name type }, startTime, endTime 
                   detections { timestamp zones { name }  }
               }
           }
       }
   }""",
]


def run_queries():
    for query_string in queries:
        query = gql(query_string)
        result = get_graphql_client().execute(query)
        print(result)


if __name__ == "__main__":
    run_queries()
