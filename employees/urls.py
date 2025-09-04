from django.urls import path
from . import views

app_name = 'employees'

urlpatterns = [
    path('', views.employee_list, name='employee_list'),
    path('create/', views.employee_create, name='employee_create'),
    path('edit/<int:employee_id>/', views.employee_edit, name='employee_edit'),
    path('delete/<int:employee_id>/', views.employee_delete, name='employee_delete'),
    path('form-designer/', views.form_designer, name='form_designer'),
    path('edit-field/<int:field_id>/', views.edit_form_field, name='edit_form_field'),
    path('delete-field/<int:field_id>/', views.delete_form_field, name='delete_form_field'),
    path('update-field-order/', views.update_field_order, name='update_field_order'),
]