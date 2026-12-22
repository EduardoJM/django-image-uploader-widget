from django.contrib.admin.sites import AdminSite
from django.test import RequestFactory, SimpleTestCase

from demo.inline.models import Gallery, GalleryImage
from image_uploader_widget.admin import ImageUploaderInline


class SuperUser:
    is_active = True
    is_staff = True

    def has_perm(self, perm, obj=None):
        return True


def build_formset(inline_class):
    request = RequestFactory().get("/")
    request.user = SuperUser()
    return request, inline_class(Gallery, AdminSite()).get_formset(request)


class InlineHookTests(SimpleTestCase):
    def test_attributes_are_passed_to_formset(self):
        class CustomInline(ImageUploaderInline):
            model = GalleryImage
            drop_text = "DROP"
            drop_error_text = "INLINE-ERROR"
            accept = "image/png"

        _, formset = build_formset(CustomInline)
        self.assertEqual(formset.drop_text, "DROP")
        self.assertEqual(formset.drop_error_text, "INLINE-ERROR")
        self.assertEqual(formset.accept, "image/png")

    def test_hooks_receive_request(self):
        received = []

        class CustomInline(ImageUploaderInline):
            model = GalleryImage

            def get_drop_text(self, request):
                received.append(request)
                return "DROP-" + request.method

        request, formset = build_formset(CustomInline)
        self.assertEqual(formset.drop_text, "DROP-GET")
        # Django calls get_formset again from get_fields, so hooks may run twice.
        self.assertTrue(received)
        self.assertTrue(all(item is request for item in received))

    def test_hooks_without_request_still_work(self):
        class LegacyInline(ImageUploaderInline):
            model = GalleryImage

            def get_empty_text(self):
                return "LEGACY"

        _, formset = build_formset(LegacyInline)
        self.assertEqual(formset.empty_text, "LEGACY")
