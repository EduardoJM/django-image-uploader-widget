from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase

from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget


class ValueFromDatadictTests(SimpleTestCase):
    def setUp(self):
        self.widget = ImageUploaderArrayWidget()

    def test_uses_field_name_as_prefix(self):
        upload = SimpleUploadedFile("new.png", b"data", content_type="image/png")
        data = {
            "photos-TOTAL_FORMS": "3",
            "photos-0-RAW": "a.png",
            "photos-1-RAW": "b.png",
            "photos-1-DELETE": "on",
        }
        files = {"photos-2-image": upload}
        result = self.widget.value_from_datadict(data, files, "photos")
        self.assertEqual(result, ["a.png", upload])

    def test_missing_total_forms_returns_empty_list(self):
        self.assertEqual(self.widget.value_from_datadict({}, {}, "photos"), [])

    def test_invalid_total_forms_returns_empty_list(self):
        data = {"photos-TOTAL_FORMS": "abc"}
        self.assertEqual(self.widget.value_from_datadict(data, {}, "photos"), [])
