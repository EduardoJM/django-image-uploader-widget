from django import forms
from django.http import QueryDict
from django.test import SimpleTestCase

from demo.array_field.models import Album


class AlbumWithTitleForm(forms.ModelForm):
    title = forms.CharField()

    class Meta:
        model = Album
        fields = ["images"]


class InvalidFormRenderTests(SimpleTestCase):
    def render_images(self, stored, submitted):
        data = QueryDict(mutable=True)
        # The missing title makes the form invalid, so it is rendered again.
        data["images-TOTAL_FORMS"] = str(len(submitted))
        for index, path in enumerate(submitted):
            data[f"images-{index}-RAW"] = path
        form = AlbumWithTitleForm(data, {}, instance=Album(images=stored))
        self.assertFalse(form.is_valid())
        return str(form["images"])

    def test_forged_path_is_not_rendered(self):
        html = self.render_images(["a.png"], ["a.png", "private/secret.pdf"])
        self.assertIn('src="/media/a.png"', html)
        self.assertNotIn("secret.pdf", html)

    def test_forged_path_is_not_rendered_without_stored_images(self):
        html = self.render_images(None, ["private/secret.pdf"])
        self.assertNotIn("secret.pdf", html)

    def test_stored_paths_keep_submitted_order(self):
        html = self.render_images(["a.png", "b.png"], ["b.png", "a.png"])
        self.assertLess(html.index("/media/b.png"), html.index("/media/a.png"))
