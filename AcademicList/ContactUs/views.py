from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.conf import settings
from django.contrib import messages

def contact_view(request):
    if request.method == 'POST':
        # Extract data from the form
        name = request.POST.get('name')
        email = request.POST.get('email')
        issue = request.POST.get('issue')
        description = request.POST.get('description', 'No additional information provided.')

        # Construct the email content
        message = f"Name: {name}\nEmail: {email}\nIssue: {issue}\nDescription: {description}"
        
        try:
            send_mail(
                subject=f"New Contact Us Message Regarding: {issue}",
                message=message,
                from_email=email,
                recipient_list=['academicslist901@gmail.com'],  # Replace with your actual email
                fail_silently=False,
            )
            messages.success(request, "Your email has been sent successfully!")
        except Exception as e:
            messages.error(request, "An error occurred while sending your email.")
            print(e)  # For debugging
        
        return redirect('contact')
    else:
        return render(request, 'ContactUs/contact.html')
