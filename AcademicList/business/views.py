from django.shortcuts import render, get_object_or_404, redirect
from main.models import Business, Review, UserProfile, Categories, BusinessVote
from .forms import ReviewForm, ReviewReplyForm
from django.contrib import messages

# business page function includes the review form
def business_page(request, business_id):
    # defining business (Ali)
    business = get_object_or_404(Business, id=business_id)
    # calling all the business reviews
    reviews = business.reviews.all()
    # calling form ReviewForm form form.py
    form = ReviewForm()
    
    #defining the users
    user = request.user
    owner = business.owner
    user_profile = None  # Initialize user_profile as None
    
    reply_forms = {}
    for review in reviews:
        if request.user.is_authenticated and business.owner == request.user:
            reply_forms[review.id] = ReviewReplyForm()

    if user.is_authenticated:  # Check if the user is authenticated
        user_profile = get_object_or_404(UserProfile, user=user)
        if user_profile.is_flagged:
            messages.error(request, 'You are flagged and cannot REVIEW a business')
            return render(request, 'business/business_page.html', {'business': business, 'reviews': reviews, 'form': form, 'userprofile': user_profile, 'reply_forms': reply_forms})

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
    if not request.user.is_authenticated:
        return redirect('login')  # Redirect to login if the user is not authenticated

    business = get_object_or_404(Business, id=business_id)

    vote, created = BusinessVote.objects.get_or_create(
        user=request.user, 
        business=business,
        defaults={'vote_type': 'upvote'}
    )

    if not created:
        if vote.vote_type == 'downvote':
            vote.vote_type = 'upvote'
            vote.save()
            # Adjust business votes accordingly
            business.upvote += 1
            business.downvote -= 1
        else:
            # User is trying to upvote again, you might want to handle this case.
            pass
    else:
        # New vote, increment the upvote count
        business.upvote += 1

    business.save()
    return redirect('business_page', business_id=business_id)


# downvote feature for business
def downvote_business(request, business_id):
    if not request.user.is_authenticated:
        return redirect('login')  # Redirect to login if the user is not authenticated

    business = get_object_or_404(Business, id=business_id)

    vote, created = BusinessVote.objects.get_or_create(
        user=request.user, 
        business=business,
        defaults={'vote_type': 'downvote'}
    )

    if not created:
        if vote.vote_type == 'upvote':
            vote.vote_type = 'downvote'
            vote.save()
            # Adjust business votes accordingly
            business.downvote += 1
            business.upvote -= 1
        else:
            # User is trying to downvote again, you might want to handle this case.
            pass
    else:
        # New vote, increment the downvote count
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


def create_review_reply(request, business_id, review_id):
    business = get_object_or_404(Business, id=business_id)
    if not request.user.is_authenticated:
        return redirect('login')

    # Check if the user is a business owner and owns the business
    user_profile = get_object_or_404(UserProfile, user=request.user)
    if not user_profile.business_owner or business.owner != request.user:
        messages.error(request, "You are not authorized to reply to this review.")
        return redirect('business_page', business_id=business_id)
    
    
    review = get_object_or_404(Review, id=review_id, business_id=business_id)
    if request.method == 'POST':
        form = ReviewReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.user = request.user
            reply.review = review
            reply.save()
            return redirect('business_page', business_id=business_id)
    else:
        form = ReviewReplyForm()

    return render(request, 'reply_form.html', {'form': form})