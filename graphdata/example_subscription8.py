import asyncio
import uuid

import websockets
import json

from gql import gql

from common.worlds_transport import token_id, token_value


async def establish_subscription(gql_subscription_query):
    async with websockets.connect("wss://developer.microsoft.worlds.io/api/graphql",
                                  subprotocols=['graphql-transport-ws']) as websocket:
        print("Connecting...")
        connection_init_message = {
            "type": "connection_init",
            "payload": {"x-token-id": "$TOKEN_ID",
                        "x-token-value": "$TOKEN_VALUE"}
        }

        await websocket.send(
            json.dumps(connection_init_message)
            .replace("$TOKEN_ID", token_id)
            .replace("$TOKEN_VALUE", token_value)
        )
        response = await websocket.recv()
        print(response)

        query = gql(gql_subscription_query).payload

        # Define the subscription query
        subscribeMessage = {
            "id": str(uuid.uuid4()),  # client subscription id
            "type": "subscribe",
            "payload": {
                "query": query["query"]}}

        await websocket.send(json.dumps(subscribeMessage))
        while True:
            response = await websocket.recv()
            print("Received:", response)


if __name__ == "__main__":
    asyncio.run(establish_subscription("""    
            subscription NewDetectionActivity {
                detectionActivity
                {
                    timestamp 
                    track { id dataSource {id name} tag }                    
                }
            }
        """))
