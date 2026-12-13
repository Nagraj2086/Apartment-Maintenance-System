from rest_framework import serializers
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(
        write_only=True,
        min_length=8
    )
    password2=serializers.CharField(
        write_only=True
    )
    class Meta:
        model=User
        fields=[
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'phone',
            'password',
            'password2'
        ]

    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({
                'password': 'Passwords do not match.'
            })

        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')

        password = validated_data.pop('password')

        user = User.objects.create_user(
            password=password,
            role=User.Role.RESIDENT,
            **validated_data
        )

        return user


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=[
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'phone',
            'role',
            'date_joined'
        ]

        read_only_fields = [
            'id',
            'username',
            'role',
            'date_joined'
        ]


