from django.core.files.storage import FileSystemStorage, default_storage
from django.test import SimpleTestCase

from image_uploader_widget.postgres.fields import ImageListField

custom_storage = FileSystemStorage(base_url="/custom/")


def get_storage():
    return custom_storage


class ImageListFieldStorageTests(SimpleTestCase):
    def test_widget_uses_field_storage(self):
        field = ImageListField(storage=custom_storage)
        widget = field.formfield().widget
        context = widget.get_context("photos", ["a.png"])
        self.assertEqual(context["widget"]["subwidgets"][0]["value"], "/custom/a.png")

    def test_base_field_uses_field_storage(self):
        field = ImageListField(storage=custom_storage)
        self.assertIs(field.base_field.storage, custom_storage)

    def test_deconstruct_omits_default_storage(self):
        _, _, _, kwargs = ImageListField().deconstruct()
        self.assertNotIn("storage", kwargs)

    def test_deconstruct_includes_custom_storage(self):
        _, _, _, kwargs = ImageListField(storage=custom_storage).deconstruct()
        self.assertIs(kwargs["storage"], custom_storage)

    def test_callable_storage(self):
        field = ImageListField(storage=get_storage)
        self.assertIs(field.storage, custom_storage)
        _, _, _, kwargs = field.deconstruct()
        self.assertIs(kwargs["storage"], get_storage)

    def test_default_storage(self):
        self.assertIs(ImageListField().storage, default_storage)
