from django.shortcuts import render
from main.models import Categories, Business



def dashboard(request):
    categories = Categories.objects.all()
    business = Business.objects.all()
    if request.method == 'POST':
        if 'add_category' in request.POST:
            add_category(request)
        elif 'remove_category' in request.POST:
            remove_category(request)
        elif 'add_business' in request.POST:
            add_business(request)     

    
    return render(request, 'dashboard.html', {'categories': categories, 'business': business})


def add_category(request):
    name = request.POST['name']
    category = Categories(name=name)
    category.save()


def remove_category(request):
    category_id = request.POST['category_id']
    category = Categories.objects.get(id=category_id)
    category.delete()
    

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
    
