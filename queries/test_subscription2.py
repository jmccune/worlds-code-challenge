import asyncio

from gql import gql
from common.worlds_transport import get_subscription_transport


async def main():

    transport = get_subscription_transport()

    try:
        await transport.connect()
        print("Connected")
    except Exception as e:
        print(f"Error connecting to transport: {e}")
        return

    # Define the subscription query
    query = gql('''
subscription NewDetectionActivity {
  detectionActivity
   {
    timestamp
  }
}
    ''')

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
