from django import forms
from main.models import Review

# Creating the review form with it's fields: title and content
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['title', 'content']
