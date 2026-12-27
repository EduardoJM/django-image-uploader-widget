import inspect

from django import forms
from django.contrib import admin
from django.db import models


class ImageUploaderInlineWidget(forms.ClearableFileInput):
    template_name = (
        "image_uploader_widget/admin/inline_image_uploader_preview_widget.html"
    )


class ImageUploaderInline(admin.StackedInline):
    template = "image_uploader_widget/admin/inline_image_uploader.html"
    extra = 0
    add_image_text = ""
    drop_text = ""
    empty_text = ""
    empty_icon = ""
    drop_icon = ""
    add_icon = ""
    drop_error_text = ""
    image_click_action = "replace"
    layout = "scroll"
    accept = "image/*"

    formfield_overrides = {models.ImageField: {"widget": ImageUploaderInlineWidget()}}

    def get_add_image_text(self, request=None):
        return self.add_image_text

    def get_drop_text(self, request=None):
        return self.drop_text

    def get_empty_text(self, request=None):
        return self.empty_text

    def get_empty_icon(self, request=None):
        return self.empty_icon

    def get_drop_icon(self, request=None):
        return self.drop_icon

    def get_add_icon(self, request=None):
        return self.add_icon

    def get_accept(self, request=None):
        return self.accept

    def get_drop_error_text(self, request=None):
        return self.drop_error_text

    def get_image_click_action(self, request=None):
        return self.image_click_action

    def get_layout(self, request=None):
        return self.layout

    def get_formset(self, request, obj=None, **kwargs):
        item = super().get_formset(request, obj, **kwargs)
        for name in (
            "add_image_text",
            "drop_text",
            "empty_text",
            "empty_icon",
            "drop_icon",
            "add_icon",
            "accept",
            "drop_error_text",
            "image_click_action",
            "layout",
        ):
            setattr(item, name, self._call_hook(f"get_{name}", request))
        return item

    def _call_hook(self, name, request):
        # Overrides written before hooks received the request take no arguments.
        hook = getattr(self, name)
        if inspect.signature(hook).parameters:
            return hook(request)
        return hook()

    @property
    def media(self):
        return forms.Media(
            js=(
                "image_uploader_widget/js/image-uploader-modal.js",
                "image_uploader_widget/js/image-uploader-files.js",
                "image_uploader_widget/js/image-uploader-inline.js",
            ),
            css={"screen": ("image_uploader_widget/css/image-uploader-inline.css",)},
        )


class OrderedImageUploaderInline(ImageUploaderInline):
    template = "image_uploader_widget/admin/ordered_inline_image_uploader.html"
    order_field = "order"

    def get_order_field(self, request):
        return self.order_field

    def get_formset(self, request, obj=None, **kwargs):
        item = super().get_formset(request, obj, **kwargs)
        item.order_field = self.get_order_field(request)
        return item

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        field = self.get_order_field(request)
        return queryset.order_by(field)

    @property
    def media(self):
        return forms.Media(
            js=(
                "image_uploader_widget/js/vendor/sortable.min.js",
                "image_uploader_widget/js/image-uploader-modal.js",
                "image_uploader_widget/js/image-uploader-files.js",
                "image_uploader_widget/js/image-uploader-inline.js",
            ),
            css={"screen": ("image_uploader_widget/css/image-uploader-inline.css",)},
        )
