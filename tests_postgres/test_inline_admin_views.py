"""Inline admin through the real admin views: need PostgreSQL, see CI."""

import shutil
import tempfile

from django.contrib.auth.models import Permission, User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from demo.inline.models import Gallery, GalleryImage
from tests.test_image_list_form_field import GIF

MEDIA_ROOT = tempfile.mkdtemp()


def tearDownModule():
    shutil.rmtree(MEDIA_ROOT, ignore_errors=True)


def gif(name="new.gif"):
    return SimpleUploadedFile(name, GIF, "image/gif")


@override_settings(MEDIA_ROOT=MEDIA_ROOT)
class InlineAdminViewTests(TestCase):
    def setUp(self):
        self.gallery = Gallery.objects.create()
        self.image = GalleryImage.objects.create(parent=self.gallery, image="a.png")
        self.url = reverse("admin:inline_gallery_change", args=[self.gallery.pk])

    def login(self, *permissions):
        user = User.objects.create_user("user", is_staff=True)
        user.is_superuser = not permissions
        user.save()
        user.user_permissions.set(Permission.objects.filter(codename__in=permissions))
        self.client.force_login(user)

    def post(self, rows, **data):
        data = {
            "items-TOTAL_FORMS": rows,
            "items-INITIAL_FORMS": 1,
            "items-0-id": self.image.pk,
            "items-0-parent": self.gallery.pk,
            **data,
        }
        return self.client.post(self.url, data)

    def test_superuser_can_edit(self):
        self.login()
        response = self.client.get(self.url)
        self.assertContains(response, 'src="/media/a.png"')
        self.assertContains(response, 'name="items-0-image"')
        self.assertContains(response, 'id="items-empty"')
        self.assertContains(response, 'class="iuw-add-image-btn')
        self.assertContains(response, 'class="iuw-delete-icon"')

    def test_view_only_user_sees_images_without_controls(self):
        self.login("view_gallery", "view_galleryimage")
        response = self.client.get(self.url)
        self.assertContains(response, 'src="/media/a.png"')
        self.assertContains(response, 'id="items-0"')
        self.assertNotContains(response, "&#x27;help_text&#x27;")
        for control in (
            'type="file"',
            'id="items-empty"',
            "iuw-add-image-btn",
            "iuw-empty",
            "iuw-drop-label",
            "iuw-delete-icon",
        ):
            self.assertNotContains(response, control)

    def test_delete_permission_keeps_delete_button_on_readonly_image(self):
        self.login("change_gallery", "view_galleryimage", "delete_galleryimage")
        response = self.client.get(self.url)
        self.assertNotContains(response, 'type="file"')
        self.assertContains(response, 'class="iuw-delete-icon"')
        self.assertRedirects(
            self.post(1, **{"items-0-DELETE": "on"}),
            reverse("admin:inline_gallery_changelist"),
        )
        self.assertFalse(self.gallery.items.exists())

    def test_add_replace_and_delete_images(self):
        self.login()
        self.post(2, **{"items-0-image": gif("b.gif"), "items-1-image": gif("c.gif")})
        names = list(self.gallery.items.order_by("pk").values_list("image", flat=True))
        self.assertEqual(len(names), 2)
        self.assertRegex(names[0], r"^b.*\.gif$")
        self.assertRegex(names[1], r"^c.*\.gif$")

        self.post(1, **{"items-0-DELETE": "on"})
        self.assertFalse(self.gallery.items.filter(pk=self.image.pk).exists())

    def test_field_errors_are_displayed(self):
        self.login()
        broken = SimpleUploadedFile("x.png", b"not an image", "image/png")
        response = self.post(2, **{"items-1-image": broken})
        self.assertContains(response, 'class="iuw-errors"', count=1)
        self.assertContains(response, "Upload a valid image.")
        self.assertEqual(self.gallery.items.count(), 1)
