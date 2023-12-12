from django import forms
from django.contrib.auth.forms import UserCreationForm
from main.models import UserProfile

class UserRegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ("email",)

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['street_1', 'street_2', 'city', 'state', 'zip_code']

class OTPForm(forms.Form):
    otp = forms.CharField(label='Enter verification code', max_length=6)