from django.shortcuts import render, get_object_or_404, redirect
from main.models import Business, Review, ReviewImage, UserProfile, Categories, BusinessVote
from .forms import ReviewForm, ReviewReplyForm
from django.contrib import messages
from django.db.models import Count, Q
from main.models import ReviewVote

# Add this function to your views.py file
def get_embed_url(business):
    base_url = "https://www.google.com/maps/embed/v1/place?key=KEY_GOES_HERE&q="
    return base_url + business.name

def business_page(request, business_id):
    # Get the business object
    business = get_object_or_404(Business, id=business_id)

    # Generate the embed URL
    embed_url = get_embed_url(business)

    # Initialize the review form if the user is authenticated
    form = ReviewForm() if request.user.is_authenticated else None

    # Get sorting option from request
    sort = request.GET.get('sort', 'latest')  

    # Prepare base query for reviews with annotations for vote counts
    reviews_base_query = business.reviews.annotate(
        upvote_count=Count('review_votes', filter=Q(review_votes__vote_type='upvote')),
        downvote_count=Count('review_votes', filter=Q(review_votes__vote_type='downvote'))
    ).prefetch_related('images', 'review_replies')  

    # Apply sorting based on the selection
    if sort == 'upvotes':
        reviews = reviews_base_query.order_by('-upvote_count', '-last_updated')
    elif sort == 'downvotes':
        reviews = reviews_base_query.order_by('-downvote_count', '-last_updated')
    elif sort == 'earliest':
        reviews = reviews_base_query.order_by('last_updated')
    elif sort == 'latest':
        reviews = reviews_base_query.order_by('-last_updated')
    else:
        reviews = reviews_base_query.order_by('-last_updated')

    userprofile = None
    # Check if the user is authenticated
    if request.user.is_authenticated:
        userprofile = get_object_or_404(UserProfile, user=request.user)
        # Check if the user is flagged
        if userprofile.is_flagged:
            messages.error(request, 'You are flagged and cannot REVIEW a business')

    # Handle form submission for new reviews
    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST, request.FILES)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.business = business
            review.save()
            # Handle multiple images
            images = request.FILES.getlist('images')
            for image in images:
                ReviewImage.objects.create(review=review, image=image)
            return redirect('business_page', business_id=business.id)

    # Mark if the review is authored by the user
    for review in reviews:
        review.is_author = review.user == request.user

    return render(request, 'business/business_page.html', {
        'business': business,
        'reviews': reviews,
        'form': form,
        'userprofile': userprofile,
        'sort': sort,
        'embed_url': embed_url  # Add the embed URL to the context
    })

# Category page function
def category_page(request, category_id):
    category = get_object_or_404(Categories, id=category_id)
    sort = request.GET.get('sort', 'upvotes')

    if sort == 'upvotes':
        businesses = Business.objects.filter(category=category).annotate(
            upvote_count=Count('businessvote', filter=Q(businessvote__vote_type='upvote'))
        ).order_by('-upvote_count')
    elif sort == 'downvotes':
        businesses = Business.objects.filter(category=category).annotate(
            downvote_count=Count('businessvote', filter=Q(businessvote__vote_type='downvote'))
        ).order_by('-downvote_count')
    else:
        businesses = Business.objects.filter(category=category)

    context = {'category': category, 'businesses': businesses}
    return render(request, 'business/category.html', context)

# Upvote feature for business
def upvote_business(request, business_id):
    if not request.user.is_authenticated:
        return redirect('login')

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
            business.upvote += 1
            business.downvote -= 1
    else:
        business.upvote += 1

    business.save()
    return redirect('business_page', business_id=business_id)

# Downvote feature for business
def downvote_business(request, business_id):
    if not request.user.is_authenticated:
        return redirect('login')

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
            business.downvote += 1
            business.upvote -= 1
    else:
        business.downvote += 1

    business.save()
    return redirect('business_page', business_id=business_id)

# Upvote feature for reviews
def upvote_review(request, business_id, review_id):
    user = request.user
    review = get_object_or_404(Review, id=review_id)
    
    vote, created = ReviewVote.objects.get_or_create(user=user, review=review)
    
    if created or vote.vote_type == 'downvote':
        review.upvote += 1
        if vote.vote_type == 'downvote':
            review.downvote -= 1
        vote.vote_type = 'upvote'
        vote.save()
        review.save()

    return redirect('business_page', business_id=business_id)

# Downvote feature for reviews
def downvote_review(request, business_id, review_id):
    user = request.user
    review = get_object_or_404(Review, id=review_id)
    
    vote, created = ReviewVote.objects.get_or_create(user=user, review=review)
    
    if created or vote.vote_type == 'upvote':
        review.downvote += 1
        if vote.vote_type == 'upvote':
            review.upvote -= 1
        vote.vote_type = 'downvote'
        vote.save()
        review.save()

    return redirect('business_page', business_id=business_id)

# Flag feature for reviews
def flag_review(request, business_id, review_id):
    review = get_object_or_404(Review, id=review_id, business_id=business_id)
    if request.method == 'POST' and 'flag' in request.POST:
        review.is_flagged = True
        review.save()
    elif request.method == 'POST' and 'unflag' in request.POST:
        review.is_flagged = False
        review.save()
    return redirect('business_page', business_id=business_id)

# Create reply to review
def create_review_reply(request, business_id, review_id):
    business = get_object_or_404(Business, id=business_id)
    if not request.user.is_authenticated:
        return redirect('login')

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
