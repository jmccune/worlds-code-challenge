import asyncio

import os

from dotenv import load_dotenv

from gql import Client, gql
from gql.transport.websockets import WebsocketsTransport


async def main():
    load_dotenv()

    token_id = os.getenv('TOKEN_ID')
    token_value = os.getenv('TOKEN_VALUE')

    print("Connecting...")
    print("TOKEN_ID: ", token_id)
    print("TOKEN_VALUE: ", token_value)

    transport = WebsocketsTransport(
        init_payload={"type":"connection_init","payload":{"x-token-id":"88f74e73-a6d7-419d-8c32-592f4164f941","x-token-value":"vr7wedFDUFkdQaTmHbvI"}},
        #url="wss://graphql.microsoft.worlds.io/graphql",
        url="wss://developer.microsoft.worlds.io/api/graphql",
        subprotocols=['graphql-ws','graphql-ws-transport'])
        # url='wss://developer.microsoft.worlds.io/api/graphql',
        # headers={'x-token-id': token_id,
        #          'x-token-value': token_value
        #          #"Sec-WebSocket-Protocol": "graphql-ws-transport"}
        #          })

    print("Connected")
    return

    # Define the subscription query
    query = gql("""
        subscription MyQuery {
            EVM(network: eth) {
                count: Blocks {
                    Block {
                        TxCount
                    }
                }
            }
        }
    """)

    async def subscribe_and_print():
        try:
            async for result in transport.subscribe(query):
                print(result)
        except asyncio.CancelledError:
            print("Subscription cancelled.")

    # Run the subscription and stop after 100 seconds
    try:
        await asyncio.wait_for(subscribe_and_print(), timeout=100)
    except asyncio.TimeoutError:
        print("Stopping subscription after 100 seconds.")

    # Close the connection
    await transport.close()
    print("Transport closed")



if __name__ == "__main__":
    asyncio.run(main())