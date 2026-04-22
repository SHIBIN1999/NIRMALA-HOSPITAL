from django.urls import path
from . import views

urlpatterns = [
    
    path('home/',views.home,name='home'),
    path('',views.lanting_page,name='lanting_page'),
    path('login/',views.login_page,name='login'),
    path('admin_page/',views.admin_page,name='admins'),
    path('department/',views.department,name='department'),
    path('department_add/',views.department_add,name='department_add'),
    path('department_edit/<int:id>',views.department_edit,name="department_edit"),
    path('department_delete/<int:id>',views.department_delete,name='department_delete'),
    path('patient_signup/',views.patient_signup,name='patient_signup'),
    path('patient_dashboard/',views.patient_dashboard,name='patient_dash'), 
    path('patient_profile/',views.patient_profile,name='patient_profile'),
    path('patient_edit/<int:id>',views.patient_edit,name='patient_edit')
    
    

]