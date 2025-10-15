import os

from dotenv import load_dotenv
from gql import Client
from gql.transport.aiohttp import AIOHTTPTransport

client = None
load_dotenv()

token_id = os.getenv("TOKEN_ID")
token_value = os.getenv("TOKEN_VALUE")


def init():
    global client
    # Select your transport with a defined url endpoint
    transport = AIOHTTPTransport(
        url="https://graphql.microsoft.worlds.io/graphql",
        headers={"X-Token-Id": token_id, "X-Token-Value": token_value},
    )

    client = Client(transport=transport)


def get_graphql_client():
    if client is None:
        init()
    return client
