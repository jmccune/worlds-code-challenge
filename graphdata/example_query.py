from gql import Client, gql

from common.worlds_transport import get_graphql_transport

client = Client(transport=get_graphql_transport())
queries=[
    """
    query getTracks{ 
	tracks(first: 40,     	    		     		 
    		 filter: { time: { between: ["2025-10-14T07:00:00.000+00", "2025-10-14T10:01:00.000+00"] }}
        ) 
    {
    	pageInfo {
      hasNextPage,
      hasPreviousPage,
      startCursor,
      endCursor      
    },
    edges {
  		node { id, tag, dataSource { id name type }, startTime, endTime 
        detections{ timestamp zones { name }  }
      },
      cursor
    }
	}
}"""
]
def run_queries():
    for query_string in queries:
        query = gql(query_string)
        result = client.execute(query)
        print(result)


if __name__ == "__main__":
    run_queries()
