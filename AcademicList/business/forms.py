from django import forms
from main.models import Review, ReviewReply

# Creating the review form with it's fields: title and content
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['title', 'content']


# Creating the review reply form with it's fields: content      (Ali)
class ReviewReplyForm(forms.ModelForm):
    class Meta:
        model = ReviewReply
        fields = ['title', 'content']

    def __init__(self, *args, **kwargs):
        super(ReviewReplyForm, self).__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({'class': 'new-review-container title'})
        self.fields['content'].widget.attrs.update({'class': 'new-review-container content'})
