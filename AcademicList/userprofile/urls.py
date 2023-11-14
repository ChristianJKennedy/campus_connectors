from django.urls import path
from . import views
from .views import delete_profile

urlpatterns = [
    path('dashboard', views.dashboard, name='dashboard'),
    path('userprofile', views.userprofile, name='userprofile'),
    path('edit_profile', views.edit_profile, name='edit_profile'),
    path('delete_profile', delete_profile, name='delete_profile')
]
