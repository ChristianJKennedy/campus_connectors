from django.urls import path
from . import views

urlpatterns = [
    path('', views.base_page),
    path('search_results', views.search_results, name='search_results')
]
 