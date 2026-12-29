"""Database tests: need PostgreSQL (DATABASE_USE_POSTGRES=1), see CI."""

import shutil
import tempfile

from django.test import TestCase, override_settings

from demo.array_field.models import Album
from tests.test_image_list_field_save import upload

MEDIA_ROOT = tempfile.mkdtemp()


def tearDownModule():
    shutil.rmtree(MEDIA_ROOT, ignore_errors=True)


@override_settings(MEDIA_ROOT=MEDIA_ROOT)
class DatabaseSaveTests(TestCase):
    def test_image_name_and_url_after_save_and_reload(self):
        album = Album.objects.create(images=[upload()])
        name = str(album.images[0])
        storage = Album._meta.get_field("images").storage
        self.assertEqual(album.images[0].url, storage.url(name))
        album.refresh_from_db()
        self.assertEqual(album.images, [name])
        self.assertEqual(album.images[0].name, name)
        self.assertEqual(album.images[0].url, storage.url(name))

    def test_upload_is_stored_as_path(self):
        album = Album.objects.create(images=[upload()])
        album.refresh_from_db()
        self.assertEqual(len(album.images), 1)
        self.assertRegex(album.images[0], r"^admin_test/new.*\.png$")

    def test_existing_paths_and_uploads_keep_order(self):
        album = Album.objects.create(images=[upload("a.png")])
        album.refresh_from_db()
        first = album.images[0]
        album.images = [upload("b.png"), first]
        album.save()
        album.refresh_from_db()
        self.assertEqual(len(album.images), 2)
        self.assertRegex(album.images[0], r"^admin_test/b.*\.png$")
        self.assertEqual(album.images[1], first)

    def test_saving_twice_keeps_paths(self):
        album = Album.objects.create(images=[upload()])
        album.save()
        album.refresh_from_db()
        self.assertEqual(len(album.images), 1)
        self.assertRegex(album.images[0], r"^admin_test/new.*\.png$")

    def test_none_is_stored_as_null(self):
        album = Album.objects.create()
        album.refresh_from_db()
        self.assertIsNone(album.images)
