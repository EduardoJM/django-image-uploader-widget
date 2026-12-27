# Prevent Raw Images Path Change

!!! warning "Database Information"

    Supported only on PostgreSQL Database's.

When a form is saved, the images that were not changed are sent as their current file path, in a hidden input with the `-RAW` suffix. As any other input, its value can be edited in the browser:

<div class="images-container" markdown="block">

![hidden tree](./images/hidden-tree.png)

</div>

`ImageListField` only keeps the paths that are already stored in the object. Any other path is ignored when the form is saved, and no extra code is needed.

!!! warning "Version Information"

    - Up to `1.1.1`, an edited path is saved to the database. Upgrade, or use the form below.
    - In `2.0.0`, an edited path is not saved, but its URL can still be rendered when the form is displayed again with errors. This is fixed in the versions after `2.0.0`.

## Show an error for edited paths

Edited paths are ignored without an error message. To reject the form instead, validate the paths in a custom `ModelForm`:

```python
from django import forms
from django.core.exceptions import ValidationError


class TestWithArrayFieldForm(forms.ModelForm):
    def clean(self):
        data = super().clean()
        saved = self.instance.images or []
        unknown = [
            value
            for value in data.get("images") or []
            if isinstance(value, str) and value not in saved
        ]
        if unknown:
            raise ValidationError("One of the unchanged images is not valid.")
        return data

    class Meta:
        model = TestWithArrayField
        fields = "__all__"
```
