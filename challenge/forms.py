
from django import forms

class QueryForm(forms.Form):
    pageSize = forms.NumberInput()
    startTime = forms.DateTimeField(label="Start Time")
    duration = forms.NumberInput()

