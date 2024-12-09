from django import forms
from main.models import UserProfile
from django.contrib.auth.models import User


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', ]

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['image', 'first_name', 'last_name', 'street_1', 'street_2', 'city', 'state', 'zip_code', 'tags', 'pronouns', 'bio', 'field_of_study', 'linkedin_link', 'google_scholar_link', 'university_webpage']
        
        widgets = {
            'image': forms.FileInput(attrs={'class': 'hidden-field'})
         }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        optional_fields = [
            'street_1', 'street_2', 'zip_code', 'tags', 'bio', 'linkedin_link', 'google_scholar_link', 'university_webpage'
        ]
        for field in optional_fields:
            self.fields[field].required = False