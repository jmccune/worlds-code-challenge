import os
import asyncio
from dotenv import load_dotenv
from gql import Client, gql
from gql.transport.websockets import WebsocketsTransport

load_dotenv()

token_id= os.getenv('TOKEN_ID')
token_value= os.getenv('TOKEN_VALUE')

async def main():
    # Define the WebSocket transport
    transport = WebsocketsTransport(
        url="wss://graphql.microsoft.worlds.io/graphql",
        # url='wss://developer.microsoft.worlds.io/api/graphql',
        headers={'x-token-id': token_id,
                 'x-token-value': token_value},
        subprotocols=['graphql-ws']
    )

    # Create a GraphQL client using the defined transport
    client = Client(transport=transport)

    # Define the subscription query
    query = gql("""    
        subscription NewDetectionActivity {
            detectionActivity
            {
                timestamp
            }
        }
    """)

    # Subscribe to the results
    async for result in client.subscribe_async(query):
        print(result)

if __name__ == "__main__":
    asyncio.run(main())
