from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import *

router=DefaultRouter()
router.register('apartments',ApartmentAPIView,basename='apartment')
router.register('units',UnitAPIView,basename='unit')


urlpatterns=[
    path('',include(router.urls)),
]