# accountsettings/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.settings_view, name='account_settings'),
    path('change-password/', views.change_password, name='change_password'),
    path('delete-account/', views.delete_account, name='delete_account'),
    path('change-password-done/', views.change_password_done, name='change_password_done'),
    
]

