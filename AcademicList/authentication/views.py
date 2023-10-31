# from django.contrib.auth import login, authenticate
# from django.contrib.auth.forms import UserCreationForm
# from django.shortcuts import render, redirect

# def signup(request):
#     if request.method == 'POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             # Log the user in after registration
#             login(request, user)
#             return redirect('/')  
#     else:
#         form = UserCreationForm()
#     return render(request, 'registration/signup.html', {'form': form})


from django.shortcuts import get_object_or_404, render, redirect

from main.models import UserProfile
from .forms import UserRegisterForm, UserProfileForm

def signup(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = UserProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            return redirect('agreement', user_id=user.id)
    else:
        user_form = UserRegisterForm()
        profile_form = UserProfileForm()
    return render(request, 'registration/signup.html', {'user_form': user_form, 'profile_form': profile_form})

def agreement(request, user_id):
    user_profile = get_object_or_404(UserProfile, user_id=user_id)
    if request.method == 'POST':
        user_profile.agreement = True
        user_profile.save()
        return redirect('/')
    return render(request, 'registration/agreement.html', {'user_profile': user_profile})