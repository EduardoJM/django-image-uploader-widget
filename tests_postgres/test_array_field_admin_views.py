"""Array field through the real admin views: need PostgreSQL, see CI."""

from django.contrib.admin.models import LogEntry
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from demo.array_field.models import Album


class ArrayFieldAdminViewTests(TestCase):
    def save(self, album, *paths):
        data = {"images-TOTAL_FORMS": len(paths)}
        data.update({f"images-{i}-RAW": path for i, path in enumerate(paths)})
        url = reverse("admin:array_field_album_change", args=[album.pk])
        self.assertEqual(self.client.post(url, data).status_code, 302)
        return LogEntry.objects.latest("pk").get_change_message()

    def test_history_only_records_real_changes(self):
        self.client.force_login(User.objects.create_superuser("user"))
        album = Album.objects.create(images=["a.png", "b.png"])
        self.assertEqual(self.save(album, "a.png", "b.png"), "No fields changed.")
        self.assertEqual(self.save(album, "a.png"), "Changed Images.")
        album.refresh_from_db()
        self.assertEqual(album.images, ["a.png"])
