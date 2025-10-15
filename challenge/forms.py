
from django import forms

class QueryForm(forms.Form):
    queryName = forms.CharField(label="Query Name")
    pageSize = forms.NumberInput()
    startTime = forms.DateTimeField(label="Start Time")
    duration = forms.NumberInput()
    filterTerms = forms.CharField(label="Filter Terms", required=False)

