import asyncio
import websockets
import json

from gql import gql


async def connect():
    async with websockets.connect("wss://developer.microsoft.worlds.io/api/graphql",
                                  subprotocols=['graphql-transport-ws']) as websocket:
        connection_init_message = {
            "type": "connection_init",
            "payload": {"x-token-id": "88f74e73-a6d7-419d-8c32-592f4164f941",
                        "x-token-value": "vr7wedFDUFkdQaTmHbvI"}
        }

        await websocket.send(json.dumps(connection_init_message))
        response = await websocket.recv()
        print(response)

        # Define the subscription query
        subscribeMessage = {"id":"f9411500-0af6-410e-b3cc-91d9de4f5850","type":"subscribe",
                            "payload":{"query":"# subscription NewDetectionActivity {\n#   detectionActivity(filter: {dataSourceId: {eq: \"4ae953d5-d3a6-4f70-8b5a-0873a40f518b\"}})\n#    {\n#     timestamp\n#   }\n# }\n\n# subscription NewDetectionActivity {\n#   detectionActivity(filter: {tag: {eq: \"car\"}})\n#    {\n#     track { id }\n#   }\n# }\n\n\nsubscription NewDetectionActivity {\n  detectionActivity\n   {\n    timestamp\n    direction\n  }\n}\n\n# subscription getTrackChanges{\n#   tracks {\n#     state\n#     message { id tag }\n#   }\n# }","operationName":"NewDetectionActivity"}}


        await websocket.send(json.dumps(subscribeMessage))
        while True:
            response = await websocket.recv()
            print("Received:", response)





if __name__ == "__main__":
    asyncio.run(connect())
