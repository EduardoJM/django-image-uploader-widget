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

    def test_max_images_is_translated(self):
        message = ImageListFormField.default_error_messages["max_images"]
        for lang in ("es", "pt-br", "ru"):
            with self.subTest(lang=lang), translation.override(lang):
                text = str(message) % {"max": 3}
                self.assertIn("3", text)
                self.assertNotEqual(
                    text, "Ensure this field has no more than 3 images."
                )

    def test_modal_labels_are_translated(self):
        labels = {
            "es": ("Vista previa de la imagen", "Cerrar"),
            "pt-br": ("Pré-visualização da imagem", "Fechar"),
            "ru": ("Предпросмотр изображения", "Закрыть"),
        }
        for lang, (preview, close) in labels.items():
            with self.subTest(lang=lang), translation.override(lang):
                html = ImageUploaderWidget().render("image", InitialImage())
                self.assertIn(f'data-modal-label="{preview}"', html)
                self.assertIn(f'data-close-label="{close}"', html)
