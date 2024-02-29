from django import forms
from main.models import Review, ReviewReply

# Creating the review form with it's fields: title and content
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['title', 'content', 'image']

# Creating the review reply form with it's fields: content      (Ali)
class ReviewReplyForm(forms.ModelForm):
    class Meta:
        model = ReviewReply
        fields = ['content']
