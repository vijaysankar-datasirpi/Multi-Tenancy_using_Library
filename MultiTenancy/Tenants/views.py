from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Tenant,Domain
from .serializer import TenantSerializer,DomainSerializer

class Tenants(ModelViewSet):
    queryset=Tenant.objects.all()
    serializer_class=TenantSerializer

class Domains(ModelViewSet):
    queryset=Domain.objects.all()
    serializer_class=DomainSerializer