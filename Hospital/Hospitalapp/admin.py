from django.contrib import admin
from . models import CustomUser,Department,Doctor,Patient,Appointment,Prescription

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(Department)
admin.site.register(Prescription)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment)