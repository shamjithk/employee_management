from django import template

register = template.Library()

@register.filter
def lookup(dictionary, key):
    """
    Custom template filter to lookup dictionary values by key
    Usage: {{ dictionary|lookup:key }}
    """
    if isinstance(dictionary, dict):
        return dictionary.get(key, '')
    return ''

@register.filter
def default_if_none(value, default):
    """
    Returns the default value if the given value is None
    """
    if value is None:
        return default
    return value

@register.filter
def get_filter_value(field_filters, field_name):
    """
    Helper filter to get filter value for a specific field
    """
    if isinstance(field_filters, dict):
        return field_filters.get(field_name, '')
    return ''