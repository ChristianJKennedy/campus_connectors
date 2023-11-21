
from django.shortcuts import get_object_or_404, render, redirect
from main.models import UserProfile
from userprofile.models import NonEduBusinessOwner
from .forms import UserRegisterForm, UserProfileForm

def signup(request):
    non_edu_business_owner = NonEduBusinessOwner.objects.values_list('email', flat=True)
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = UserProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            email = user_form.cleaned_data.get('email')
            if not email.endswith('.edu') and email not in non_edu_business_owner:
                user_form.add_error('email', 'Email must end with .edu')
                return render(request, 'authentication/registration/signup.html', {'user_form': user_form, 'profile_form': profile_form})
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            if not profile.user.email.endswith('.edu'):
                profile.business_owner = True 
            profile.save()
            return redirect('agreement', user_id=user.id)
    else:
        user_form = UserRegisterForm()
        profile_form = UserProfileForm()
    return render(request, 'authentication/registration/signup.html', {'user_form': user_form, 'profile_form': profile_form})

def agreement(request, user_id):
    user_profile = get_object_or_404(UserProfile, user_id=user_id)
    if request.method == 'POST':
        user_profile.agreement = True
        user_profile.save()
        return redirect('/')
    return render(request, 'authentication/registration/agreement.html', {'user_profile': user_profile})
