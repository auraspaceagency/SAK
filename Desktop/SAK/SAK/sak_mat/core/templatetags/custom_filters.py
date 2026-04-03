from django import template

register = template.Library()

@register.filter
def split(value, arg):
    """
    Splits the string by the given argument.
    Usage: {{ "a,b,c"|split:"," }}
    """
    if not value:
        return []
    return value.split(arg)

@register.filter
def zip_lists(value, arg):
    """
    Zips two lists together.
    Usage: {{ list1|zip_lists:list2 }}
    """
    if not value or not arg:
        return []
    return zip(value, arg.split(','))