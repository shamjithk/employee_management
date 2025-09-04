from django.db import models
from django.contrib.auth.models import User
import json


class FormField(models.Model):
    """Model to define dynamic form fields"""
    FIELD_TYPES = [
        ('text', 'Text'),
        ('number', 'Number'),
        ('email', 'Email'),
        ('date', 'Date'),
        ('password', 'Password'),
        ('textarea', 'Text Area'),
        ('select', 'Select'),
        ('checkbox', 'Checkbox'),
        ('radio', 'Radio'),
        ('file', 'File'),
    ]
    
    name = models.CharField(max_length=100)
    label = models.CharField(max_length=200)
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES)
    is_required = models.BooleanField(default=False)
    options = models.JSONField(default=list, blank=True)  # For select, radio, checkbox
    placeholder = models.CharField(max_length=200, blank=True)
    help_text = models.CharField(max_length=500, blank=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.label} ({self.field_type})"


class Employee(models.Model):
    """Model to store employee data with dynamic fields"""
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Store dynamic field data as JSON
    data = models.JSONField(default=dict)
    
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        # Try to get name or first field as display
        if 'name' in self.data:
            return self.data['name']
        elif 'first_name' in self.data:
            return self.data['first_name']
        elif self.data:
            first_key = list(self.data.keys())[0]
            return str(self.data[first_key])
        return f"Employee #{self.id}"

    def get_field_value(self, field_name):
        """Get value for a specific field"""
        return self.data.get(field_name, '')

    def set_field_value(self, field_name, value):
        """Set value for a specific field"""
        self.data[field_name] = value