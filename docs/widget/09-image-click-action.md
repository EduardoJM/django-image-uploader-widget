# Click on an Uploaded Image

By default, clicking on an image that was already selected opens the file picker to replace it. The `image_click_action` option changes this behavior:

| Value | Behavior |
|---|---|
| `"replace"` | Opens the file picker to replace the image (default). |
| `"preview"` | Opens the image preview modal. |
| `"none"` | Does nothing. The delete and preview buttons keep working. |

```python
from django import forms
from image_uploader_widget.widgets import ImageUploaderWidget

class ExampleForm(forms.ModelForm):
    class Meta:
        widgets = {
            "image": ImageUploaderWidget(image_click_action="preview"),
        }
        fields = "__all__"
```

It is also possible to subclass the widget and override `get_image_click_action()`.

With `"preview"` or `"none"`, a new image can still be selected by dropping a file on the widget, or by removing the current image and clicking the empty widget.
