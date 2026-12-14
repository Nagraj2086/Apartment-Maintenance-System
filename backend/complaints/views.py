from django.shortcuts import render
from rest_framework.viewsets import ViewSet
# Create your views here.
from rest_framework.permissions import IsAuthenticated
from .models import *
from accounts.models import User
from .serializers import *
from rest_framework.response import Response
from rest_framework.status import *
from django.shortcuts import get_object_or_404
from rest_framework.parsers import *
from rest_framework.decorators import action
from django.utils import timezone


def is_admin(user):
    return user.is_superuser or user.role =='ADMIN'
class CategoryAPIView(ViewSet):
    permission_classes=[IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]


    def list(self,request):
        categories=Category.objects.all().order_by('name')
        if not is_admin(request.user):
            categories=categories.filter(is_active=True)
        serializer=CategorySerializer(categories,many=True)
        return Response(serializer.data,status=HTTP_200_OK)

    def create(self,request):
        if not is_admin(request.user):
            return Response({'error':'only admin can create categories.'},status=HTTP_403_FORBIDDEN)
        serializer=CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_201_CREATED)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)

    def retrieve(self,request,pk):
        categories=Category.objects.all()
        if not is_admin(request.user):
            categories=categories.filter(is_active=True)
        category=get_object_or_404(categories,pk=pk)
        serializer=CategorySerializer(category)
        return Response(serializer.data,status=HTTP_200_OK)

    def partial_update(self,request,pk):
        if not is_admin(request.user):
            return Response({'error':'only admin can update categories.'},status=HTTP_403_FORBIDDEN)
        category=get_object_or_404(Category,pk=pk)
        serializer=CategorySerializer(category,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_200_OK)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)

    def destroy(self,request,pk):
        if not is_admin(request.user):
            return Response({'error':'only admin can delete categories.'},status=HTTP_403_FORBIDDEN)
        category=get_object_or_404(Category,pk=pk)
        category.delete()
        return Response(status=HTTP_204_NO_CONTENT)
    

class ComplaintAPIView(ViewSet):
    permission_classes=[IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    def get_queryset(self,request):
        user=request.user
        complaints=Complaints.objects.select_related('unit','category','created_by','assigned_to').prefetch_related('work_logs').order_by('-created_at')
        if is_admin(user):
            pass
        elif user.role=='RESIDENT':
            complaints=complaints.filter(created_by=user)
        elif user.role=='STAFF':
            complaints=complaints.filter(assigned_to=user)
        else:
            return complaints.none()


        status_param = request.query_params.get('status')
        category_param = request.query_params.get('category')
        priority_param = request.query_params.get('priority')
        search_param = request.query_params.get('search')

        if status_param:
            complaints = complaints.filter(status=status_param.upper())
        if category_param and category_param.isdigit():
            complaints = complaints.filter(category_id=category_param)
        if priority_param:
            complaints = complaints.filter(priority=priority_param.upper())
        if search_param:
            complaints = complaints.filter(title__icontains=search_param)

        return complaints

    def list(self,request):
        complaints=self.get_queryset(request)
        serializer=ComplaintSerializer(complaints,many=True)
        return Response(serializer.data,status=HTTP_200_OK)
    def create(self,request):
        if request.user.role!='RESIDENT':
            return Response({'error':'only residents can raise complaints...'},status=HTTP_403_FORBIDDEN)
        serializer=ComplaintSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data,status=HTTP_201_CREATED)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)


    def retrieve(self,request,pk):
        complaints=self.get_queryset(request)
        complaint=get_object_or_404(complaints,pk=pk)
        serializer=ComplaintSerializer(complaint)
        return Response(serializer.data,status=HTTP_200_OK)

    def partial_update(self,request,pk):
        if not is_admin(request.user):
            return Response({'error':'only admin can...'},status=HTTP_403_FORBIDDEN)
        complaints=self.get_queryset(request)
        complaint=get_object_or_404(complaints,pk=pk)
        serializer=ComplaintSerializer(complaint,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_200_OK)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)
    
    def destroy(self,request,pk):
        if not is_admin(request.user):
            return Response({'error':'only admin can...'},status=HTTP_403_FORBIDDEN)
        complaints=self.get_queryset(request)
        complaint=get_object_or_404(complaints,pk=pk)
        complaint.delete()
        return Response(status=HTTP_204_NO_CONTENT)
    
    @action(detail=True,methods=['post'])            
    def assign(self,request,pk):
        if not is_admin(request.user):
            return Response({'error':'only admin can...'},status=HTTP_403_FORBIDDEN)
        if not isinstance(request.data, dict):
            return Response({'error': 'Invalid request format. Expected JSON object.'}, status=HTTP_400_BAD_REQUEST)
        complaints=self.get_queryset(request)
        complaint=get_object_or_404(complaints,pk=pk)
        staff_id=request.data.get('staff_id')

        try:

            staff=User.objects.get(id=staff_id,role='STAFF',is_active=True)
        except (User.DoesNotExist,ValueError,TypeError):
            return Response({'error':'only admin can...'},status=HTTP_400_BAD_REQUEST)

        complaint.assigned_to=staff
        complaint.status=Complaints.Status.ASSIGNED
        complaint.save()

        WorkLog.objects.create(complaint=complaint,updated_by=request.user,status=complaint.status,comment=f'Assigned to {staff.username}.')
        return Response({'mesg':'complaint assigned successfully.','complaint_id':complaint.id,'assigned_to':staff.username,'status':complaint.status},status=HTTP_200_OK)


    @action(detail=True,methods=['post'])
    def update_status(self,request,pk):
        complaints = self.get_queryset(request)
        complaint = get_object_or_404(complaints, pk=pk)

        if request.user.role == 'STAFF':
            if complaint.assigned_to_id != request.user.id:
                return Response(
                    {'error': 'You can only update your assigned complaints.'},
                    status=HTTP_403_FORBIDDEN
                )
        elif not is_admin(request.user):
            return Response(
                {'error': 'You are not allowed to update complaint status.'},
                status=HTTP_403_FORBIDDEN
            )

        new_status = request.data.get('status')
        comment = request.data.get('comment', '')
        image = request.FILES.get('image')

        allowed_statuses = [
            Complaints.Status.IN_PROGRESS,
            Complaints.Status.RESOLVED
        ]

        if new_status not in allowed_statuses:
            return Response(
                {'error': 'Choose IN_PROGRESS or RESOLVED.'},
                status=HTTP_400_BAD_REQUEST
            )

        if new_status == Complaints.Status.IN_PROGRESS:
            if complaint.status != Complaints.Status.ASSIGNED:
                return Response(
                    {'error': 'Only assigned complaints can move to in progress.'},
                    status=HTTP_400_BAD_REQUEST
                )

        if new_status == Complaints.Status.RESOLVED:
            if complaint.status != Complaints.Status.IN_PROGRESS:
                return Response(
                    {'error': 'Only in-progress complaints can be resolved.'},
                    status=HTTP_400_BAD_REQUEST
                )
            if not comment.strip():
                return Response(
                    {'error': 'Resolution comment is required.'},
                    status=HTTP_400_BAD_REQUEST
                )
            complaint.resolved_at = timezone.now()

        complaint.status = new_status
        complaint.save()

        WorkLog.objects.create(
            complaint=complaint,
            updated_by=request.user,
            status=new_status,
            comment=comment or f"Status changed to {new_status}.",
            image=image
        )

        return Response({
            'message': 'Complaint status updated.',
            'status': complaint.status
        }, status=HTTP_200_OK)