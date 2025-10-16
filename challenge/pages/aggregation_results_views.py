from django.http import HttpResponse
from django.shortcuts import render

from challenge.models import AggregationQuery



def present_results(request, id:str):
    # TODO: Remove
    #  Hardcode for now
    id="2d3bd367-254f-4e3e-9baa-a9d712004a29"
    query_info = AggregationQuery.objects.filter(id=id)[0]
    print(f"QUERY_LOADED: {query_info}")

    track_info = query_info.tracks.all()[0]

    context = { 'query': query_info, 'tracks': track_info }
    print(f"TRACK LOADED: {track_info}")
    return render(request, "challenge/aggregation_results_template.html", context)
    #return HttpResponse(f"Temp > {id}")

def timeline_results(request, id:str):
    context = {}
    return render(request, "challenge/timeline_results5.html", context)
