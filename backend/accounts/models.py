from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        RESIDENT = 'RESIDENT', 'Resident'
        STAFF = 'STAFF', 'Maintenance Staff'

    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=20,blank=True)
    role=models.CharField(max_length=20,choices=Role.choices,default=Role.RESIDENT)

    def __str__(self):
        return f"{self.username} - {self.role}"



