from .models import *
from rest_framework import serializers

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__'
        read_only_fields=['id','created_at']
class WorkLogSerializer(serializers.ModelSerializer):
    updated_by_name = serializers.CharField(
        source='updated_by.username',
        read_only=True
    )
    class Meta:
        model=WorkLog
        fields='__all__'
        read_only_fields=[
            'id','updated_by','created_at'
        ]
class ComplaintSerializer(serializers.ModelSerializer):
    created_by_name=serializers.CharField(source='created_by.username',read_only=True)
    assigned_to_name=serializers.CharField(source='assigned_to.username',read_only=True,allow_null=True)
    category_name=serializers.CharField(source='category.name',read_only=True)
    work_logs = WorkLogSerializer(many=True, read_only=True)

    class Meta:
        model=Complaints
        fields='__all__'
        read_only_fields= [
            'id',
            'created_by',
            'assigned_to',
            'status',
            'created_at',
            'updated_at',
            'resolved_at',
            
        ]

