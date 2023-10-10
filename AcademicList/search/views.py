from django.shortcuts import render, HttpResponse
from main.models import Business, Review, ReviewReply, Categories, User
from django.db.models import Q

# Create your views here.

def base_page(request):
    return render(request, 'search/base.html')

def search_results(request):
    if request.method == "POST":
        searched = request.POST['searched']
        businesses = Business.objects.filter(Q(name__icontains=searched) | Q(city__icontains=searched) | Q(zip_code__icontains=searched))
        return render(request, 'search/search_results.html', {'searched': searched, 'businesses': businesses})
    else:
        return HttpResponse("Page Not Found")