from django.urls import path
from . import views
from django.conf import settings # (Ali)
from django.conf.urls.static import static # (Ali)

urlpatterns = [
    path('', views.base_page, name='base'),
    path('search_results', views.search_results, name='search_results')
]

# (Ali)
# # This will serve media files at the MEDIA_BUSINESS_URL path during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_BUSINESS_URL, document_root=settings.MEDIA_BUSINESS_ROOT)