from django.urls import path
from . import views

urlpatterns = [
    path('business/<int:business_id>/', views.business_page, name='business_page')
]
