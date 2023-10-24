from django.shortcuts import render, redirect
from .models import Categories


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
