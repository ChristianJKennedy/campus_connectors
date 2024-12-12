from django.shortcuts import render, HttpResponse, get_object_or_404
from main.models import Business, Review, ReviewReply, Categories, User, BusinessVote
from django.db.models import Q, F, FloatField, ExpressionWrapper, Case, When, Value, Count
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
import json

def get_top_upvoted_businesses():
    return Business.objects.annotate(upvote_count=Count('businessvote', filter=Q(businessvote__vote_type='upvote'))).order_by('-upvote_count')[:4]

def search_page(request):
    user = request.user
    categories = Categories.objects.all()
    recommended_categories = categories[:8]
    top_upvoted_businesses = get_top_upvoted_businesses()
    
    return render(request, 'search/search_page.html', {
        'user': user, 
        'categories': categories, 
        'recommended_categories': recommended_categories,
        'top_upvoted_businesses': top_upvoted_businesses
    })

def feedback_form(request):
    # Logic to handle feedback form submission
    return render(request, 'feedback_form.html')

def feedback_submit(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        rating = data.get('rating')
        dislike = data.get('dislike')
        suggestions = data.get('suggestions')
        
        # Here you would typically save the feedback to the database or perform other logic
        
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'failed'}, status=400)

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

def feedback_submit(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        
        rating = data.get('rating')
        suggestions = data.get('suggestions')
        
        # Prepare the email content
        subject = 'New Feedback Submission'
        message = f"Rating: {rating}\nSuggestions: {suggestions}"
        from_email = settings.DEFAULT_FROM_EMAIL  # or use a specific email address
        
        # Send email 
        send_mail(
            subject,
            message,
            from_email,
            ['academicslist901@gmail.com'],  # replace with your email address
            fail_silently=False,
        )
        
        return JsonResponse({'status': 'success'})
    else:
        return JsonResponse({'status': 'error'}, status=400)
