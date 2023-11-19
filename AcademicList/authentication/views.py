
from datetime import timedelta
from django.shortcuts import get_object_or_404, render, redirect
from main.models import UserProfile
from .forms import UserRegisterForm, UserProfileForm, OTPForm
from django.contrib.auth import login as auth_login
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
import pyotp
from django.utils import timezone


def signup(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = UserProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            email = user_form.cleaned_data.get('email')
            # if not email.endswith('.edu'):
            #     user_form.add_error('email', 'Email must end with .edu')
            #     return render(request, 'authentication/registration/signup.html', {'user_form': user_form, 'profile_form': profile_form})
            
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user

            # This generates OTP (One Time Password) and saves it to the profile
            profile.otp_secret_key = pyotp.random_base32()
            otp = profile.get_totp()
            profile.otp = otp
            profile.otp_created_at = timezone.now()
            profile.save()

            # Send OTP via email
            send_mail(
                'Your verification code',
                f'Your verification code: {otp}',
                settings.DEFAULT_FROM_EMAIL,
                [email],
                fail_silently=False,
            )

            # Log the user in and redirect to OTP verification page
            # login(request, user)
            messages.success(request, 'Please check your email for the verification code.')
            return redirect('verify_otp', user_id=user.id)

            # return redirect('agreement', user_id=user.id)
    else:
        user_form = UserRegisterForm()
        profile_form = UserProfileForm()
    return render(request, 'authentication/registration/signup.html', {'user_form': user_form, 'profile_form': profile_form})


# The view to verify OTP after sign up
# def verify_otp(request):
#     if not request.user.is_authenticated:
#         return redirect('login')
    
#     if request.method == 'POST':
#         otp_form = OTPForm(request.POST)
#         # otp = request.POST.get('otp')
#         otp = otp_form.cleaned_data['otp']
#         profile = request.user.userprofile
#         totp = pyotp.TOTP(profile.otp_secret_key)
#         if totp.verify(otp):
#             profile.has_completed_2fa = True
#             profile.save()
#             messages.success(request, 'Your account has been verified!')
#             return redirect(request, 'main/search/base.html')  # Or wherever you want to send the user after 2FA is complete
#         else:
#             messages.error(request, 'Invalid verification code. Please try again.')
    
#     return render(request, 'authentication/registration/verify_otp.html')


def verify_otp(request, user_id):
    
    if request.method == 'POST':
        user_profile = get_object_or_404(UserProfile, user_id=user_id)
        otp_form = OTPForm(request.POST)
        if otp_form.is_valid():
            otp = otp_form.cleaned_data['otp']
            # if user_profile.otp == otp and timezone.now() - profile.otp_created_at <= timedelta(minutes=15):
            if user_profile.otp == otp and timezone.now() - user_profile.otp_created_at <= timedelta(minutes=15):
                # Mark the profile as having completed 2FA setup
                user_profile.has_completed_2fa = True
                user_profile.save()
                messages.success(request, 'Your account has been verified!')
                return redirect('agreement', user_id=user_id) # Or wherever you want to send the user after 2FA is complete
                # return redirect(request, 'main/search/base.html')
            else:
                messages.error(request, 'The OTP is incorrect, please try again.')

        else:
            messages.error(request, 'Invalid form submission.')
    else:
        otp_form = OTPForm()
    
    return render(request, 'authentication/registration/verify_otp.html', {'otp_form': otp_form})


def resend_otp(request, user_id):
    user_profile = get_object_or_404(UserProfile, user_id=user_id)
    
    # Generate a new OTP and save it
    otp = user_profile.get_totp()
    user_profile.otp = otp
    user_profile.otp_created_at = timezone.now()
    user_profile.save()

    # Send the new OTP to the user's email
    send_mail(
        'Your new verification code',
        f'Your new verification code is {user_profile.otp}',
        settings.DEFAULT_FROM_EMAIL,
        [user_profile.user.email],
    )

    messages.success(request, 'A new verification code has been sent to your email.')
    return redirect('verify_otp', user_id=user_id)


def agreement(request, user_id):
    user_profile = get_object_or_404(UserProfile, user_id=user_id)
    if request.method == 'POST':
        user_profile.agreement = True
        user_profile.save()
        return redirect('base')
    return render(request, 'authentication/registration/agreement.html', {'user_profile': user_profile})


class CustomLoginView(LoginView):
    def form_valid(self, form):
        auth_login(self.request, form.get_user())

        # If the user is a superuser, bypass 2FA check
        if self.request.user.is_superuser:
            return redirect('base')

        user_profile = get_object_or_404(UserProfile, user=self.request.user)

        # Add the 2FA check here
        if user_profile.has_completed_2fa:
            return redirect('base')
        else:
            return redirect('verify_otp', user_id=user_profile.user.id)
