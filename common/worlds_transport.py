import os

from dotenv import load_dotenv
from gql.transport.aiohttp import AIOHTTPTransport
from gql.transport.websockets import WebsocketsTransport

load_dotenv()

token_id= os.getenv('TOKEN_ID')
token_value= os.getenv('TOKEN_VALUE')

# Select your transport with a defined url endpoint
transport = AIOHTTPTransport(
    url="https://graphql.microsoft.worlds.io/graphql",
    #url="https://developer.microsoft.worlds.io/api/graphql",
    headers = {'X-Token-Id':token_id,'X-Token-Value':token_value})

subscription_transport = WebsocketsTransport(
    #url='wss://developer.microsoft.worlds.io/api/graphql',
    #url='wss://graphql.microsoft.worlds.io/graphql',
    url="wss://graphql.microsoft.worlds.io/graphql",
    #url='wss://developer.microsoft.worlds.io/api/graphql',
    headers = {'x-token-id':token_id,
               'x-token-value':token_value,
               },
    subprotocols=['graphql-transport-ws']
)

def get_graphql_transport():
    return transport

def get_subscription_transport():
    return subscription_transport