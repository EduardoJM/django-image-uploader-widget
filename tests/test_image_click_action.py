from django.test import SimpleTestCase

from demo.inline.models import GalleryImage
from image_uploader_widget.admin import ImageUploaderInline
from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget
from image_uploader_widget.widgets import ImageUploaderWidget
from tests.test_inline_admin import build_formset


class ImageClickActionTests(SimpleTestCase):
    def test_widget_defaults_to_replace(self):
        html = ImageUploaderWidget().render("image", None)
        self.assertIn('data-image-click="replace"', html)

    def test_widget_custom_action(self):
        html = ImageUploaderWidget(image_click_action="preview").render("image", None)
        self.assertIn('data-image-click="preview"', html)

    def test_array_widget_defaults_to_replace(self):
        html = ImageUploaderArrayWidget().render("photos", [])
        self.assertIn('data-image-click="replace"', html)

    def test_array_widget_custom_action(self):
        widget = ImageUploaderArrayWidget(image_click_action="none")
        self.assertIn('data-image-click="none"', widget.render("photos", []))

    def test_inline_passes_action_to_formset(self):
        class CustomInline(ImageUploaderInline):
            model = GalleryImage
            image_click_action = "preview"

        _, formset = build_formset(CustomInline)
        self.assertEqual(formset.image_click_action, "preview")
