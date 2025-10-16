import json
from datetime import timedelta

from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

from django.db.models import Min, Max
from challenge.forms import QueryForm
from challenge.models import Datasource, AggregationQuery
from graphdata.aggregator.do_run_aggregation import do_general_run_aggregation
from graphdata.load_datasources import load_datasources


# Default View -- List Completed Queries (can navigate to create new queries).
def aggregation_results_view(request, id:str):

    query_info = AggregationQuery.objects.filter(id=id)[0]

    # TODO -- deal with scale...
    # That said can load 10000 locally...
    tracks = query_info.tracks.all()

    min_time = tracks.aggregate(Min('start_time'))['start_time__min']
    min_time = min_time - timedelta(minutes=5)
    max_time = tracks.aggregate(Max('end_time'))['end_time__max']
    max_time = max_time + timedelta(minutes=5)

    start_time = min_time.hour * 60 + min_time.minute
    end_time = max_time.hour * 60 + max_time.minute
    context = {
        'query': query_info,
        'tracks': tracks,
        'num_records': query_info.tracks.count(),
        'start_time': start_time,
        'end_time': end_time,
        'tag_counts': query_info.result['tag_counts']
    }

    return render(request, "challenge/aggregation_results_with_timeline.html", context)


# Allows us to create an aggregation query
#   !! Then Executes Blocking until the query is complete !!
def aggregation_query_creation_view(request):
    results=None

    if request.method == "POST":
        # create a form instance and populate it with data from the request:
        form = QueryForm(request.POST)

        data = form.data.copy()
        if 'filterTerms' in data:
            print('FILTER TERMS: ')
            print(data['filterTerms'])
            trimmed_filterterms = data['filterTerms'].strip()
            print(len(trimmed_filterterms))
            if len(trimmed_filterterms) > 0:
                data['filterTerms'] = json.loads(trimmed_filterterms)
            else:
                data['filterTerms'] = None

        do_general_run_aggregation(data)

        # check whether it's valid:
        if form.is_valid():
            return HttpResponseRedirect("/")
    else:
        form = QueryForm()

    context = { 'queryForm': form}
    if results is not None:
        context['results'] = results

    return render(request, "challenge/aggregation_query_creation_template.html", context)


# View Aggregation Results & Tracks (by Tag)
def aggregation_list_completed_queries(request):
    queries = AggregationQuery.objects.all().order_by('-end_time')
    context = {
        "items": queries
    }
    return render(request, "challenge/aggregation_query_list_template.html", context)

# ONE OFF -- Load Data Sources
# Was going to be used to make the UI more friendly, but decided that's out of scope...
def load_datasources_page(request):
    try:
        load_datasources()
        num_loaded = Datasource.objects.count()
        return HttpResponse(f"Loaded {num_loaded} Datasources")

    except:
        return HttpResponse("Error loading Datasources - are they already loaded?")

