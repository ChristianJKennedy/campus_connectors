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
        fields = ['image', 'street_1', 'street_2', 'city', 'state', 'zip_code', 'tags', 'pronouns', 'bio', 'field_of_study', 'linkedin_link', 'google_scholar_link', 'university_webpage']
        
        widgets = {
            'image': forms.FileInput(attrs={'class': 'hidden-field'})
         }
    image = forms.ImageField(required=False)