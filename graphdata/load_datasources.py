import datetime
import json
from typing import Dict

from gql import gql
from jsonpath_ng import parse

from challenge.models import Datasource
from common.worlds_transport import get_graphql_client

#Only has about 60 sources at time of writing.
query_string="""
query getDataSources { dataSources(first:100) {
  	pageInfo {
      hasNextPage,
    },
  	edges 
  	{
      node { id name type zones { id name }}    
    }
  }
}
"""

pageinfo_hasnext = parse("$.*.pageInfo.hasNextPage")
edges_extractor = parse("$.*.edges[*].node")


def summarize_zones(zones: list[Dict[str,any]]):
    result =''
    for zone in zones:
        if zone['id'] is not None and zone['name'] is not None:
            if len(result)>0:
                result = result + ","
            result= result + str(zone["id"])+":"+str(zone["name"])
    return result


def load_datasources():
    query = gql(query_string)
    result = get_graphql_client().execute(query)
    has_next = pageinfo_hasnext.find(result)[0].value
    if has_next:
        raise "Paging not supported in this implementation."

    datasources_response = [match.value for match in edges_extractor.find(result)]
    datasources = []
    idcount= 0
    for info in datasources_response:
        datasource = Datasource(id=idcount)
        idcount += 1
        datasource.gql_id = info["id"]
        datasource.name = info["name"]
        datasource.type = info["type"]
        datasource.zones = summarize_zones(info["zones"])
        datasource.capture_date = datetime.datetime.now(datetime.timezone.utc)

        datasources.append(datasource)

    Datasource.objects.bulk_create(datasources)


# if __name__ == "__main__":
#     load_datasources()