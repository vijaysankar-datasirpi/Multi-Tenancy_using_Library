from django.urls import path,include
from .views import Students
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register(r'students',Students)

urlpatterns=[
    path('',include(router.urls)),
]