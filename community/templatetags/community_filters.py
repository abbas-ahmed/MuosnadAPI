# myapp/templatetags/user_filters.py

from django import template
from accounts.models import *

from datetime import date
register = template.Library()


@register.filter
def calculate_age(birth_date):
    today = date.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
