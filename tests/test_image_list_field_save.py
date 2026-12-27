import shutil
import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase, override_settings

from demo.array_field.models import Album

MEDIA_ROOT = tempfile.mkdtemp()


def upload(name="new.png"):
    return SimpleUploadedFile(name, b"data", content_type="image/png")


def tearDownModule():
    shutil.rmtree(MEDIA_ROOT, ignore_errors=True)


@override_settings(MEDIA_ROOT=MEDIA_ROOT)
class PreSaveTests(SimpleTestCase):
    def test_returns_saved_names_and_keeps_list_on_instance(self):
        field = Album._meta.get_field("images")
        instance = Album(images=["admin_test/a.png", upload()])
        value = field.pre_save(instance, add=True)
        self.assertEqual(value[0], "admin_test/a.png")
        self.assertRegex(value[1], r"^admin_test/new.*\.png$")
        self.assertEqual(instance.images, value)

    def test_none_is_kept(self):
        field = Album._meta.get_field("images")
        self.assertIsNone(field.pre_save(Album(images=None), add=True))
