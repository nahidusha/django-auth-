from django.urls import path
from .views import Home, UserProfile, RegisterView, logout_view, PublicData, dashboard  # Add dashboard import

urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('profile/', UserProfile.as_view(), name='profile'),
    path('register/', RegisterView.as_view(), name='register'),
    path('logout/', logout_view, name='logout'),
    path('public/', PublicData.as_view(), name='public'),
    path('dashboard/', dashboard, name='dashboard'),  # This should work now
]