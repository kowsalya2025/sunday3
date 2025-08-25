from django import forms
from .models import Course

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description", "price", "image"]

class CourseSearchForm(forms.Form):
    query = forms.CharField(required=False, label="Search")
