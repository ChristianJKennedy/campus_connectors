from django.core.mail import EmailMessage
from django.shortcuts import render, redirect
from django.contrib import messages
from main.models import Review, ReviewImage  # Update this import based on your project structure

def report_review_view(request, review_id):
    review = Review.objects.get(id=review_id)
    review_images = ReviewImage.objects.filter(review=review)

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        issue = request.POST.get('issue')
        description = request.POST.get('description', 'No additional information provided.')
        
        email_body = (
            f"Name: {name}\n"
            f"Email: {email}\n"
            f"Issue: {issue}\n"
            f"Description: {description}\n\n"
            f"Review Title: {review.title}\n"
            f"Review Content: {review.content}\n"
            f"Review Date: {review.date_created.strftime('%B %d, %Y')}\n"
            f"Business: {review.business.name}\n"
        )

        # Create an email message with attachment
        email = EmailMessage(
            subject=f"Reported Review: {review.title}",
            body=email_body,
            from_email=email,  # sender email
            to=['academicslist901@gmail.com'],  # Replace with your admin email
            reply_to=[email],  # sender email
        )

        # Attach images to email
        for img in review_images:
            email.attach_file(img.image.path)

        try:
            email.send(fail_silently=False)
            messages.success(request, "Your report has been sent successfully!")
        except Exception as e:
            messages.error(request, f"An error occurred while sending your report: {e}")
            print(e)

        # Redirect after POST
        return redirect('business_page', business_id=review.business.id)
    else:
        return render(request, 'ReportReview/report_review.html', {'review_id': review_id})


# A mock function, you would replace this with actual logic to retrieve review details
def get_review_details(review_id):
    # Here you'd get the review from the database
    # For example, using Django ORM:
    # review = Review.objects.get(id=review_id)
    # return str(review)
    # For now, return a placeholder string
    return "Review details placeholder based on review_id: " + str(review_id)
