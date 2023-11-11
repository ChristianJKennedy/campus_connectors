from django.shortcuts import render
from main.models import Categories, Business
from django.core.files.storage import FileSystemStorage



# Created the userprofile view to render the userprofile.html
def userprofile(request):
    user = request.user
    return render(request, 'userprofile.html', {'user': user})

# Created the dashboard view to render the dashboard.html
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
    categories = Categories.objects.all()
    businesses = user.businesses.all()

    if request.method == 'POST':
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
    name = request.POST['name']
    category = Categories(name=name)
    category.save()

# remove_category function to remove a category
def remove_category(request):
    category_id = request.POST['category_id']
    category = Categories.objects.get(id=category_id)
    category.delete()

# remove_business function to remove a business
def remove_business(request):
    business_id = request.POST['business_id']
    business = Categories.objects.get(id=business_id)
    business.delete()
    
# add_business function to add a business
def add_business(request):
    name = request.POST['business_name']
    hours = request.POST['hours']
    image = request.FILES['image']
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
        image=image,
        street_1=street_1,
        Street_2=street_2,
        city=city,
        state=state,
        zip_code=zip_code,
        category=category,
        owner=request.user
    )
    business.save()
    
