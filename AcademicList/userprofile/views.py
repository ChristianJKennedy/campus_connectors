from django.shortcuts import render, redirect, get_object_or_404
from main.models import Categories, Business, Review, ReviewImage, UserProfile, NonEduBusinessOwner
from django.core.files.storage import FileSystemStorage
from .forms import UserForm, UserProfileForm
from business.forms import ReviewForm
from django.contrib.auth import get_user_model, logout
from django.contrib import messages
from django.utils import timezone
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse

User = get_user_model()
# Created the userprofile view to render the userprofile.html
def userprofile(request):
    user = request.user  # This is the current logged-in user
    reviews = Review.objects.filter(user=user).prefetch_related('images')
    tags = user.userprofile.tags.split(',') if user.userprofile.tags else []
    return render(request, 'userprofile.html', {
        'user': user,
        'reviews': reviews,
        'tags': tags,
        'is_owner': True  # Since it's the current user's profile, is_owner is always True
    })

def user_profile(request, username):
    user_profile = get_object_or_404(User, username=username)
    reviews = Review.objects.filter(user=user_profile).prefetch_related('images')
    return render(request, 'userprofile.html', {
        'user': user_profile,
        'reviews': reviews,
        'is_owner': request.user == user_profile
    })
def my_reviews(request):
    user = request.user
    reviews = Review.objects.filter(user=user).prefetch_related('images')

    sort_by = request.GET.get('sort_by', 'date_desc')  # Default sorting

    if sort_by == 'upvote':
        reviews = Review.objects.filter(user=user).order_by('-upvote')
    elif sort_by == 'downvote':
        reviews = Review.objects.filter(user=user).order_by('-downvote')
    elif sort_by == 'date_asc':
        reviews = Review.objects.filter(user=user).order_by('last_updated')
    elif sort_by == 'date_desc':
        reviews = Review.objects.filter(user=user).order_by('-last_updated')
    else:
        reviews = Review.objects.filter(user=user)

    return render(request, 'myreviews.html', {'user': user, 'reviews': reviews})

# Created the dashboard view to render the dashboard.html
def dashboard(request):
    categories = Categories.objects.all().count()
    business = Business.objects.all().count()
    user_profile = UserProfile.objects.all().count()
    user_business = Business.objects.filter(owner=request.user).count()
    # number of users who has business_owner = True
    business_owner = UserProfile.objects.filter(business_owner=True).count()
    
    # rendering the dashboard.html with the categories and business objects
    return render(request, 'dashboard.html', {'categories': categories, 'business': business, 'user_profile': user_profile, 'user_business': user_business, 'business_owner': business_owner})

# Admin can view all the users and flag them so that they can't review any business
def user_list(request):
    user_profile = UserProfile.objects.all()
    return render(request, 'user_list.html', {'user_profile': user_profile})

# Admin can flag a user so that they can't review any business
def flag_user(request, user_id):
    user_profile = get_object_or_404(UserProfile, user_id=user_id)
    user_profile.is_flagged = not user_profile.is_flagged
    user_profile.save()
    return redirect('user_list')

