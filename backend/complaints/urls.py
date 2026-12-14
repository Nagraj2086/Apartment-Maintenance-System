from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import *
router=DefaultRouter()
router.register('categories',CategoryAPIView,basename='category')
router.register('complaints',ComplaintAPIView,basename='complaint')

urlpatterns=[
    path('',include(router.urls)),
]