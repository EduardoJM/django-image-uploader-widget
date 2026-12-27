import json
from typing import Any, List

from django import forms
from django.contrib.postgres.forms import SplitArrayWidget
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import UploadedFile


class ImageUploaderArrayWidget(SplitArrayWidget):
    template_name = "image_uploader_widget/postgres/image_array.html"
    drop_text = ""
    empty_text = ""
    empty_icon = ""
    drop_icon = ""
    add_icon = ""
    add_image_text = ""
    accept = "image/*"
    drop_error_text = ""
    image_click_action = "replace"
    layout = "scroll"

    def get_drop_text(self):
        return self.drop_text

    def get_empty_text(self):
        return self.empty_text

    def get_empty_icon(self):
        return self.empty_icon

    def get_drop_icon(self):
        return self.drop_icon

    def get_add_icon(self):
        return self.add_icon

    def get_add_image_text(self):
        return self.add_image_text

    def get_accept(self):
        return self.accept

    def get_drop_error_text(self):
        return self.drop_error_text

    def get_image_click_action(self):
        return self.image_click_action

    def get_layout(self):
        return self.layout

    def __init__(
        self,
        max_images=1000,
        drop_text="",
        empty_text="",
        empty_icon="",
        drop_icon="",
        add_icon="",
        add_image_text="",
        accept="image/*",
        storage=None,
        drop_error_text="",
        image_click_action="replace",
        layout="scroll",
        **kwargs,
    ):
        self.max_images = max_images
        self.storage = storage or default_storage
        self.drop_text = drop_text
        self.empty_text = empty_text
        self.empty_icon = empty_icon
        self.drop_icon = drop_icon
        self.add_icon = add_icon
        self.add_image_text = add_image_text
        self.accept = accept
        self.drop_error_text = drop_error_text
        self.image_click_action = image_click_action
        self.layout = layout

        widget = forms.ClearableFileInput()
        super().__init__(widget, 0, **kwargs)

    def _get_image(self, path):
        if isinstance(path, UploadedFile):
            return None
        return self.storage.url(path)

    def get_files_from_value(self, value: Any) -> List[str]:
        return [self._get_image(name) for name in value]

    def get_context(self, name, value, attrs=None):
        value_raw = value or []
        # Keep url/raw pairs together: new uploads have no url and are
        # dropped, which would otherwise shift the raw paths.
        pairs = [
            (url, raw)
            for url, raw in zip(self.get_files_from_value(value_raw), value_raw)
            if url
        ]
        value = [url for url, _ in pairs]
        self.size = len(value)

        context = super().get_context(name, value, attrs)
        if not context:
            context = {}

        for subwidget, (url, raw) in zip(context["widget"]["subwidgets"], pairs):
            subwidget["value"] = url
            subwidget["value_raw"] = raw

        return {
            **context,
            "inline_admin_formset": {
                "inline_formset_data": json.dumps(
                    {
                        "name": context["widget"]["name"],
                        "options": {
                            "prefix": context["widget"]["name"],
                        },
                    }
                ),
                "formset": {
                    "prefix": context["widget"]["name"],
                },
            },
            "max_images": self.max_images,
            "custom": {
                "drop_text": self.get_drop_text(),
                "empty_text": self.get_empty_text(),
                "empty_icon": self.get_empty_icon(),
                "drop_icon": self.get_drop_icon(),
                "add_icon": self.get_add_icon(),
                "add_image_text": self.get_add_image_text(),
                "accept": self.get_accept(),
                "drop_error_text": self.get_drop_error_text(),
                "image_click_action": self.get_image_click_action(),
                "layout": self.get_layout(),
            },
        }

    def value_from_datadict(self, data, files, name):
        try:
            total_forms = int(data.get(f"{name}-TOTAL_FORMS") or 0)
        except ValueError:
            total_forms = 0
        # Every submitted row sends at least one key (RAW or image), so a
        # TOTAL_FORMS above the number of other submitted keys is forged: cap
        # it to avoid looping over an attacker-controlled range.
        total_forms = min(total_forms, len(data) - 1 + len(files))
        result = []
        for i in range(0, total_forms):
            image_file = files.get(f"{name}-{i}-image")
            image_raw = data.get(f"{name}-{i}-RAW")
            image_delete = data.get(f"{name}-{i}-DELETE")
            if image_delete:
                continue

            if image_file:
                result = [*result, image_file]
            elif image_raw:
                result = [*result, image_raw]

        return result

    @property
    def needs_multipart_form(self):
        return True

    @property
    def media(self):
        return forms.Media(
            js=(
                "image_uploader_widget/js/vendor/sortable.min.js",
                "image_uploader_widget/js/image-uploader-modal.js",
                "image_uploader_widget/js/image-uploader-files.js",
                "image_uploader_widget/js/image-uploader-inline.js",
            ),
            css={
                "screen": ("image_uploader_widget/css/image-uploader-inline.css",),
            },
        )
