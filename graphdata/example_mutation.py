import json

from gql import GraphQLRequest

from common.worlds_transport import get_graphql_client


query_string = """ mutation createTestEvent( $event_creation:CreateEventInput! ) {
            createEvent(event:$event_creation) {
                id
            }
        }"""

variables_json = json.loads(
    """
    {"event_creation": {
        "eventProducerId": "b216205d-f999-49e7-82e4-b05eb0c09940",
        "type": "justin mccune test event",
        "startTime": "2025-10-14T12:45:00.640Z",
        "draft": true
    }
}"""
)


def run_mutation():
    query = GraphQLRequest(query_string, variable_values=variables_json)
    result = get_graphql_client().execute(query)
    print(result)


if __name__ == "__main__":
    run_mutation()
