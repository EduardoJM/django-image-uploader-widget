from django import forms
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase

from demo.array_field.models import Album
from image_uploader_widget.postgres.fields import ImageListField
from image_uploader_widget.postgres.forms import ImageListFormField

# 1x1 transparent GIF, a valid image for forms.ImageField.
GIF = (
    b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04"
    b"\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;"
)


class ImageListFormFieldTests(SimpleTestCase):
    def test_max_length_comes_from_field_not_size(self):
        field = ImageListField(size=5, max_length=200).formfield()
        self.assertEqual(field.max_length, 200)
        upload = SimpleUploadedFile("long-file-name.gif", GIF, "image/gif")
        self.assertEqual(field.clean([upload]), [upload])

    def test_max_length_is_optional(self):
        field = ImageListFormField(base_field=None)
        self.assertEqual(field.max_length, 150)

    def test_required_rejects_empty_list(self):
        field = ImageListFormField(base_field=None, required=True)
        with self.assertRaises(ValidationError) as ctx:
            field.clean([])
        self.assertEqual(ctx.exception.code, "required")

    def test_not_required_accepts_empty_list(self):
        field = ImageListFormField(base_field=None, required=False)
        self.assertEqual(field.clean([]), [])

    def test_runs_validators(self):
        def reject_all(value):
            raise ValidationError("rejected", code="custom")

        field = ImageListFormField(base_field=None, validators=[reject_all])
        with self.assertRaises(ValidationError) as ctx:
            field.clean(["a.png"])
        self.assertEqual(ctx.exception.error_list[0].code, "custom")

    def test_rejects_more_than_max_images(self):
        field = Album._meta.get_field("images").formfield()
        self.assertEqual(field.clean(["a.png", "b.png"]), ["a.png", "b.png"])
        with self.assertRaises(ValidationError) as ctx:
            field.clean(["a.png", "b.png", "c.png"])
        self.assertEqual(ctx.exception.code, "max_images")

    def test_disabled_field_accepts_none(self):
        class DisabledForm(forms.Form):
            images = ImageListFormField(base_field=None, required=False, disabled=True)

        form = DisabledForm({}, initial={"images": None})
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.cleaned_data["images"], [])
