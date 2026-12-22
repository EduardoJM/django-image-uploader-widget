from django.test import SimpleTestCase
from django.utils import translation

from image_uploader_widget.postgres.forms import ImageListFormField
from image_uploader_widget.widgets import ImageUploaderWidget


class InitialImage:
    url = "/media/a.png"

    def __str__(self):
        return "a.png"


class TranslationTests(SimpleTestCase):
    def test_item_invalid_message_formats_in_every_locale(self):
        message = ImageListFormField.default_error_messages["item_invalid"]
        for lang in ("es", "pt-br", "ru"):
            with translation.override(lang):
                self.assertIn("a.png", str(message) % {"name": "a.png"})

    def test_control_labels_are_translated(self):
        with translation.override("pt-br"):
            html = ImageUploaderWidget().render("image", InitialImage())
        self.assertIn('aria-label="Remover imagem"', html)
        self.assertIn('aria-label="Visualizar imagem"', html)
