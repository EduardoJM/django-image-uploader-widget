from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase

from demo.array_field.models import Album


class ImageListFieldSaveFormDataTests(SimpleTestCase):
    def setUp(self):
        self.field = Album._meta.get_field("images")

    def test_keeps_existing_paths(self):
        instance = Album(images=["admin_test/a.png", "admin_test/b.png"])
        self.field.save_form_data(instance, ["admin_test/b.png"])
        self.assertEqual(instance.images, ["admin_test/b.png"])

    def test_rejects_paths_not_in_current_value(self):
        instance = Album(images=["admin_test/a.png"])
        self.field.save_form_data(
            instance, ["admin_test/a.png", "private/other-user.png"]
        )
        self.assertEqual(instance.images, ["admin_test/a.png"])

    def test_rejects_any_path_on_new_instance(self):
        instance = Album()
        self.field.save_form_data(instance, ["private/other-user.png"])
        self.assertEqual(instance.images, [])

    def test_keeps_uploaded_files(self):
        upload = SimpleUploadedFile("new.png", b"data", content_type="image/png")
        instance = Album(images=["admin_test/a.png"])
        self.field.save_form_data(instance, ["admin_test/a.png", upload])
        self.assertEqual(instance.images, ["admin_test/a.png", upload])
