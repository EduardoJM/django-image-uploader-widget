from django.core.files.uploadedfile import SimpleUploadedFile, TemporaryUploadedFile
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


class GetContextTests(SimpleTestCase):
    def setUp(self):
        self.widget = ImageUploaderArrayWidget()

    def subwidget_values(self, value):
        context = self.widget.get_context("photos", value)
        return [
            (item["value"], item["value_raw"])
            for item in context["widget"]["subwidgets"]
        ]

    def test_raw_paths_stay_aligned_with_urls(self):
        upload = SimpleUploadedFile("new.png", b"data", content_type="image/png")
        self.assertEqual(
            self.subwidget_values(["a.png", upload, "b.png"]),
            [("/media/a.png", "a.png"), ("/media/b.png", "b.png")],
        )

    def test_skips_temporary_uploaded_files(self):
        upload = TemporaryUploadedFile("big.png", "image/png", 4, None)
        self.addCleanup(upload.close)
        self.assertEqual(
            self.subwidget_values(["a.png", upload]),
            [("/media/a.png", "a.png")],
        )
