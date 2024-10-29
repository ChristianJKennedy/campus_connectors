from django.shortcuts import render, HttpResponse
from main.models import Business, Review, ReviewReply, Categories, User
from django.db.models import Q, F, FloatField, ExpressionWrapper, Case, When, Value

def search_page(request):
    user = request.user
    categories = Categories.objects.all()
    recommended_categories = categories[:8]
    return render(request, 'search/search_page.html', {'user': user, 'categories': categories, 'recommended_categories': recommended_categories})

def search_results(request):
    if request.method == "POST":
        searched = request.POST['searched']
        
        # Split the search terms for keywords
        search_terms = searched.split(',')
        
        # Filter businesses based on the search terms
        businesses = Business.objects.filter(
            Q(name__icontains=searched) | 
            Q(city__icontains=searched) | 
            Q(zip_code__icontains=searched) |
            Q(street_1__icontains=searched) |
            Q(Street_2__icontains=searched) |
            Q(keywords__icontains=searched)
        )
        
        for term in search_terms:
            businesses = businesses.filter(
                Q(keywords__icontains=term.strip())
            )
        
        # Calculate the upvote/downvote ratio, replacing zero values with 1
        businesses = businesses.annotate(
            ratio=ExpressionWrapper(
                Case(
                    When(downvote=0, then=F('upvote') / Value(1, output_field=FloatField())),
                    When(upvote=0, then=Value(1, output_field=FloatField())),
                    default=F('upvote') / F('downvote'),
                    output_field=FloatField()
                ),
                output_field=FloatField()
            )
        ).order_by("-ratio")
        
        return render(request, 'search/search_results.html', {'searched': searched, 'businesses': businesses})
    else:
        return HttpResponse("Page Not Found")
