import asyncio

from gql import Client, gql
from gql.transport.websockets import WebsocketsTransport

from common.worlds_transport import get_subscription_transport


async def main():

    # Create a GraphQL client using the defined transport
    client = Client(transport=get_subscription_transport())

    # Provide a GraphQL subscription query
    query = gql('''
        subscription NewDetectionActivity {
          detectionActivity        
           {
            timestamp
          }
        }
    ''')

    # Using `async with` on the client will start a connection on the transport
    # and provide a `session` variable to execute queries on this connection
    async with client as session:
        # Then get the results using 'async for'
        for result in client.subscribe(query):
            print (result)


if __name__ == "__main__":
    asyncio.run(main())