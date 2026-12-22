from django.test import SimpleTestCase

from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget
from image_uploader_widget.widgets import ImageUploaderWidget


class DefaultIconTests(SimpleTestCase):
    def test_widget_renders_upload_icon_for_drop_and_empty(self):
        html = ImageUploaderWidget().render("image", None)
        self.assertEqual(html.count("bi-cloud-upload"), 2)

    def test_array_widget_renders_upload_and_add_icons(self):
        html = ImageUploaderArrayWidget().render("photos", [])
        self.assertEqual(html.count("bi-cloud-upload"), 2)
        self.assertEqual(html.count('class="add-icon"'), 1)

    def test_custom_icons_replace_defaults(self):
        widget = ImageUploaderArrayWidget(
            drop_icon="<i>D</i>", empty_icon="<i>E</i>", add_icon="<i>A</i>"
        )
        html = widget.render("photos", [])
        self.assertNotIn("bi-cloud-upload", html)
        self.assertNotIn('class="add-icon"', html)
