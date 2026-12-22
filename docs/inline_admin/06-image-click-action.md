# Click on an Uploaded Image

By default, clicking on an image of the inline opens the file picker to replace that image. The `image_click_action` attribute changes this behavior:

| Value | Behavior |
|---|---|
| `"replace"` | Opens the file picker to replace the clicked image (default). |
| `"preview"` | Opens the image preview modal. |
| `"none"` | Does nothing. The delete and preview buttons keep working. |

```python
from image_uploader_widget.admin import ImageUploaderInline
from . import models

class InlineEditor(ImageUploaderInline):
    model = models.InlineItem
    image_click_action = "preview"
```

It can also be returned by `get_image_click_action(request)`. New images are always added with the add button or by dropping files.
