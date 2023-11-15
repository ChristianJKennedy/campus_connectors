from django.urls import path
from . import views
from django.conf import settings # (Ali)
from django.conf.urls.static import static # (Ali)

urlpatterns = [
    # business profile page
    path('business/<int:business_id>/', views.business_page, name='business_page'),
    
    # Category page
    path('category/<int:category_id>/', views.category_page, name='category_page'),
    
    # business upvote downvote routes
    path('business/<int:business_id>/upvote/', views.upvote_business, name='upvote_business'),
    path('business/<int:business_id>/downvote/', views.downvote_business, name='downvote_business'),
    # business review upvote downvote routes
    path('business/<int:business_id>/review/<int:review_id>/upvote/', views.upvote_review, name='upvote_review'),
    path('business/<int:business_id>/review/<int:review_id>/downvote/', views.downvote_review, name='downvote_review'),

    # business review reply route (Ali)
    path('business/<int:business_id>/review/<int:review_id>/reply/', views.create_review_reply, name='create_review_reply'),

    # review flag and un-flag route (Ali)
    path('business/<int:business_id>/review/<int:review_id>/flag/', views.flag_review, name='flag_review'),
    path('business/<int:business_id>/review/<int:review_id>/unflag/', views.flag_review, name='unflag_review'),
]

# (Ali)
# This will serve media files at the MEDIA_USER_URL path during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_USER_URL, document_root=settings.MEDIA_USER_ROOT)



    