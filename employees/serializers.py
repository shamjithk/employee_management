from rest_framework import serializers
from .models import FormField, Employee


class FormFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = FormField
        fields = ['id', 'name', 'label', 'field_type', 'is_required', 'options', 
                 'placeholder', 'help_text', 'order', 'created_at']
        read_only_fields = ['id', 'created_at']


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id', 'data', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']