import os

from dotenv import load_dotenv
from gql import Client, gql
from gql.transport.aiohttp import AIOHTTPTransport

load_dotenv()

token_id= os.getenv('TOKEN_ID')
token_value= os.getenv('TOKEN_VALUE')

# Select your transport with a defined url endpoint
transport = AIOHTTPTransport(
    url="https://developer.microsoft.worlds.io/api/graphql",
    headers = {'X-Token-Id':token_id,'X-Token-Value':token_value})

# Create a GraphQL client using the defined transport
client = Client(transport=transport)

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
