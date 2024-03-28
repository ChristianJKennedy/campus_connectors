from django import forms
from django.contrib.auth.forms import PasswordChangeForm

class CustomPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(label="Current Password", widget=forms.PasswordInput)
    new_password1 = forms.CharField(label="New Password", widget=forms.PasswordInput)
    new_password2 = forms.CharField(label="New Password Confirmation", widget=forms.PasswordInput)

class AccountDeletionForm(forms.Form):
    confirm = forms.BooleanField(label="I understand that this action cannot be undone.")
