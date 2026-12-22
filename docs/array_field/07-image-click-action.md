# Click on an Uploaded Image

!!! warning "Database Information"

    Supported only on PostgreSQL Database's.

By default, clicking on an image of the `ImageListField` widget opens the file picker to replace that image. The `image_click_action` option of `ImageUploaderArrayWidget` changes this behavior:

| Value | Behavior |
|---|---|
| `"replace"` | Opens the file picker to replace the clicked image (default). |
| `"preview"` | Opens the image preview modal. |
| `"none"` | Does nothing. The delete and preview buttons keep working. |

```python
from django import forms
from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget

class TestWithArrayFieldForm(forms.ModelForm):
    class Meta:
        model = TestWithArrayField
        widgets = {
            "images": ImageUploaderArrayWidget(max_images=2, image_click_action="preview"),
        }
        fields = "__all__"
```

As explained in [Custom Text and Icons](06-custom-text-and-icons.md), pass `max_images` (and `storage`, if any) when setting the widget yourself. New images are always added with the add button or by dropping files.
