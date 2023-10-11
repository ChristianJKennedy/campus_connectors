from django.shortcuts import render, get_object_or_404, redirect
from main.models import Business, Review
from .forms import ReviewForm

# business page function includes the review form
def business_page(request, business_id):
    # defining business
    business = get_object_or_404(Business, id=business_id)
    # calling all the business reviews
    reviews = business.reviews.all()
    # calling form ReviewForm form form.py
    form = ReviewForm()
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
