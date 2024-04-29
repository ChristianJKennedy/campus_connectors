from django.contrib import admin
from .models import UserProfile, Categories, Business, Review, ReviewReply, ReviewImage

# Inline model admin to show images on the review admin page
class ReviewImageInline(admin.TabularInline):
    model = ReviewImage
    extra = 0  # Prevents Django from displaying a bunch of empty rows for adding new images

class ReviewAdmin(admin.ModelAdmin):
    readonly_fields = ('date_created', 'last_updated',)
    inlines = [ReviewImageInline,]  # Add ReviewImage inline

# Register your models here.
admin.site.register(UserProfile)
admin.site.register(Categories)
admin.site.register(Business)
admin.site.register(Review, ReviewAdmin)
admin.site.register(ReviewReply)