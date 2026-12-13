from .models import *
from rest_framework import serializers

class ApartmentSerializer(serializers.ModelSerializer):
    total_units=serializers.ReadOnlyField()

    class Meta:
        model=Apartment
        fields='__all__'
        read_only_fields=['id','created_at']

class UnitSerializer(serializers.ModelSerializer):
    apartment_name=serializers.CharField(source='apartment.name',read_only=True)
    class Meta:
        model=Unit
        fields='__all__'
        read_only_fields=['id','created_at']


