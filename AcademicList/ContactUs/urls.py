from django.urls import path
from .views import contact_view
 #url for contact us page
 #Vishal Sprint 2
urlpatterns = [
    path('contact/', contact_view, name='contact'),
]