# Grid Layout

!!! warning "Database Information"

    Supported only on PostgreSQL Database's.

By default, the `ImageListField` widget shows the images in a single row with horizontal scroll. Pass `layout="grid"` to `ImageUploaderArrayWidget` to wrap the images in rows instead; the widget grows in height as images are added:

```python
from django import forms
from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget

class TestWithArrayFieldForm(forms.ModelForm):
    class Meta:
        model = TestWithArrayField
        widgets = {
            "images": ImageUploaderArrayWidget(max_images=10, layout="grid"),
        }
        fields = "__all__"
```

As explained in [Custom Text and Icons](06-custom-text-and-icons.md), pass `max_images` (and `storage`, if any) when setting the widget yourself. It is also possible to subclass the widget and override `get_layout()`.
