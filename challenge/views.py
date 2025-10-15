from django.http import HttpResponse

from challenge.models import Datasource
from graphdata.load_datasources import load_datasources


def index(request):
    return HttpResponse("Hello Worlds!")

def load_datasources_page(request):
    try:
        load_datasources()
        num_loaded = Datasource.objects.count()
        return HttpResponse(f"Loaded {num_loaded} Datasources")

    except:
        return HttpResponse("Error loading Datasources - are they already loaded?")

