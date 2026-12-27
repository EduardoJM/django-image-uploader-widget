from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile
from django.http import QueryDict
from django.test import SimpleTestCase

from image_uploader_widget.postgres.fields import ImageListField


class HasChangedTests(SimpleTestCase):
    def has_changed(self, initial, data, **kwargs):
        field = ImageListField(blank=True, null=True).formfield(**kwargs)
        return field.has_changed(initial, data)

    def test_same_paths(self):
        self.assertFalse(self.has_changed(["a.png", "b.png"], ["a.png", "b.png"]))

    def test_empty_values(self):
        self.assertFalse(self.has_changed(None, []))
        self.assertFalse(self.has_changed([], []))

    def test_removed_reordered_and_new_images(self):
        upload = SimpleUploadedFile("a.png", b"data", "image/png")
        self.assertTrue(self.has_changed(["a.png", "b.png"], ["a.png"]))
        self.assertTrue(self.has_changed(["a.png", "b.png"], ["b.png", "a.png"]))
        self.assertTrue(self.has_changed(["a.png"], ["a.png", upload]))
        self.assertTrue(self.has_changed(["a.png"], [upload]))
        self.assertTrue(self.has_changed(None, [upload]))

    def test_unknown_paths_are_ignored(self):
        self.assertFalse(self.has_changed(["a.png"], ["a.png", "other.png"]))

    def test_disabled(self):
        self.assertFalse(self.has_changed(["a.png"], [], disabled=True))

    def test_callable_default(self):
        class AlbumForm(forms.Form):
            images = ImageListField(blank=True, default=list).formfield()

        form = AlbumForm(QueryDict("images-TOTAL_FORMS=0"))
        self.assertFalse(form.has_changed())
        self.assertNotIn("initial-images", str(form["images"]))
