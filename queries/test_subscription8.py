
import asyncio
import uuid

import websockets
import json

from gql import gql

from common.worlds_transport import token_id, token_value


async def connect():
    async with websockets.connect("wss://developer.microsoft.worlds.io/api/graphql",
                                  subprotocols=['graphql-transport-ws']) as websocket:
        print("Connecting...")
        print("TOKEN_ID: ", token_id)
        print("TOKEN_VALUE: ", token_value)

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

        query = gql("""    
            subscription NewDetectionActivity {
                detectionActivity
                {
                    timestamp
                }
            }
        """).payload


        # Define the subscription query
        subscribeMessage = {
            "id": str(uuid.uuid4()), #client subscription id
            "type": "subscribe",
            "payload": {
            "query": query["query"],
            "operationName": "NewDetectionActivity"}}

        # Define the subscription query
        hardcoded = {"id":"164d7ba2-519d-484e-86ed-7bf0ce854785","type":"subscribe","payload":{"query":"subscription NewDetectionActivity {\n  detectionActivity\n   {\n    timestamp\n    direction\n  }\n}","operationName":"NewDetectionActivity"}}

        print("GENERATED: ")
        print(json.dumps(subscribeMessage))
        print("vs Hardcoded:")
        print(hardcoded)

        await websocket.send(json.dumps(subscribeMessage))
        while True:
            response = await websocket.recv()
            print("Received:", response)

if __name__ == "__main__":
    asyncio.run(connect())