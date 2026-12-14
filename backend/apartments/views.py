from django.shortcuts import render,get_object_or_404
from rest_framework.viewsets import ViewSet
# Create your views here.
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.status import *

class ApartmentAPIView(ViewSet):
    permission_classes=[IsAuthenticated]
    def list(self,request):
        apartments=Apartment.objects.all().order_by('-created_at')
        serializer=ApartmentSerializer(apartments,many=True)
        return Response(serializer.data,status=HTTP_200_OK)

    def create(self,request):
        serializer=ApartmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_201_CREATED)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)

    def retrieve(self,request,pk):
        apartment=get_object_or_404(Apartment,pk=pk)
        serializer=ApartmentSerializer(apartment)
        return Response(serializer.data,status=HTTP_200_OK)

    def partial_update(self,request,pk):
        apartment=get_object_or_404(Apartment,pk=pk)
        serializer=ApartmentSerializer(apartment,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_200_OK)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)

    def destroy(self,request,pk):
        apartment=get_object_or_404(pk=pk)
        apartment.delete()
        return Response(status=HTTP_204_NO_CONTENT)




class UnitAPIView(ViewSet):
    permission_classes=[IsAuthenticated]
    def list(self,request):
        units=Unit.objects.select_related('apartment').all()
        serializer=UnitSerializer(units,many=True)
        return Response(serializer.data,status=HTTP_200_OK)

    def create(self,request):
        serializer=UnitSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_201_CREATED)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)

    def retrieve(self,request,pk):
        unit=get_object_or_404(Unit,pk=pk)
        serializer=UnitSerializer(unit)
        return Response(serializer.data,status=HTTP_200_OK)

    def partial_update(self,request,pk):
        unit=get_object_or_404(Unit,pk=pk)
        serializer=UnitSerializer(Unit,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_200_OK)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)

    def destroy(self,request,pk):
        unit=get_object_or_404(pk=pk)
        unit.delete()
        return Response(status=HTTP_204_NO_CONTENT)


