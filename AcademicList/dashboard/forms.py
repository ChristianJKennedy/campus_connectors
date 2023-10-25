from django import forms
from main.models import Categories


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Categories
        fields = ['name']
