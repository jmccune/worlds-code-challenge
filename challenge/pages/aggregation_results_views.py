# from datetime import timedelta
#
# from django.db.models import Min, Max
# from django.http import HttpResponse
# from django.shortcuts import render
#
# from challenge.models import AggregationQuery
#
#
#
# def present_results(request, id:str):
#     # TODO: Remove
#     #  Hardcode for now
#     # #id="2d3bd367-254f-4e3e-9baa-a9d712004a29"
#     # id = "b186ea13-d3f9-44a3-80d9-509f36d680d6"
#     # query_info = AggregationQuery.objects.filter(id=id)[0]
#     #
#     # context = { 'query': query_info }
#
#     print("CALLING THIS ONE?!")
#     #id = "b186ea13-d3f9-44a3-80d9-509f36d680d6"
#     query_info = AggregationQuery.objects.filter(id=id)[0]
#
#     # TODO -- deal with scale
#     tracks = query_info.tracks.all()
#
#     # TODO -- deal with day cross over.
#     min_time = tracks.aggregate(Min('start_time'))['start_time__min']
#     min_time = min_time - timedelta(minutes=2)
#     max_time = tracks.aggregate(Max('end_time'))['end_time__max']
#     max_time = max_time + timedelta(minutes=2)
#
#     start_time = min_time.hour * 60 + min_time.minute
#     end_time = max_time.hour * 60 + max_time.minute
#     context = {
#         'query': query_info,
#         'tracks': tracks,
#         'num_records': query_info.tracks.count(),
#         'start_time': start_time,
#         'end_time': end_time
#     }
#
#     return render(request, "challenge/aggregation_results_with_timeline.html", context)
#
#