# Admin can see all business owners and can give permission to a non '.edu' email to create a business
def business_owner_list(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:  # Check if email is not empty
            non_edu = NonEduBusinessOwner(email=email)
            non_edu.save()
        else:
            messages.error(request, 'Email field cannot be empty.')
        # non_edu = NonEduBusinessOwner(email=email)
        # non_edu.save()
        return redirect('business_owner_list')
    # show people who has business_owner = True
    user_profile = UserProfile.objects.filter(business_owner=True)
    return render(request, 'business_owner_list.html', {'user_profile': user_profile})

# Created add_category_page to render the add_category.html
def add_category_page(request):
    categories = Categories.objects.all()
    businesses = Business.objects.all()

    if request.method == 'POST':
        if 'add_category' in request.POST:
            add_category(request)
        elif 'remove_category' in request.POST:
            remove_category(request)
    return render(request, 'add_category.html', {'categories': categories, 'businesses': businesses})

# Created Category Detail view to render the category_detail.html
def category_detail(request, category_id):
    category = Categories.objects.get(id=category_id)
    businesses = Business.objects.filter(category=category)
    return render(request, 'category_detail.html', {'category': category, 'businesses': businesses})

# Created add_business_page to render the add_business.html
def add_business_page(request):
    user = request.user
    user_profile = get_object_or_404(UserProfile, user=user)
    if user_profile.is_flagged:
        messages.error(request, 'You are flagged and cannot create a business')
        return render(request, 'add_business.html', {'user': user})

    categories = Categories.objects.all()
    businesses = user.businesses.all()

    if request.method == 'POST':
        if 'image' in request.FILES:
            uploaded_file = request.FILES['image']
            fs = FileSystemStorage()
            fs.save(uploaded_file.name, uploaded_file)
            name = fs.save(uploaded_file.name, uploaded_file)
            url = fs.url(name)
            if 'add_business' in request.POST:
                add_business(request)
            elif 'remove_business' in request.POST:
                remove_business(request)
    return render(request, 'add_business.html', {'categories': categories, 'businesses': businesses, 'user': user})

# defining each function

# add_category function to add a category
def add_category(request):
    if request.method == 'POST':
        name = request.POST['name']
        image = request.FILES.get('picture')  # Retrieve the uploaded image

        category = Categories(name=name, image=image)

        if image:
            category.image = image  # Assign the image to the category's picture field

        category.save()


# remove_category function to remove a category
def remove_category(request):
    category_id = request.POST['category_id']
    category = Categories.objects.get(id=category_id)
    category.delete()

# remove_business function to remove a business
def remove_business(request):
    business_id = request.POST['business_id']
    business = Business.objects.get(id=business_id)
    business.delete()
    return redirect('add_business')

# add_business function to add a business
def add_business(request):
    name = request.POST['business_name']
    hours_monday = request.POST.get('hours_monday')
    hours_tuesday = request.POST.get('hours_tuesday')
    hours_wednesday = request.POST.get('hours_wednesday')
    hours_thursday = request.POST.get('hours_thursday')
    hours_friday = request.POST.get('hours_friday')
    hours_saturday = request.POST.get('hours_saturday')
    hours_sunday = request.POST.get('hours_sunday')
    image = request.FILES['image']
    street_1 = request.POST['street_1']
    street_2 = request.POST.get('street_2', '')
    city = request.POST['city']
    state = request.POST['state']
    zip_code = request.POST['zip_code']
    category_id = request.POST['category']
    category = Categories.objects.get(id=category_id)
    keywords = request.POST['keywords']

    # Process keywords to ensure they have a space after each comma
    keywords_list = [keyword.strip() for keyword in keywords.split(',')]
    processed_keywords = ', '.join(keywords_list)

    business = Business(
        name=name,
        hours={
            "monday": hours_monday,
            "tuesday": hours_tuesday,
            "wednesday": hours_wednesday,
            "thursday": hours_thursday,
            "friday": hours_friday,
            "saturday": hours_saturday,
            "sunday": hours_sunday,
        },
        image=image,
        street_1=street_1,
        street_2=street_2,
        city=city,
        state=state,
        zip_code=zip_code,
        category=category,
        owner=request.user,
        keywords=processed_keywords  # Use the processed keywords
    )
    business.save()

    if request.user.email.endswith('.edu'):
        user_profile = UserProfile.objects.get(user=request.user)
        user_profile.business_owner = True
        user_profile.save()

    

def edit_profile(request):
    """
    View function that handles the editing of a user's profile.

    If the request method is POST, the function validates the user and profile forms,
    saves the changes to the database, and redirects to the user's profile page.
    If the request method is GET, the function renders the edit profile page with the
    user and profile forms pre-filled with the user's current information.
    """
    if request.method == 'POST':
        # If the request method is POST, validate the user and profile forms
        user_form = UserForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=request.user.userprofile)
        if user_form.is_valid() and profile_form.is_valid():
            # If both forms are valid, save the changes to the database
            user_form.save()
            profile_form.save()
            # Redirect to the user's profile page
            return redirect('userprofile')
    else:
        # If the request method is GET, render the edit profile page with the user and profile forms
        # pre-filled with the user's current information
        user_form = UserForm(instance=request.user)
        profile_form = UserProfileForm(instance=request.user.userprofile)
    return render(request, 'edit_profile.html', {'user_form': user_form, 'profile_form': profile_form})



def delete_profile(request):
    """
    A view function that deletes the user profile of the currently logged in user.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponseRedirect: A redirect to the home page.

    Raises:
        Http404: If the user profile does not exist.
    """

    # Get the user model
    User = get_user_model()

    # Get the user object for the currently logged in user
    user = User.objects.get(username=request.user.username)

    # Delete the user object
    user.delete()
    # Redirect to the home page
    return redirect('http://127.0.0.1:8000/')

def delete_review(request, review_id):
    if request.method == 'POST':  # Ensures this can only be triggered by a POST request
        review = get_object_or_404(Review, id=review_id, user=request.user)  # Ensure only the review owner can delete
        review.delete()
        return redirect('my_reviews')  # Redirects user to their reviews page after deletion
    
def edit_review(request, review_id):
    review = get_object_or_404(Review, id=review_id, user=request.user)
    if request.method == "POST":
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()

            # Deleting selected images
            images_to_delete = request.POST.getlist('images_to_delete')
            for image_id in images_to_delete:
                ReviewImage.objects.filter(id=image_id, review=review).delete()

            # Handling new images
            new_images = request.FILES.getlist('new_images')
            for image in new_images:
                ReviewImage.objects.create(review=review, image=image)
            
            # Redirecting user to business page or userprofile page
            source = request.GET.get('source')
            if source == 'business':
                business_id = request.POST.get('business_id')
                return redirect('business_page', business_id=business_id)
            elif source == 'my_reviews':
                return redirect('my_reviews')
            return redirect('userprofile')

    else:
        form = ReviewForm(instance=review)

    # Include existing images in context
    images = ReviewImage.objects.filter(review=review)
    return render(request, 'change_edit_form.html', {'form': form, 'review': review, 'images': images})


    
def confirm_delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    # Renders the confirm delete review page
    if request.method == 'GET':
        source = request.GET.get('source', 'userprofile')  # Default to user profile if no source
        business_id = request.GET.get('business_id')
        return render(request, 'confirm_delete_review.html', {
            'review': review, 
            'source': source,
            'business_id': business_id
        })

    # Deletes the review
    if request.method == 'POST':
        review.delete()
        source = request.POST.get('source')
        
        # Redirecting user to business page or userprofile page
        if source == 'business':
            business_id = request.POST.get('business_id')
            return redirect('business_page', business_id=business_id)
        elif source == 'my_reviews':
                return redirect('my_reviews')
        return redirect('userprofile')

    return render(request, 'confirm_delete_review.html', {'review': review})


def logout_view(request):
    logout(request)
    return redirect('login')
