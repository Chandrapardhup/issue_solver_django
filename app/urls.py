from django.urls import path 
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView


urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), ),
    path('register/', register_api),
    path('issues/', create_issue),
    path('issues/<int:pk>/', issue_detail),
]