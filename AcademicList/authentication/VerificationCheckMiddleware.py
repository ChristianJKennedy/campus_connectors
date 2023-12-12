from django.urls import reverse
from main.models import UserProfile
from django.contrib.auth import logout
from django.http import HttpResponseRedirect

class VerificationCheckMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # If the user is authenticated and not verified
        if not request.user.is_superuser:
            if request.user.is_authenticated and not request.user.userprofile.has_completed_2fa:
                # If the current page is not the verification page
                if request.path != reverse('verify_otp', args=[request.user.userprofile.user_id]):
                    logout(request)

        return response