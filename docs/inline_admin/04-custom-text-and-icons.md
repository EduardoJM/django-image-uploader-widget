# Custom Text and Icons

To customize the text and the icons of the inline editor is a little bit faster too. We can set some variables on the `InlineAdmin` of your model, like this:

```python
class CustomInlineEditor(ImageUploaderInline):
    model = models.CustomInlineItem
    add_image_text = "add_image_text"
    drop_text = "drop_text"
    empty_text = "empty_text"
    drop_error_text = "drop_error_text"

    def get_empty_icon(self, request):
        return render(request, ...)

    def get_add_icon(self):
        return render(...)

    def get_drop_icon(self):
        return render(...)

@admin.register(models.CustomInline)
class CustomInlineAdmin(admin.ModelAdmin):
    inlines = [CustomInlineEditor]
```

`drop_error_text` is shown for a few seconds when none of the dropped or selected files is an image (default: "Unsupported file type."). It can also be returned by `get_drop_error_text()`.

Every `get_*` hook receives the current `request`, so texts and icons can change per user or language. Hooks defined without the `request` argument keep working.
