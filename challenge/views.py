import json

from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

from challenge.forms import QueryForm
from challenge.models import Datasource, AggregationQuery
from challenge.pages.aggregation_results_views import present_results, timeline_results
from graphdata.aggregator.do_run_aggregation import do_small_verification_run_aggregation, do_general_run_aggregation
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

def aggregation_list_completed_queries(request):
    queries = AggregationQuery.objects.all().order_by('-end_time')
    context = {
        "items": queries
    }
    return render(request, "challenge/aggregation_query_list_template.html", context)

def aggregation_results_view(request, id:str):
    return present_results(request,id)

def aggregation_results_view_old(request):
    return present_results(request,"foo")

def timeline_view(request, id:str):
    return timeline_results(request,id)

# Allows us to create an aggregation query
#   !! Then Executes Blocking until the query is complete !!
def aggregation_query_creation_view(request):
    results=None

    if request.method == "POST":
        # create a form instance and populate it with data from the request:
        form = QueryForm(request.POST)
        print(f"FORM: {json.dumps(form.data)}")

        do_general_run_aggregation(form.data)

        # check whether it's valid:
        if form.is_valid():
            return HttpResponseRedirect("results")
    else:
        form = QueryForm()

    context = { 'queryForm': form}
    if results is not None:
        context['results'] = results

    return render(request, "challenge/aggregation_query_creation_template.html", context)




