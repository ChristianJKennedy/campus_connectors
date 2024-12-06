from django.urls import path
from . import views
from .views import feedback_form
from .views import feedback_submit

urlpatterns = [
    path('', views.search_page, name='search_page'),
    path('search_results', views.search_results, name='search_results'),
    path('feedback/', feedback_form, name='feedback_form'),
    path('feedback-submit/', views.feedback_submit, name='feedback_submit')
]

