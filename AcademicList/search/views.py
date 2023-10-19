from django.shortcuts import render, HttpResponse
from main.models import Business, Review, ReviewReply, Categories, User
from django.db.models import Q, F, Value, FloatField

def base_page(request):
    return render(request, 'search/base.html')

def search_results(request):
    if request.method == "POST":
        searched = request.POST['searched']
        businesses = Business.objects.filter(Q(name__icontains=searched) | Q(city__icontains=searched) | Q(zip_code__icontains=searched)).annotate(ratio=F('upvote') / F('downvote')).order_by("-ratio")
        return render(request, 'search/search_results.html', {'searched': searched, 'businesses': businesses})
    else:
        return HttpResponse("Page Not Found")