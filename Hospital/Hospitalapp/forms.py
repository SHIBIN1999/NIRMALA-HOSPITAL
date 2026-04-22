from django.forms import ModelForm
from django import forms
from .models import Department,Patient,Appointment

class Departments(ModelForm):
    class Meta:
        model=Department
        fields="__all__"

class PatientForm(ModelForm):
    username=forms.CharField(max_length=100)
    password=forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model=Patient
        fields=['username','password','age','gender','address']

class patientBookingForm(ModelForm):
    class Meta:
        model=Patient
        fields="__all__"
        

    