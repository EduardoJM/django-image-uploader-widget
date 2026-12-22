from django.contrib.messages import SUCCESS, add_message
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from demo.array_field.forms import AlbumForm

from .forms import OptionalImageForm, RequiredImageForm


def edit_form(request, form_class, url_name, pk=None):
    """Renders the form fragment that the htmx page swaps in."""
    model = form_class._meta.model
    instance = get_object_or_404(model, pk=pk) if pk else None
    form = form_class(instance=instance)
    if request.method == "POST":
        form = form_class(instance=instance, data=request.POST, files=request.FILES)
        if form.is_valid():
            instance = form.save()
            form = form_class(instance=instance)
            add_message(request, SUCCESS, "Saved")

    context = {"form": form, "instance": instance, "post_url": reverse(url_name)}
    return render(request, "htmx/form.html", context=context)


def required_image(request, pk=None):
    return edit_form(request, RequiredImageForm, "required", pk)


def optional_image(request, pk=None):
    return edit_form(request, OptionalImageForm, "optional", pk)


def album(request, pk=None):
    return edit_form(request, AlbumForm, "array", pk)


def page(request, theme=None):
    """Empty page whose button loads a form fragment with htmx."""
    context = {
        "destination": request.GET.get("destination"),
        "media": RequiredImageForm().media + AlbumForm().media,
        "theme": theme,
    }
    return render(request, "htmx/page.html", context=context)
