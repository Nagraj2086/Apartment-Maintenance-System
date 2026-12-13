from django.urls import path,include
from rest_framework_simplejwt.views import TokenObtainPairView
from .views import *
urlpatterns=[
    path('register/',RegisterAPIView.as_view()),
    path('login/',TokenObtainPairView.as_view()),
    path('profile/',ProfileAPIView.as_view()),
]