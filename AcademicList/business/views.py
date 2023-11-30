from django.shortcuts import render, get_object_or_404, redirect
from main.models import Business, Review, UserProfile, Categories
from .forms import ReviewForm, ReviewReplyForm
from django.contrib.auth.models import AnonymousUser
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# business page function includes the review form
def business_page(request, business_id):
    # defining business (Ali)
    business = get_object_or_404(Business, id=business_id)
    # calling all the business reviews
    reviews = business.reviews.all()
    # calling form ReviewForm form form.py
    form = ReviewForm()

    user = request.user
    user_profile = None  # Initialize user_profile as None

    if user.is_authenticated:  # Check if the user is authenticated
        user_profile = get_object_or_404(UserProfile, user=user)
        if user_profile.is_flagged:
            messages.error(request, 'You are flagged and cannot REVIEW a business')
            return render(request, 'business/business_page.html', {'business': business, 'reviews': reviews, 'form': form, 'userprofile': user_profile})

    #Review feature
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.business = business
            review.save()
            return redirect('business_page', business_id=business.id)
        
    if request.user.is_authenticated:
        userprofile = get_object_or_404(UserProfile, user=request.user)
        return render(request, 'business/business_page.html', {'business': business, 'reviews': reviews, 'userprofile': userprofile, 'form': form})
    else:
        return render(request, 'business/business_page.html', {'business': business, 'reviews': reviews})
    
# category page function
def category_page(request, category_id):
    category = get_object_or_404(Categories, id=category_id)
    businesses = Business.objects.filter(category=category)
    return render(request, 'business/category.html', {'category': category, 'businesses': businesses})    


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

# flag feature for reviews (Ali)
def flag_review(request, business_id, review_id):
    review = get_object_or_404(Review, id=review_id, business_id=business_id)
    if request.method == 'POST' and 'flag' in request.POST:
        review.is_flagged = True
        review.save()
    elif request.method == 'POST' and 'unflag' in request.POST:
        review.is_flagged = False
        review.save()
    return redirect('business_page', business_id=business_id)


# reply feature for reviews (Ali)
def create_review_reply(request, business_id, review_id):
    # initializing business, review, and reviewreply objects
    business = get_object_or_404(Business, id=business_id)
    review = get_object_or_404(Review, id=review_id, business_id=business_id)
    reviewreply = review.review_replies

    # calling the ReviewReplyForm from form.py
    # initializing the review reply object
    reply_form = ReviewReplyForm()
    if request.method == 'POST':
        reply_form = ReviewReplyForm(request.POST)
        if reply_form.is_valid():
            review_reply = reply_form.save(commit=False)
            review_reply.user = request.user
            review_reply.review = review
            review_reply.save()
            return redirect('business_page', business_id=business.id)
    else:
        reply_form = ReviewReplyForm()
        
    return render(request, 'business/business_page.html', {'form': reply_form, 'reviewreply': reviewreply, 'review': review, 'business': business})


