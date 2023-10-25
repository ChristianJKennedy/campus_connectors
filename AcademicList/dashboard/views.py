from django.shortcuts import render, redirect
from .forms import CategoryForm
from main.models import Categories


def dashboard(request):
    if request.method == 'POST':
        if 'add_category' in request.POST:
            add_category(request)
        elif 'remove_category' in request.POST:
            remove_category(request)

    categories = Categories.objects.all()
    return render(request, 'dashboard.html', {'categories': categories})

def add_category(request):
    name = request.POST['name']
    category = Categories(name=name)
    category.save()

def remove_category(request):
    category_id = request.POST['category_id']
    category = Categories.objects.get(id=category_id)
    category.delete()