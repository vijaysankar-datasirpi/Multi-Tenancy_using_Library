from django.urls import path,include
from .views import Tenants,Domains
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register(r'tenant',Tenants)
router.register(r'domain',Domains)

urlpatterns=[
    path('',include(router.urls))
]