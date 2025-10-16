from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

from challenge.forms import QueryForm
from challenge.models import Datasource
from challenge.pages.aggregation_results_views import present_results, timeline_results
from graphdata.aggregator.do_run_aggregation import do_small_verification_run_aggregation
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

def run_aggregation_query(request):
    do_small_verification_run_aggregation()
    return HttpResponse("Ran Aggregation Query")

def baseview(request):
    context = {}
    return render(request, "challenge/base.html", context)

def aggregation_results_view(request, id:str):
    return present_results(request,id)

def timeline_view(request, id:str):
    return timeline_results(request,id)

#Deprecated
def aggregation_query_generation_view(request):
    results=None

    if request.method == "POST":

        # create a form instance and populate it with data from the request:
        form = QueryForm(request.POST)

        # check whether it's valid:
        if form.is_valid():
            results = [ "HELLO", "FINE"]
            # redirect to a new URL:
            #return HttpResponseRedirect("/thanks/")
    else:
        form = QueryForm()

    context = { 'queryForm': form}
    if results is not None:
        context['results'] = results

    return render(request, "challenge/aggregation_view_template.html", context)




