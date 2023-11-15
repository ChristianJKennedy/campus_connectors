from django.shortcuts import render, redirect
from main.models import Categories, Business
from .forms import UserForm, UserProfileForm
from django.contrib.auth import get_user_model
from django.db import models



# Created the userprofile view to render the userprofile.html
def userprofile(request):
    user = request.user
    return render(request, 'userprofile.html', {'user': user})

# Ctrated the dashboard view to render the dashboard.html
def dashboard(request):
    categories = Categories.objects.all()
    business = Business.objects.all()
    # calling each function based on the button pressed
    if request.method == 'POST':
        if 'add_category' in request.POST:
            add_category(request)
        elif 'remove_category' in request.POST:
            remove_category(request)
        elif 'add_business' in request.POST:
            add_business(request)     
    # rendering the dashboard.html with the categories and business objects
    return render(request, 'dashboard.html', {'categories': categories, 'business': business})

# defining each function

# add_category function to add a category
def add_category(request):
    name = request.POST['name']
    category = Categories(name=name)
    category.save()

# remove_category function to remove a category
def remove_category(request):
    category_id = request.POST['category_id']
    category = Categories.objects.get(id=category_id)
    category.delete()
    
# add_business function to add a business
def add_business(request):
    name = request.POST['business_name']
    hours = request.POST['hours']
    street_1 = request.POST['street_1']
    street_2 = request.POST['Street_2']
    city = request.POST['city']
    state = request.POST['state']
    zip_code = request.POST['zip_code']
    category_id = request.POST['category']
    category = Categories.objects.get(id=category_id)

    # creating a business object
    business = Business(
        name=name,
        hours=hours,
        street_1=street_1,
        Street_2=street_2,
        city=city,
        state=state,
        zip_code=zip_code,
        category=category,
        owner=request.user
    )
    business.save()
    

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

