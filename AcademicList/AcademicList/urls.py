"""AcademicList URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.core.mail import send_mail


urlpatterns = [
    path('', include("main.urls")),
    path('', include('search.urls')),
    path('', include('business.urls')),
    path('', include('userprofile.urls')),
    path('admin/', admin.site.urls),
    path('', include('authentication.urls')),
    path('contact-us/', include('ContactUs.urls')), #Link to ContactUs
    path('settings/', include('accountsettings.urls')), # New line
    path('', include('main.urls')), #Link to about us
    path('report-review/', include('ReportReview.urls')),
] 

# (Ali & Amer & Omarcus & Jimmy)
# # This will serve media files at the MEDIA_BUSINESS_URL path during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_USER_URL, document_root=settings.MEDIA_USER_ROOT)
    urlpatterns += static(settings.MEDIA_BUSINESS_URL, document_root=settings.MEDIA_BUSINESS_ROOT)
    urlpatterns += static(settings.MEDIA_CATEGORIES_URL, document_root=settings.MEDIA_CATEGORIES_ROOT)
    urlpatterns += static(settings.MEDIA_REVIEWS_URL, document_root=settings.MEDIA_REVIEWS_ROOT)


