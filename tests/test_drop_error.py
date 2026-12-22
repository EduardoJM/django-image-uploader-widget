from django.test import SimpleTestCase
from django.utils import translation

from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget
from image_uploader_widget.widgets import ImageUploaderWidget


class DropErrorTextTests(SimpleTestCase):
    def test_widget_renders_default_message(self):
        html = ImageUploaderWidget().render("image", None)
        self.assertIn('class="iuw-drop-error" role="alert" hidden', html)
        self.assertIn("Unsupported file type.", html)

    def test_widget_renders_custom_message(self):
        widget = ImageUploaderWidget(drop_error_text="WIDGET-ERROR")
        html = widget.render("image", None)
        self.assertIn("WIDGET-ERROR", html)
        self.assertNotIn("Unsupported file type.", html)

    def test_array_widget_renders_default_message(self):
        html = ImageUploaderArrayWidget().render("photos", [])
        self.assertIn('class="iuw-drop-error" role="alert" hidden', html)
        self.assertIn("Unsupported file type.", html)

    def test_array_widget_renders_custom_message(self):
        widget = ImageUploaderArrayWidget(drop_error_text="ARRAY-ERROR")
        html = widget.render("photos", [])
        self.assertIn("ARRAY-ERROR", html)
        self.assertNotIn("Unsupported file type.", html)

    def test_default_message_is_translated(self):
        with translation.override("pt-br"):
            html = ImageUploaderWidget().render("image", None)
        self.assertIn("Tipo de arquivo não suportado.", html)
