from django import forms
from django.forms import widgets


class ImageUploaderWidget(widgets.ClearableFileInput):
    template_name = "image_uploader_widget/widget/image_uploader_widget.html"
    drop_text = ""
    empty_text = ""
    empty_icon = ""
    drop_icon = ""
    drop_error_text = ""

    def __init__(
        self,
        drop_text="",
        empty_text="",
        empty_icon="",
        drop_icon="",
        attrs=None,
        drop_error_text="",
    ):
        self.drop_text = drop_text
        self.empty_text = empty_text
        self.empty_icon = empty_icon
        self.drop_icon = drop_icon
        self.drop_error_text = drop_error_text
        super(ImageUploaderWidget, self).__init__(attrs)

    def get_drop_text(self):
        return self.drop_text

    def get_empty_text(self):
        return self.empty_text

    def get_empty_icon(self):
        return self.empty_icon

    def get_drop_icon(self):
        return self.drop_icon

    def get_drop_error_text(self):
        return self.drop_error_text

    def get_context(self, name, value, attrs=None):
        context = super(ImageUploaderWidget, self).get_context(name, value, attrs)
        if not context:
            context = {}

        return {
            **context,
            "custom": {
                "drop_text": self.get_drop_text(),
                "empty_text": self.get_empty_text(),
                "empty_icon": self.get_empty_icon(),
                "drop_icon": self.get_drop_icon(),
                "drop_error_text": self.get_drop_error_text(),
            },
        }

    @property
    def media(self):
        return forms.Media(
            js=(
                "image_uploader_widget/js/image-uploader-modal.js",
                "image_uploader_widget/js/image-uploader-widget.js",
            ),
            css={
                "screen": ("image_uploader_widget/css/image-uploader-widget.css",),
            },
        )
