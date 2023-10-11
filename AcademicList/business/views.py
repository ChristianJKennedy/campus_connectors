from django.shortcuts import render, get_object_or_404
from main.models import Business

# Create your views here.
def business_page(request, business_id):
    business = get_object_or_404(Business, id=business_id)
    return render (request, 'business/business_page.html', {'business': business})
    