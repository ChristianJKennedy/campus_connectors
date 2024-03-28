from django.shortcuts import render
from . import views

 
# Create your views here.

def base_page(request):
    user = request.user
    return render(request, 'main/base.html', {'user': user})

def about_us(request):
    return render(request, 'main/about_us.html')
