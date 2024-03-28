from django.shortcuts import render, get_object_or_404, redirect
from main.models import Business, Review, ReviewImage, UserProfile, Categories, BusinessVote
from .forms import ReviewForm, ReviewReplyForm
from django.contrib import messages
from django.db.models import Count, Q, F
from main.models import ReviewVote

# business page function includes the review form
def business_page(request, business_id):
    # defining business (Ali)
    business = get_object_or_404(Business, id=business_id)
    # calling all the business reviews
    reviews = business.reviews.all()
    # calling form ReviewForm form form.py
    form = ReviewForm()

    sort = request.GET.get('sort', 'upvotes')  # Default sort by upvotes

    # Prepare the base query with annotations for vote counts
    reviews_base_query = business.reviews.annotate(
        upvote_count=Count('review_votes', filter=Q(review_votes__vote_type='upvote')),
        downvote_count=Count('review_votes', filter=Q(review_votes__vote_type='downvote'))
    )

    # Apply sorting based on the selection
    if sort == 'upvotes':
        reviews = reviews_base_query.order_by('-upvote_count', '-date_created')
    elif sort == 'downvotes':
        reviews = reviews_base_query.order_by('-downvote_count', '-date_created')
    elif sort == 'earliest':
        reviews = reviews_base_query.order_by('date_created')  # Sort by earliest date
    elif sort == 'latest':
        reviews = reviews_base_query.order_by('-date_created')  # Sort by latest date
    else:  # Default sort by date (latest)
        reviews = reviews_base_query.order_by('-date_created')

    #defining the users
    user = request.user
    owner = business.owner
    user_profile = None  # Initialize user_profile as None
    
    
    reply_forms = {}
    for review in reviews:
        review.upvote_count = ReviewVote.objects.filter(review=review, vote_type='upvote').count()
        review.downvote_count = ReviewVote.objects.filter(review=review, vote_type='downvote').count()

        if request.user.is_authenticated and business.owner == request.user:
            reply_forms[review.id] = ReviewReplyForm()

    if user.is_authenticated:  # Check if the user is authenticated
        user_profile = get_object_or_404(UserProfile, user=user)
        if user_profile.is_flagged:
            messages.error(request, 'You are flagged and cannot REVIEW a business')
            return render(request, 'business/business_page.html', {'business': business, 'reviews': reviews, 'form': form, 'userprofile': user_profile, 'reply_forms': reply_forms})
        
    #Review feature
    if request.method == 'POST':
        form = ReviewForm(request.POST, request.FILES)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.business = business
            review.save()

            #handling multiple images
            images = request.FILES.getlist('images')
            for image in images:
                ReviewImage.objects.create(review=review, image=image)
            return redirect('business_page', business_id=business.id)          

    if request.user.is_authenticated:
        userprofile = get_object_or_404(UserProfile, user=request.user)
        return render(request, 'business/business_page.html', {'business': business, 'reviews': reviews, 'userprofile': userprofile, 'form': form})
    else:
        return render(request, 'business/business_page.html', {'business': business, 'reviews': reviews})
    
# category page function
def category_page(request, category_id):
    category = get_object_or_404(Categories, id=category_id)
    sort = request.GET.get('sort', 'default')

    if sort == 'upvotes':
        businesses = Business.objects.filter(category=category).annotate(upvote_count=Count('businessvote', filter=Q(businessvote__vote_type='upvote'))).order_by('-upvote_count')
    elif sort == 'downvotes':
        businesses = Business.objects.filter(category=category).annotate(downvote_count=Count('businessvote', filter=Q(businessvote__vote_type='downvote'))).order_by('-downvote_count')
    else:
        businesses = Business.objects.filter(category=category)

    context = {'category': category, 'businesses': businesses}
    return render(request, 'business/category.html', context)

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
    user = request.user
    review = get_object_or_404(Review, id=review_id)
    
    # Check if user has already voted on this review
    vote, created = ReviewVote.objects.get_or_create(user=user, review=review)
    
    if created or vote.vote_type == 'downvote':
        # If the user hasn't voted or has downvoted, allow upvote
        review.upvote += 1
        if vote.vote_type == 'downvote':
            review.downvote -= 1
        vote.vote_type = 'upvote'
        vote.save()
        review.save()

    return redirect('business_page', business_id=business_id)


# downvote feature for reviews
def downvote_review(request, business_id, review_id):
    user = request.user
    review = get_object_or_404(Review, id=review_id)
    
    # Check if user has already voted on this review
    vote, created = ReviewVote.objects.get_or_create(user=user, review=review)
    
    if created or vote.vote_type == 'upvote':
        # If the user hasn't voted or has upvoted, allow downvote
        review.downvote += 1
        if vote.vote_type == 'upvote':
            review.upvote -= 1
        vote.vote_type = 'downvote'
        vote.save()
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
