from django.shortcuts import redirect
from django.urls import reverse
from main.models import UserProfile
from django.shortcuts import redirect
from django.urls import reverse
from django.http import HttpResponseRedirect

class AgreementMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.user.is_authenticated:
            try:
                user_profile = UserProfile.objects.get(user=request.user)
                if not user_profile.agreement and request.path != reverse('agreement', args=[request.user.id]):
                    return redirect('agreement', request.user.id)
            except UserProfile.DoesNotExist:
                UserProfile.objects.create(user=request.user)
                return HttpResponseRedirect(reverse('agreement', args=[request.user.id]))