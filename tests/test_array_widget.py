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

    def test_rows_without_file_and_path_are_skipped(self):
        data = {
            "csrfmiddlewaretoken": "token",
            "photos-TOTAL_FORMS": "3",
            "photos-1-RAW": "",
            "photos-2-RAW": "a.png",
        }
        self.assertEqual(self.widget.value_from_datadict(data, {}, "photos"), ["a.png"])

    def test_huge_total_forms_is_capped(self):
        class CountingDict(dict):
            calls = 0

            def get(self, *args):
                CountingDict.calls += 1
                return super().get(*args)

        data = CountingDict(
            {"photos-TOTAL_FORMS": "1000000000", "photos-0-RAW": "a.png"}
        )
        result = self.widget.value_from_datadict(data, {}, "photos")
        self.assertEqual(result, ["a.png"])
        self.assertLess(CountingDict.calls, 20)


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


class CustomizationTests(SimpleTestCase):
    def test_renders_custom_texts_icons_and_accept(self):
        widget = ImageUploaderArrayWidget(
            drop_text="DROP-TEXT",
            empty_text="EMPTY-TEXT",
            empty_icon="<i>EMPTY-ICON</i>",
            drop_icon="<i>DROP-ICON</i>",
            add_icon="<i>ADD-ICON</i>",
            add_image_text="ADD-TEXT",
            accept="image/png",
        )
        html = widget.render("photos", ["a.png"])
        for text in (
            "DROP-TEXT",
            "EMPTY-TEXT",
            "<i>EMPTY-ICON</i>",
            "<i>DROP-ICON</i>",
            "<i>ADD-ICON</i>",
            "ADD-TEXT",
        ):
            self.assertIn(text, html)
        # data-accept plus the item, empty-form and temp file inputs.
        self.assertEqual(html.count('accept="image/png"'), 4)
        self.assertNotIn('accept="image/*"', html)

    def test_default_accept_is_images(self):
        html = ImageUploaderArrayWidget().render("photos", [])
        self.assertIn('accept="image/*"', html)
