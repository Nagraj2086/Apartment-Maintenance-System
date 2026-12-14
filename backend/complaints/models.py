from django.db import models
from django.conf import settings
# Create your models here.

class Category(models.Model):
    name=models.CharField(max_length=100,unique=True)
    description=models.TextField(blank=True)
    icon=models.CharField(max_length=50,blank=True)
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name


class Complaints(models.Model):
    class Status(models.TextChoices):
        PENDING='PENDING','Pending'
        ASSIGNED='ASSIGNED','Assigned'
        IN_PROGRESS='IN_PROGRESS','In Progress'
        RESOLVED='RESOLVED','Resolved'
        REJECTED='REJECTED','Rejected'
    class Priority(models.TextChoices):
        LOW='LOW','Low'
        MEDIUM='MEDIUM','Medium'
        HIGH='HIGH','High'
        URGENT='URGENT','Urgent'

    unit=models.ForeignKey('apartments.Unit',on_delete=models.CASCADE,related_name='complaints')
    category=models.ForeignKey(Category,on_delete=models.PROTECT,related_name='complaints')
    title=models.CharField(max_length=50)
    description=models.TextField()
    image=models.ImageField(upload_to='complaints/',blank=True,null=True)
    priority=models.CharField(max_length=20,choices=Priority.choices,default=Priority.MEDIUM)
    status=models.CharField(max_length=20,choices=Status.choices,default=Status.PENDING)

    created_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='created_complaints')


    assigned_to=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True,related_name='assigned_complaints')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    resolved_at=models.DateTimeField(null=True,blank=True)
    def __str__(self):
        return self.title

class WorkLog(models.Model):
    complaint=models.ForeignKey(Complaints,on_delete=models.CASCADE,related_name='work_logs')
    updated_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    status=models.CharField(max_length=50,choices=Complaints.Status.choices)
    comment=models.TextField()
    image=models.ImageField(upload_to='work_logs/',blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.complaint.title} - {self.status}'
