from django.shortcuts import render, redirect
from main.models import Categories


def dashboard(request):
    if request.method == 'POST':
        # Add category
        if 'add_category' in request.POST:
            name = request.POST['name']
            category = Categories(name=name)
            category.save()
        # Remove category
        elif 'remove_category' in request.POST:
            category_id = request.POST['category_id']
            category = Categories.objects.get(id=category_id)
            category.delete()

    categories = Categories.objects.all()
    return render(request, 'dashboard.html', {'categories': categories})


def add_category(request):
    if request.method == 'POST':
        name = request.POST['name']
        category = Categories(name=name)
        category.save()
        return redirect('dashboard:category_list')
    return render(request, 'dashboard/add_category.html')


def remove_category(request, category_id):
    category = Categories.objects.get(id=category_id)
    category.delete()
    return redirect('dashboard:category_list')
