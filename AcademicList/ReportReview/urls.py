from django.urls import path
from .views import report_review_view

urlpatterns = [
    # Assume that 'report_review' is the name of the function in your views.py
    # The '<int:review_id>/' part captures an integer from the URL and passes it as an argument to the view
    path('<int:review_id>/', report_review_view, name='report_review'),
]