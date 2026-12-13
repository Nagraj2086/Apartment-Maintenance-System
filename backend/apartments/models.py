from django.db import models

# Create your models here.

class Apartment(models.Model):
    name=models.CharField(max_length=150)
    address=models.TextField()
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    total_blocks=models.PositiveIntegerField(default=1)
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def total_units(self):
        return self.units.count()


class Unit(models.Model):
    STATUS_CHOICES=[
        ('OCCUPIED','Occupied'),
        ('VACANT','Vacant'),
        ('MAINTENANCE','Under Maintenance')
    ]
    apartment=models.ForeignKey(Apartment,on_delete=models.CASCADE,related_name='units')
    block_name=models.CharField(max_length=50)
    unit_number=models.CharField(max_length=30)
    floor_number=models.PositiveIntegerField(default=0)
    owner_name=models.CharField(max_length=150)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='VACANT')
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints=[
            models.UniqueConstraint(fields=['apartment','block_name','unit_number'],name='unique_apartment_block_unit')
        ]


    def __str__(self):
        return f"{self.block_name} - {self.unit_number}"
