from django.contrib import admin
from .models import FormField, Employee


@admin.register(FormField)
class FormFieldAdmin(admin.ModelAdmin):
    list_display = ('label', 'name', 'field_type', 'is_required', 'order', 'created_by')
    list_filter = ('field_type', 'is_required', 'created_by')
    search_fields = ('name', 'label')
    ordering = ('order', 'created_at')


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'created_by', 'created_at', 'updated_at')
    list_filter = ('created_by', 'created_at')
    search_fields = ('data',)
    readonly_fields = ('created_at', 'updated_at')