from django.contrib import admin
from .models import UserProfile, Categories, Business, Review, ReviewReply

# Register your models here.
admin.site.register(UserProfile)
admin.site.register(Categories)
admin.site.register(Business)
admin.site.register(Review)
admin.site.register(ReviewReply)