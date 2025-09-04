from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import ListView
from django.core.paginator import Paginator
import json
from .models import FormField, Employee


@login_required
def form_designer(request):
    """View to design dynamic forms"""
    if request.method == 'POST':
        # Handle form field creation
        field_data = json.loads(request.body)
        
        form_field = FormField(
            name=field_data['name'],
            label=field_data['label'],
            field_type=field_data['field_type'],
            is_required=field_data.get('is_required', False),
            options=field_data.get('options', []),
            placeholder=field_data.get('placeholder', ''),
            help_text=field_data.get('help_text', ''),
            order=field_data.get('order', 0),
            created_by=request.user
        )
        form_field.save()
        
        return JsonResponse({'status': 'success', 'id': form_field.id})
    
    fields = FormField.objects.filter(created_by=request.user).order_by('order')
    return render(request, 'employees/form_designer.html', {'fields': fields})


@login_required
def edit_form_field(request, field_id):
    """Edit an existing form field"""
    field = get_object_or_404(FormField, id=field_id, created_by=request.user)
    
    if request.method == 'POST':
        # Handle form field update
        field_data = json.loads(request.body)
        
        field.name = field_data['name']
        field.label = field_data['label']
        field.field_type = field_data['field_type']
        field.is_required = field_data.get('is_required', False)
        field.options = field_data.get('options', [])
        field.placeholder = field_data.get('placeholder', '')
        field.help_text = field_data.get('help_text', '')
        field.save()
        
        return JsonResponse({'status': 'success', 'id': field.id})
    
    # Return field data for GET requests (for populating edit modal)
    return JsonResponse({
        'id': field.id,
        'name': field.name,
        'label': field.label,
        'field_type': field.field_type,
        'is_required': field.is_required,
        'options': field.options,
        'placeholder': field.placeholder,
        'help_text': field.help_text,
        'order': field.order
    })


@login_required
def delete_form_field(request, field_id):
    """Delete a form field"""
    field = get_object_or_404(FormField, id=field_id, created_by=request.user)
    field.delete()
    messages.success(request, 'Field deleted successfully.')
    return redirect('employees:form_designer')


@login_required
def employee_list(request):
    """List all employees with search and filter functionality"""
    employees = Employee.objects.filter(created_by=request.user)
    form_fields = FormField.objects.filter(created_by=request.user).order_by('order')
    
    # Get search parameters
    search_query = request.GET.get('search', '')
    field_filters = {}
    
    # Advanced filtering based on dynamic fields
    for field in form_fields:
        field_value = request.GET.get(f'filter_{field.name}', '')
        if field_value:
            field_filters[field.name] = field_value
            
            # Different filtering strategies based on field type
            if field.field_type in ['text', 'email', 'textarea']:
                # Case-insensitive contains search for text fields
                employees = employees.filter(data__icontains=f'"{field.name}": "{field_value}')
            elif field.field_type == 'select':
                # Exact match for select fields
                employees = employees.filter(data__icontains=f'"{field.name}": "{field_value}"')
            elif field.field_type in ['checkbox', 'radio']:
                # Contains search for checkbox/radio values
                employees = employees.filter(data__icontains=f'"{field.name}": "{field_value}"')
            elif field.field_type == 'number':
                # Number comparison (exact match for now, can be enhanced)
                employees = employees.filter(data__icontains=f'"{field.name}": "{field_value}"')
            elif field.field_type == 'date':
                # Date filtering (exact match for now, can be enhanced with ranges)
                employees = employees.filter(data__icontains=f'"{field.name}": "{field_value}"')
    
    # General search functionality (searches across all fields)
    if search_query:
        employees = employees.filter(data__icontains=search_query)
    
    # Enhanced Pagination with configurable page size
    page_size = request.GET.get('page_size', 10)
    try:
        page_size = int(page_size)
        if page_size not in [5, 10, 25, 50, 100]:
            page_size = 10
    except (ValueError, TypeError):
        page_size = 10
        
    paginator = Paginator(employees, page_size)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'employees/employee_list.html', {
        'page_obj': page_obj,
        'form_fields': form_fields,
        'search_query': search_query,
        'field_filters': field_filters,
        'has_filters': bool(search_query or field_filters),
        'page_size': page_size,
        'page_size_options': [5, 10, 25, 50, 100]
    })


@login_required
def employee_create(request):
    """Create a new employee"""
    form_fields = FormField.objects.filter(created_by=request.user).order_by('order')
    
    if request.method == 'POST':
        employee_data = {}
        
        for field in form_fields:
            field_value = request.POST.get(field.name, '')
            
            # Handle file uploads
            if field.field_type == 'file' and field.name in request.FILES:
                # In a real application, you'd handle file storage properly
                employee_data[field.name] = request.FILES[field.name].name
            else:
                employee_data[field.name] = field_value
            
            # Validate required fields
            if field.is_required and not field_value:
                messages.error(request, f'{field.label} is required.')
                return render(request, 'employees/employee_form.html', {
                    'form_fields': form_fields,
                    'form_data': request.POST,
                    'action': 'Create'
                })
        
        employee = Employee(
            created_by=request.user,
            data=employee_data
        )
        employee.save()
        
        messages.success(request, 'Employee created successfully.')
        return redirect('employees:employee_list')
    
    return render(request, 'employees/employee_form.html', {
        'form_fields': form_fields,
        'action': 'Create'
    })


@login_required
def employee_edit(request, employee_id):
    """Edit an existing employee"""
    employee = get_object_or_404(Employee, id=employee_id, created_by=request.user)
    form_fields = FormField.objects.filter(created_by=request.user).order_by('order')
    
    if request.method == 'POST':
        employee_data = {}
        
        for field in form_fields:
            field_value = request.POST.get(field.name, '')
            
            # Handle file uploads
            if field.field_type == 'file' and field.name in request.FILES:
                employee_data[field.name] = request.FILES[field.name].name
            else:
                employee_data[field.name] = field_value
            
            # Validate required fields
            if field.is_required and not field_value:
                messages.error(request, f'{field.label} is required.')
                return render(request, 'employees/employee_form.html', {
                    'form_fields': form_fields,
                    'employee': employee,
                    'form_data': request.POST,
                    'action': 'Edit'
                })
        
        employee.data = employee_data
        employee.save()
        
        messages.success(request, 'Employee updated successfully.')
        return redirect('employees:employee_list')
    
    return render(request, 'employees/employee_form.html', {
        'form_fields': form_fields,
        'employee': employee,
        'action': 'Edit'
    })


@login_required
def employee_delete(request, employee_id):
    """Delete an employee"""
    employee = get_object_or_404(Employee, id=employee_id, created_by=request.user)
    
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully.')
        return redirect('employees:employee_list')
    
    return render(request, 'employees/employee_confirm_delete.html', {'employee': employee})


@login_required
@csrf_exempt
def update_field_order(request):
    """Update the order of form fields (for drag and drop)"""
    if request.method == 'POST':
        field_orders = json.loads(request.body)
        
        for field_data in field_orders:
            field = FormField.objects.get(
                id=field_data['id'], 
                created_by=request.user
            )
            field.order = field_data['order']
            field.save()
        
        return JsonResponse({'status': 'success'})
    
    return JsonResponse({'status': 'error'})