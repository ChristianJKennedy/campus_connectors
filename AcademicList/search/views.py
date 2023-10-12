from django.shortcuts import render, HttpResponse
from main.models import Business, Review, ReviewReply, Categories, User
#from django.db.models import Q
from django.db.models import Q, F, Value, FloatField
#allows you to return the first non-null expression in a list of expressions. 
#useful for cases where field's value might be NULL
from django.db.models.functions import Coalesce

def base_page(request):
    return render(request, 'search/base.html')

def search_results(request):
    if request.method == "POST":
        searched = request.POST['searched']
        businesses = Business.objects.filter(Q(name__icontains=searched) | Q(city__icontains=searched) | Q(zip_code__icontains=searched))
        return render(request, 'search/search_results.html', {'searched': searched, 'businesses': businesses})
    else:
        return HttpResponse("Page Not Found")
    
'''def sort_businesses(request):
    businesses = Business.objects.annotate(total_votes=F('upvote') - F('downvote')).order_by('-total_votes')
    
    for business in businesses:
        print(f"{business.name} - Upvote: {business.upvote}, Downvote: {business.downvote}, Total Votes: {business.total_votes}")
    
    return render(request, 'search/sorted_businesses.html', {'businesses': businesses})'''


def sort_businesses(request):
     # Calculate the upvote-to-downvote ratio for each business.
    # We use the Coalesce function to handle cases where downvote might be 0 (division by zero).
    # In such cases, Coalesce returns 0 as the default value for the ratio.
    # This ensures that we always have a valid floating-point ratio.
    businesses = Business.objects.annotate(
        upvote_downvote_ratio=Coalesce(F('upvote') / nullif(F('downvote'), 0), # Calculate the ratio (upvote / downvote)
        Value(0, output_field=FloatField())) # Default value of 0 for cases where downvote is 0
    ).order_by('-upvote_downvote_ratio')

    # Render the sorted businesses in the 'sorted_businesses.html' template.
    return render(request, 'search/sorted_businesses.html', {'businesses': businesses})