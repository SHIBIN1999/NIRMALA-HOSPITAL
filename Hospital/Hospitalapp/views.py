from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from . models import Department,CustomUser,Patient
from . forms import Departments,PatientForm


# Create your views here.
def home(request):
    return render(request,'home.html')
def lanting_page(request):
    return render(request,'hospital.html')
def login_page(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            print(user.roles)
            if user.roles == 'admin':
                return redirect('admins')
            elif user.roles=='patient':
                return redirect('patient_dash')
            else:
                print("home")
                return redirect('home')
        

    return render(request,'hospital-login.html')

def admin_page(request):
    return render(request,'admins.html')
def department(request):
    obj=Department.objects.all()
    return render(request,'department.html',{'obj':obj})
def department_add(request):
    frm=Departments()
    if request.method=='POST':
        frm=Departments(request.POST)
        if frm.is_valid():
            frm.save()
            return redirect('department')
    return render(request,'department_add.html',{'frm':frm})

def department_edit(request,id):
    id=Department.objects.get(id=id)
    frm=Departments(instance=id)
    if request.method=='POST':
        frm=Departments(request.POST,instance=id)
        if frm.is_valid():
            frm.save()
            return redirect('department')
    return render(request,'department_add.html',{'frm':frm})

def department_delete(request,id):
    id=Department.objects.get(id=id)
    if request.method=='POST':
        id.delete()
        return redirect('department')

    return render(request,'department_delete.html',{'id':id})

def patient_signup(request):
    frm=PatientForm()
    if request.method=='POST':
        frm=PatientForm(request.POST)
        if frm.is_valid():
            user=CustomUser.objects.create_user(
            username=frm.cleaned_data['username'],
            password=frm.cleaned_data['password'],
            roles='patient'
           )            
        
            patient = frm.save(commit=False)
            patient.user = user   # link user to patient
            patient.save()   

            return redirect('login')
    return render(request,'patient_signup.html',{'frm':frm})

def patient_dashboard(request):
    # obj=Patient.objects.get(user=request.user)
    

    
    return render(request,'patient_dashboard.html')

def patient_profile(request):
    obj=Patient.objects.get(user=request.user)
    return render(request,'patient_profile.html',{'obj':obj})

def patient_edit(request,id):
    id=Patient.objects.get(id=id)
    frm=PatientForm(instance=id)
    if request.method=='POST':
        frm=PatientForm(request.POST,instance=id)
        if frm.is_valid():
            frm.save()
            return redirect('patient_profile')

        
    return render(request,'patient_edit.html',{'frm':frm})