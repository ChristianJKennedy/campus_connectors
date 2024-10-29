from django.db import models
from django.contrib.auth.models import User

import pyotp


# Since this is the main app, I put all the models needed in here
# To call any of these models in another app, use the 'from main.models import <model name>'

# This model extends from the defaut Django user model since Django already have user features
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=255, default="")
    last_name = models.CharField(max_length=255, default="")
    image = models.ImageField(upload_to='user_images/', default='static/icons/Profile.svg')
    street_1 = models.CharField(max_length=255, default="")
    street_2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=255, default="")
    state = models.CharField(max_length=255, default="")
    zip_code = models.IntegerField(default=0)
    agreement = models.BooleanField(default=False) 
    admin = models.BooleanField(default=False)
    business_owner = models.BooleanField(default=False)
    is_flagged = models.BooleanField(default=False)
    #Bio
    bio = models.TextField(max_length=255, default="")
    field_of_study = models.CharField(max_length=255, default="")
    tags = models.CharField(max_length=255, default="")
    pronouns = models.CharField(max_length=255, default="")
    linkedin_link = models.CharField(max_length=255, default="")
    google_scholar_link = models.CharField(max_length=255, default="")
    university_webpage = models.CharField(max_length=255, default="")

    #2FA OTP
    otp_secret_key = models.CharField(max_length=100, default=pyotp.random_base32())
    otp = models.CharField(max_length=6, blank=True, null=True)
    otp_created_at = models.DateTimeField(blank=True, null=True)
    has_completed_2fa = models.BooleanField(default=False) # This is to check if the user has completed 2FA setup
    otp_counter = models.IntegerField(default=0) # This is to count the number of times the user has tried to enter the OTP code
    
    def __str__(self):
        return self.user.username
    
    # Creates a TOTP code from the user's secret key. This goes through the otp algorithm to generate an otp code from the secret key (bunch of string of random characters). It also sets the interval to 900 seconds (15 minutes) so that the code will remain valid for 15 minutes.
    def get_totp(self):
        totp = pyotp.TOTP(self.otp_secret_key, interval=900)
        return totp.now()
    
    # Creates a HOTP (Hash-based Message Authentication Code) code from the user's secret key. This goes through the otp algorithm to generate an otp code from the secret key.
    def get_hotp(self):
        hotp = pyotp.HOTP(self.otp_secret_key)
        self.otp_counter += 1
        self.save()
        return hotp.at(self.otp_counter)

    

# I made the name plurar for this model so that the reference will be easier instead of having Categorys.
class Categories(models.Model):
    image = models.ImageField(upload_to='category_images/', default='null')
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
# Each business is enrolled under a category, created by a user
class Business(models.Model):
    name = models.CharField(max_length=50)
    hours = models.CharField(max_length=255)
    image = models.ImageField(upload_to='business_images/')
    upvote = models.IntegerField(default=0)
    downvote = models.IntegerField(default=0)
    street_1 = models.CharField(max_length=255)
    Street_2 = models.CharField(max_length=255, blank=True, null=True)
    map_link = models.CharField(max_length=500, default="")
    city = models.CharField(max_length=255)
    state = models.CharField(max_length=255)
    zip_code = models.IntegerField()
    verified = models.BooleanField(default=False)
    category = models.ForeignKey(Categories, on_delete=models.CASCADE)
    owner = models.ForeignKey(User, related_name='businesses', on_delete=models.CASCADE)
    keywords = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.name

# Each Review should be linked to a business, created by a user
class Review(models.Model):
    title = models.CharField(max_length=255, default="")
    content = models.TextField(default="")
    upvote = models.IntegerField(default = 0)
    downvote = models.IntegerField(default = 0)
    date_created = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    is_flagged = models.BooleanField(default = False)
    business = models.ForeignKey(Business, related_name='reviews', on_delete=models.CASCADE,  blank=True, null=True)
    user = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)

    def __str__(self):
        return self.content
    
class ReviewImage(models.Model):
    review = models.ForeignKey(Review, related_name = "images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to = 'reviews_images/')
    

# Each Review Reply should be linked to a review, created by a business owner
class ReviewReply(models.Model):
    review = models.ForeignKey(Review, related_name='review_replies', on_delete=models.CASCADE)
    content = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, related_name='review_replies', on_delete=models.CASCADE)
    
    def __str__(self):
        return self.content   
    
class BusinessVote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    vote_type = models.CharField(max_length=10)  # 'upvote' or 'downvote'

    class Meta:
        unique_together = ('user', 'business')

class ReviewVote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='review_votes')
    vote_type = models.CharField(max_length=10) # 'upvote' or 'downvote'

    class Meta:
        unique_together = ('user', 'review')

    def __str__(self):
        vote = 'Upvote' if self.vote_type == 'upvote' else 'Downvote'
        return f"{self.user.username} {vote} on Review ID {self.review.id}"
    
    
class NonEduBusinessOwner(models.Model):
    email = models.CharField(max_length=255, unique=True)
    
    def __str__(self):
        return self.email