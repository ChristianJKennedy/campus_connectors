from django.shortcuts import render, HttpResponse
from main.models import Business, Review, ReviewReply, Categories, User
# from django.db.models import Q, F, Value, FloatField

def base_page(request):
    return render(request, 'search/base.html')

# def search_results(request):
#     if request.method == "POST":
#         searched = request.POST['searched']
#         businesses = Business.objects.filter(Q(name__icontains=searched) | Q(city__icontains=searched) | Q(zip_code__icontains=searched)).annotate(ratio=F('upvote') / F('downvote')).order_by("-ratio")
#         return render(request, 'search/search_results.html', {'searched': searched, 'businesses': businesses})
#     else:
#         return HttpResponse("Page Not Found")
from django.db.models import Q, F, FloatField, ExpressionWrapper, Case, When, Value

def search_results(request):
    if request.method == "POST":
        searched = request.POST['searched']

        businesses = Business.objects.filter(Q(name__icontains=searched) | Q(city__icontains=searched) | Q(zip_code__icontains=searched))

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
