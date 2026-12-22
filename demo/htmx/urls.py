from django.urls import path

from . import views

urlpatterns = [
    path("required/", views.required_image, name="required"),
    path("required/<pk>/", views.required_image),
    path("optional/", views.optional_image, name="optional"),
    path("optional/<pk>/", views.optional_image),
    path("array_field/", views.album, name="array"),
    path("array_field/<pk>/", views.album),
    path("base/", views.page, name="htmx-base"),
    path("base/light/", views.page, {"theme": "iuw-light"}, name="htmx-light"),
    path("base/dark/", views.page, {"theme": "iuw-dark"}, name="htmx-dark"),
]
