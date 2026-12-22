import re

from django.test import SimpleTestCase

from image_uploader_widget.widgets import ImageUploaderWidget


class InitialImage:
    url = "/media/a.png"

    def __str__(self):
        return "a.png"


def clear_checkbox(html):
    return re.search(r'<input type="checkbox"[^>]*>', html).group(0)


class ClearCheckboxTests(SimpleTestCase):
    def test_forwards_disabled(self):
        widget = ImageUploaderWidget(attrs={"disabled": True})
        html = widget.render("image", InitialImage())
        self.assertIn(" disabled", clear_checkbox(html))

    def test_keeps_checked_state(self):
        widget = ImageUploaderWidget()
        widget.value_from_datadict({"image-clear": "on"}, {}, "image")
        html = widget.render("image", InitialImage())
        self.assertIn(" checked", clear_checkbox(html))

    def test_unchecked_and_enabled_by_default(self):
        html = ImageUploaderWidget().render("image", InitialImage())
        checkbox = clear_checkbox(html)
        self.assertNotIn(" checked", checkbox)
        self.assertNotIn(" disabled", checkbox)
