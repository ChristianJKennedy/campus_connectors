from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('dashboard', views.dashboard, name='dashboard'),
    path('userprofile', views.userprofile, name='userprofile'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('add_category', views.add_category_page, name='add_category'),
    path('category_detail/<int:category_id>', views.category_detail, name='category_detail'),
    path('add_business', views.add_business_page, name='add_business'),
    path('remove_business/', views.remove_business, name='remove_business'),
    path('edit_profile', views.edit_profile, name='edit_profile'),
    path('delete_profile', views.delete_profile, name='delete_profile'),
    path('user_list', views.user_list, name='user_list'),
    path('business_owner_list', views.business_owner_list, name='business_owner_list'),
    path('users/flag/<int:user_id>/', views.flag_user, name='flag_user'),
    path('myreviews/', views.my_reviews, name='my_reviews'),
    path('delete_review/<int:review_id>/',views.delete_review, name='delete_review'),
    path('confirm_delete_review/<int:review_id>/', views.confirm_delete_review, name='confirm_delete_review'),
    path('edit_review/<int:review_id>/', views.edit_review, name='edit_review'),
    path('profile/<str:username>/', views.user_profile, name='user_profile'),

]
