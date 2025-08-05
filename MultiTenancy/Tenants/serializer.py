from .models import Tenant,Domain
from rest_framework import serializers

class TenantSerializer(serializers.ModelSerializer):
    model=Tenant
    fields='__all__'

class DomainSerializer(serializers.ModelSerializer):
    model=Domain
    fields='__all__'