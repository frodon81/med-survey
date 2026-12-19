from django import template
from django.contrib.auth.models import Group

register = template.Library()

@register.filter(name='has_group')
def has_group(user, group_name):
    """
    Проверяет, входит ли пользователь в группу с именем group_name.
    Использование в шаблоне: {% if request.user|has_group:"admin" %}
    """
    try:
        group = Group.objects.get(name=group_name)
        return group in user.groups.all()
    except Group.DoesNotExist:
        return False