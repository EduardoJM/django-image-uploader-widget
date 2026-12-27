from django import template
from django.db.models.fields.files import ImageFieldFile

register = template.Library()


@register.filter
def readonly_image_url(field):
    """Return the image URL of an AdminReadonlyField, or None for other fields."""
    value = getattr(field.form.instance, field.field["name"], None)
    if value and isinstance(value, ImageFieldFile):
        return value.url
    return None
