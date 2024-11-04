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
        search_terms = searched.split()

        # Start with an empty Q object
        query = Q()

        for term in search_terms:
            query &= (Q(name__icontains=term) | 
                      Q(city__icontains=term) | 
                      Q(zip_code__icontains=term) |
                      Q(street_1__icontains=term) |
                      Q(street_2__icontains=term) |
                      Q(keywords__icontains=term))

        # Filter businesses based on the combined query
        businesses = Business.objects.filter(query)
        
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
<<<<<<< HEAD


=======
>>>>>>> 62c76080ec7a9d7e6f7b4a6596986183e190bb81
