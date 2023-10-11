from django.urls import path
from . import views

urlpatterns = [
    path('business/<int:business_id>/', views.business_page, name='business_page'),
    path('business/<int:business_id>/upvote/', views.upvote_business, name='upvote_business'),
    path('business/<int:business_id>/downvote/', views.downvote_business, name='downvote_business'),
    path('business/<int:business_id>/review/<int:review_id>/upvote/', views.upvote_review, name='upvote_review'),
    path('business/<int:business_id>/review/<int:review_id>/downvote/', views.downvote_review, name='downvote_review')

]
