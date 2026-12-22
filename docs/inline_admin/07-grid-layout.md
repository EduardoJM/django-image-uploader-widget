# Grid Layout

By default, the inline shows the images in a single row with horizontal scroll. Set `layout = "grid"` to wrap the images in rows instead; the widget grows in height as images are added:

```python
from image_uploader_widget.admin import ImageUploaderInline
from . import models

class InlineEditor(ImageUploaderInline):
    model = models.InlineItem
    layout = "grid"
```

It can also be returned by `get_layout(request)`. Ordering by drag and drop works the same way in the grid layout of `OrderedImageUploaderInline`.
