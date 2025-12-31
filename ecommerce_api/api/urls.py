
from django.urls import path
from .  import views

urlpatterns = [
    path('signup/', views.SignUPView.as_view(), name='signup'),
    path('signin/', views.SignInView.as_view(), name='signin'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('change-password/', views.UserPasswordChangeView.as_view(), name='change-password'),
    path('request-reset-email/', views.RequestPasswordResetEmailView.as_view(), name='request-reset-email'),
    path('reset-password/<uid>/<token>/', views.UserPasswordResetView.as_view(), name='reset-password'),

    # Product and Category URLs
    path('products/', views.ProductListCreateView.as_view(), name='product-list-create'),
    path('categories/', views.CategoryListCreateView.as_view(), name='category-list-create'),
    
]