# Custom Text and Icons

!!! warning "Database Information"

    Supported only on PostgreSQL Database's.

The texts, icons and accepted file types of the `ImageListField` widget can be changed by passing an `ImageUploaderArrayWidget` to the form:

```python
from django import forms
from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget

class TestWithArrayFieldForm(forms.ModelForm):
    class Meta:
        model = TestWithArrayField
        widgets = {
            "images": ImageUploaderArrayWidget(
                max_images=2,
                drop_icon="<svg ...></svg>",
                drop_text="Custom Drop Text",
                empty_icon="<svg ...></svg>",
                empty_text="Custom Empty Marker Text",
                add_icon="<svg ...></svg>",
                add_image_text="Custom Add Image Text",
                accept="image/png,image/jpeg",
            ),
        }
        fields = "__all__"
```

When the widget is set this way, also pass `max_images` and, if the field uses a custom storage, `storage`, because the field defaults are only applied to the widget it creates itself.

It is also possible to subclass the widget and override the `get_*` methods (`get_drop_text`, `get_drop_icon`, `get_empty_text`, `get_empty_icon`, `get_add_icon`, `get_add_image_text` and `get_accept`).
