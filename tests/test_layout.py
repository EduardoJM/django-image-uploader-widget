from django.test import SimpleTestCase

from demo.inline.models import GalleryImage
from image_uploader_widget.admin import ImageUploaderInline
from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget
from tests.test_inline_admin import build_formset


class LayoutTests(SimpleTestCase):
    def test_array_widget_defaults_to_scroll(self):
        html = ImageUploaderArrayWidget().render("photos", [])
        self.assertIn('class="iuw-inline-root"', html)

    def test_array_widget_grid(self):
        html = ImageUploaderArrayWidget(layout="grid").render("photos", [])
        self.assertIn('class="iuw-inline-root iuw-grid"', html)

    def test_inline_passes_layout_to_formset(self):
        class GridInline(ImageUploaderInline):
            model = GalleryImage
            layout = "grid"

        _, formset = build_formset(GridInline)
        self.assertEqual(formset.layout, "grid")
