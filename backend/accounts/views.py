from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import permissions,status
from .serializers import *
from rest_framework.response import Response
# Create your views here.


class RegisterAPIView(APIView):
    permission_classes=[permissions.AllowAny]
    def post(self,request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class ProfileAPIView(APIView):
    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):
        serializer=UserProfileSerializer(request.user)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def patch(self,request):
        serializer=UserProfileSerializer(request.user,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



