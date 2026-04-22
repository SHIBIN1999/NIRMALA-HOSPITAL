from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    role={
        ('admin','Admin'),
        ('doctor','Doctor'),
        ('patient','Patient')
    }
    roles=models.CharField(max_length=100,choices=role,default='patient')

class Department(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    def __str__(self):
        return self.name

class Doctor(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    department=models.ForeignKey(Department,on_delete=models.CASCADE)
    phone=models.CharField(max_length=100)
    experience=models.CharField(max_length=100)
    def __str__(self):
        return self.user
    


class Patient(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    age=models.PositiveIntegerField()
    choice={
        ('male','Male'),
        ('female','FEMALE'),
        ('other','OTHER')
    }
    gender=models.CharField(max_length=100,choices=choice,default='male')
    address=models.TextField()
    def __str__(self):
        return self.user.username
    
class Appointment(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE)
    date=models.DateField()
    time=models.TimeField()
    Status={
            ('pending','Pending'),
            ('approved','Approved'),
            ('rejected','Rejected'),
        }
    statu=models.CharField(max_length=100,choices=Status,default='pending')
    class Meta:
        unique_together=['doctor','date','time']   #oru booking overlapping -conflict varathirikan -unique_ together:constrain
    def __str__(self):
        return f"{self.patient},{self.doctor}"
    
class Prescription(models.Model):
    appointment=models.OneToOneField(Appointment,on_delete=models.CASCADE)
    diagnosis=models.CharField(max_length=100)
    medicines=models.CharField(max_length=100)
    notes=models.TextField(null=True,blank=True)
    def __str__(self):
        return self.appointment



    

    

