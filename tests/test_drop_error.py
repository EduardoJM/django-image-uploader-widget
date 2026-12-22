from django.contrib.admin.sites import AdminSite
from django.test import RequestFactory, SimpleTestCase
from django.utils import translation

from demo.inline.models import Inline, InlineItem
from image_uploader_widget.admin import ImageUploaderInline
from image_uploader_widget.postgres.widget import ImageUploaderArrayWidget
from image_uploader_widget.widgets import ImageUploaderWidget


class SuperUser:
    is_active = True
    is_staff = True

    def has_perm(self, perm, obj=None):
        return True


class DropErrorTextTests(SimpleTestCase):
    def test_widget_renders_default_message(self):
        html = ImageUploaderWidget().render("image", None)
        self.assertIn('class="iuw-drop-error" role="alert" hidden', html)
        self.assertIn("Unsupported file type.", html)

    def test_widget_renders_custom_message(self):
        widget = ImageUploaderWidget(drop_error_text="WIDGET-ERROR")
        html = widget.render("image", None)
        self.assertIn("WIDGET-ERROR", html)
        self.assertNotIn("Unsupported file type.", html)

    def test_array_widget_renders_default_message(self):
        html = ImageUploaderArrayWidget().render("photos", [])
        self.assertIn('class="iuw-drop-error" role="alert" hidden', html)
        self.assertIn("Unsupported file type.", html)

    def test_array_widget_renders_custom_message(self):
        widget = ImageUploaderArrayWidget(drop_error_text="ARRAY-ERROR")
        html = widget.render("photos", [])
        self.assertIn("ARRAY-ERROR", html)
        self.assertNotIn("Unsupported file type.", html)

    def test_inline_passes_message_to_formset(self):
        class CustomInline(ImageUploaderInline):
            model = InlineItem
            drop_error_text = "INLINE-ERROR"

        request = RequestFactory().get("/")
        request.user = SuperUser()
        inline = CustomInline(Inline, AdminSite())
        formset = inline.get_formset(request)
        self.assertEqual(formset.drop_error_text, "INLINE-ERROR")

    def test_default_message_is_translated(self):
        with translation.override("pt-br"):
            html = ImageUploaderWidget().render("image", None)
        self.assertIn("Tipo de arquivo não suportado.", html)
