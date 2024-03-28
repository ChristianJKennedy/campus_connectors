from django.urls import path
from . import views

urlpatterns = [
    path('base', views.base_page, name='base'),
    path('about-us/', views.about_us, name='about_us'),
]

