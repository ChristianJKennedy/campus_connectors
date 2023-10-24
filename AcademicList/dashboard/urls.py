from django.urls import path
from . import views

urlpatterns = [
    path('add_category/', views.add_category, name='add_category'),
    path('remove_category/<int:category_id>/',views.remove_category, name='remove_category'),
]
