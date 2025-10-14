import asyncio
import json
import os
import uuid

from dotenv import load_dotenv
from websockets import connect

load_dotenv()

token_id= os.getenv('TOKEN_ID')
token_value= os.getenv('TOKEN_VALUE')

class GraphQLClient:
    def __init__(self, url):
        self.url = url
        self.ws = None
        self.id_counter = 0

    async def connect(self):
        self.ws = await connect(self.url,
            subprotocols=['graphql-transport-ws'],
            additional_headers={
                'x-token-id': token_id,
                'x-token-value': token_value
            })

        # Initialize connection with the server
        await self.ws.send(json.dumps({
            "type": "connection_init",
            "payload": {}
        }))

        # Wait for connection_ack
        response = await self.ws.recv()
        response_data = json.loads(response)
        if response_data["type"] != "connection_ack":
            raise Exception(f"Connection failed: {response_data}")

    async def query(self, query, variables=None):
        if not self.ws:
            await self.connect()

        query_id = str(uuid.uuid4())

        # Send the query
        await self.ws.send(json.dumps({
            "id": query_id,
            "type": "subscribe",
            "payload": {
                "query": query,
                "variables": variables or {}
            }
        }))

        # Wait for the response
        while True:
            response = await self.ws.recv()
            response_data = json.loads(response)

            if response_data["type"] == "next" and response_data["id"] == query_id:
                yield response_data["payload"]
            elif response_data["type"] == "error" and response_data["id"] == query_id:
                raise Exception(f"GraphQL error: {response_data['payload']}")
            elif response_data["type"] == "complete" and response_data["id"] == query_id:
                break

    async def close(self):
        if self.ws:
            await self.ws.close()


async def main():
    client = GraphQLClient("wss://graphql.microsoft.worlds.io/graphql",)

    # Example query
    query = """
        subscription NewDetectionActivity {
            detectionActivity
            {
                timestamp
            }
        }
    """

    try:
        async for result in client.query(query):
            print("Received message:", result)
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())