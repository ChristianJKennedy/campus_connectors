from django.shortcuts import render, get_object_or_404, redirect
from main.models import Business, Review, ReviewReply
from .forms import ReviewForm, ReviewReplyForm

# business page function includes the review form
def business_page(request, business_id):
    # defining business
    business = get_object_or_404(Business, id=business_id)
    # calling all the business reviews
    reviews = business.reviews.all()
    # calling form ReviewForm form form.py
    form = ReviewForm()
 
    #calling the ReviewReplyForm from form.py (Ali)
    reply_form = ReviewReplyForm()

    #Review feature
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.business = business
            review.save()
            return redirect('business_page', business_id=business.id)
        
    return render (request, 'business/business_page.html', {'business': business, 'reviews': reviews, 'form': form})
    
# upvote feature for business
def upvote_business(request, business_id):
    business = get_object_or_404(Business, id=business_id)
    business.upvote += 1
    business.save()

    return redirect('business_page', business_id=business_id)

# downvote feature for business
def downvote_business(request, business_id):
    business = get_object_or_404(Business, id=business_id)
    business.downvote += 1
    business.save()
    
    return redirect('business_page', business_id=business_id)

# upvote feature for reviews
def upvote_review(request, business_id, review_id):
    review = get_object_or_404(Review, id=review_id)
    review.upvote += 1
    review.save()
    
    return redirect('business_page', business_id=business_id)

# downvote feature for reviews
def downvote_review(request, business_id, review_id):
    review = get_object_or_404(Review, id=review_id)
    review.downvote += 1
    review.save()
    
    return redirect('business_page', business_id=business_id)


# reply feature for reviews
def create_review_reply(request, business_id, review_id):
    business = get_object_or_404(Business, id=business_id)
    review = get_object_or_404(Review, id=review_id)
    if request.method == 'POST':
        reply_form = ReviewReplyForm(request.POST)
        if reply_form.is_valid():
            reply = reply_form.save(commit=False)
            reply.user = request.user
            reply.review = review
            reply.save()
            return redirect('business_page', business_id=business.id)
    else:
        reply_form = ReviewReplyForm()
        
    return render(request, 'business/business_page.html', {'form': reply_form, 'review': review, 'business': business})

