# Employee Management System

A dynamic employee management system built with Django and Tailwind CSS that allows users to create custom forms and manage employee data.

## Features

### Authentication and Profile
- User registration and login
- Password change functionality  
- User profile management

### Dynamic Form Builder
- **Drag and Drop Form Designer**: Create custom forms with draggable fields
- **Multiple Field Types**: Support for text, number, email, date, password, textarea, select, checkbox, radio, and file fields
- **Field Customization**: Configure labels, placeholders, help text, and required validation
- **Reorderable Fields**: Drag and drop to reorder form fields

### Employee Management
- **Dynamic Employee Creation**: Use custom forms to create employee records
- **CRUD Operations**: Full Create, Read, Update, Delete functionality
- **Search and Filter**: Find employees with dynamic search
- **Pagination**: Handle large datasets efficiently
- **Data Export**: View and manage employee data in tabular format

### REST API
- Complete REST API for all functionality
- JWT authentication support
- CRUD operations for forms and employees
- API documentation included

## Technology Stack

- **Backend**: Python (Django 4.2.7)
- **Frontend**: HTML, Tailwind CSS, JavaScript
- **Database**: SQLite (default, easily configurable for PostgreSQL/MySQL)
- **API**: Django REST Framework
- **UI Libraries**: Font Awesome, SortableJS for drag-and-drop

## Installation and Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### Step 4: Run the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Quick Start Guide

1. **Register/Login**: Create an account or login to existing account
2. **Design Form**: Go to "Form Designer" to create your employee form fields
3. **Add Fields**: Use the form designer to add various field types (text, number, email, date, etc.)
4. **Manage Employees**: Navigate to "Employees" to add, edit, and manage employee records
5. **Search & Filter**: Use the search functionality to find specific employees

## Project Structure

```
employee_management/
├── employee_management/          # Django project settings
│   ├── settings.py              # Main settings file
│   ├── urls.py                  # URL configuration
│   └── wsgi.py                  # WSGI configuration
├── accounts/                     # Authentication app
│   ├── views.py                 # Login, register, profile views
│   ├── urls.py                  # Account URLs
│   └── templates/accounts/      # Account templates
├── employees/                    # Employee management app
│   ├── models.py                # FormField and Employee models
│   ├── views.py                 # Employee CRUD views
│   ├── api_views.py             # REST API views
│   ├── serializers.py           # API serializers
│   ├── urls.py                  # Employee URLs
│   ├── api_urls.py              # API URLs
│   ├── templatetags/            # Custom template filters
│   └── templates/employees/     # Employee templates
├── templates/                    # Base templates
│   └── base.html                # Main template with Tailwind CSS
├── static/                       # Static files
│   └── css/custom.css           # Custom CSS styles
├── requirements.txt              # Python dependencies
└── manage.py                    # Django management script
```

## API Documentation

### Authentication Endpoints
- `POST /api/auth/login/` - User login
- `POST /api/auth/register/` - User registration

### Form Fields API
- `GET /api/form-fields/` - List all form fields
- `POST /api/form-fields/` - Create new form field
- `GET /api/form-fields/{id}/` - Get specific form field
- `PUT /api/form-fields/{id}/` - Update form field
- `DELETE /api/form-fields/{id}/` - Delete form field

### Employees API
- `GET /api/employees/` - List all employees
- `POST /api/employees/` - Create new employee
- `GET /api/employees/{id}/` - Get specific employee
- `PUT /api/employees/{id}/` - Update employee
- `DELETE /api/employees/{id}/` - Delete employee

### API Usage Example

```javascript
// Login
fetch('/api/auth/login/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        username: 'your_username',
        password: 'your_password'
    })
})

// Create Form Field
fetch('/api/form-fields/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer your_token'
    },
    body: JSON.stringify({
        name: 'employee_name',
        label: 'Employee Name',
        field_type: 'text',
        is_required: true,
        placeholder: 'Enter employee name'
    })
})
```

## Key Features Explained

### Dynamic Form Builder
The form builder allows administrators to create custom employee forms without coding:
- Add fields of different types (text, number, email, date, etc.)
- Configure field properties (required, placeholder, help text)
- Drag and drop to reorder fields
- Real-time preview of the form

### Employee Data Storage
Employee data is stored as JSON in the database, allowing for completely flexible schemas:
- No database migrations needed when form structure changes
- Supports any number of custom fields
- Maintains data integrity while providing flexibility

### Search and Filtering
Advanced search capabilities:
- Search across all employee data fields
- Real-time search results
- Pagination for large datasets

## Customization

### Adding New Field Types
To add new field types, modify the `FIELD_TYPES` in `employees/models.py` and add corresponding HTML in the form templates.

### Styling
The application uses Tailwind CSS for styling. Custom styles can be added to `static/css/custom.css`.

### Database Configuration
To use PostgreSQL or MySQL, update the `DATABASES` setting in `settings.py`.

## Security Features

- CSRF protection on all forms
- User authentication required for all operations
- Data isolation per user
- Secure password handling
- SQL injection protection through Django ORM

## Performance Considerations

- Pagination for large datasets
- Efficient database queries
- Static file optimization
- AJAX for dynamic operations

## Troubleshooting

### Common Issues

1. **Static files not loading**: Run `python manage.py collectstatic`
2. **Database errors**: Ensure migrations are applied: `python manage.py migrate`
3. **Permission errors**: Check user authentication and data ownership

### Debug Mode
Set `DEBUG = True` in `settings.py` for development debugging.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support and questions, please create an issue in the project repository.