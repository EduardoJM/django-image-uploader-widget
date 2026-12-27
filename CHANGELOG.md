# Changelog

## [2.0.2](https://github.com/EduardoJM/django-image-uploader-widget/releases/tag/2.0.2) (2026-12-27)

### Fixes

- Inline admin: users without change permission see the images instead of a raw dict, and the add area is only displayed with add permission ([#295](https://github.com/EduardoJM/django-image-uploader-widget/issues/295), [#325](https://github.com/EduardoJM/django-image-uploader-widget/issues/325)).
- Inline admin: validation errors are displayed over the image they belong to ([#296](https://github.com/EduardoJM/django-image-uploader-widget/issues/296), [#325](https://github.com/EduardoJM/django-image-uploader-widget/issues/325)).
- Inline admin: selecting another file for an image displayed again after an error works ([#325](https://github.com/EduardoJM/django-image-uploader-widget/issues/325)).
- Ordered inline: images can only be reordered when the user can change all of them, and new images are placed after the read-only ones ([#325](https://github.com/EduardoJM/django-image-uploader-widget/issues/325)).
- Inline admin: removing an image from a model with an optional image field deletes the object, instead of keeping it with an empty image ([#327](https://github.com/EduardoJM/django-image-uploader-widget/issues/327), [#328](https://github.com/EduardoJM/django-image-uploader-widget/issues/328)).
- Inline admin: the remove button is hidden on saved images that cannot be deleted. Users who can change but not delete can no longer empty an optional image with it ([#326](https://github.com/EduardoJM/django-image-uploader-widget/issues/326), [#328](https://github.com/EduardoJM/django-image-uploader-widget/issues/328)).
- Inline admin and array widget: dropped files are checked against `accept`, instead of only being images ([#302](https://github.com/EduardoJM/django-image-uploader-widget/issues/302), [#331](https://github.com/EduardoJM/django-image-uploader-widget/issues/331)).
- `ImageUploaderWidget`: clicks on the buttons of an inline in the same page no longer cause JavaScript errors ([#303](https://github.com/EduardoJM/django-image-uploader-widget/issues/303), [#331](https://github.com/EduardoJM/django-image-uploader-widget/issues/331)).
- `ImageListField`: saving an instance whose value is `None` stores `NULL` instead of raising `TypeError` ([#297](https://github.com/EduardoJM/django-image-uploader-widget/issues/297), [#324](https://github.com/EduardoJM/django-image-uploader-widget/issues/324)).
- `ImageListField`: a submitted row without a file and a path is skipped instead of causing a server error ([#299](https://github.com/EduardoJM/django-image-uploader-widget/issues/299), [#324](https://github.com/EduardoJM/django-image-uploader-widget/issues/324)).
- `ImageListField`: a disabled form field accepts `None` as its initial value ([#300](https://github.com/EduardoJM/django-image-uploader-widget/issues/300), [#324](https://github.com/EduardoJM/django-image-uploader-widget/issues/324)).
- `ImageListField`: unchanged images are no longer reported as changed, for example in the admin history ([#301](https://github.com/EduardoJM/django-image-uploader-widget/issues/301), [#330](https://github.com/EduardoJM/django-image-uploader-widget/issues/330)).
- `ImageListField`: a form for a field with a callable default, such as `default=list`, no longer renders a hidden `initial-` input, and a request without it no longer causes a server error ([#301](https://github.com/EduardoJM/django-image-uploader-widget/issues/301), [#330](https://github.com/EduardoJM/django-image-uploader-widget/issues/330)).

### Upgrade notes

- Projects that override the `inline_image_uploader.html` template need to update their copy to get the inline admin fixes.
- Projects that load the scripts by hand, instead of using `{{ form.media }}` or the admin, need to add `image-uploader-files.js` before the other scripts of the package.

## [2.0.1](https://github.com/EduardoJM/django-image-uploader-widget/releases/tag/2.0.1) (2026-12-27)

### Security

- `ImageListField`: when a submitted form had errors, the page rendered the storage URL of every submitted path, including forged ones. With a storage that signs URLs, such as a private S3 bucket, this could expose a file chosen by the user. Only paths already stored on the instance are rendered now ([#298](https://github.com/EduardoJM/django-image-uploader-widget/issues/298), [#319](https://github.com/EduardoJM/django-image-uploader-widget/issues/319)).

  Projects that use `ImageListField` in forms open to untrusted users should upgrade. Version 2.0.0 already prevented forged paths from being saved, but not from being rendered.

  Code that renders `ImageUploaderArrayWidget` directly, without the `ImageListField` form field, is not covered and must validate the paths itself.

### Documentation

- The "Prevent Raw Images Path Change" page describes the current behavior and the affected versions ([#308](https://github.com/EduardoJM/django-image-uploader-widget/issues/308), [#322](https://github.com/EduardoJM/django-image-uploader-widget/issues/322)).

### Internal

- CI checks the import order with isort, and also lints `demo/` and `tests_postgres/`. Thanks to [@MeHalogen](https://github.com/MeHalogen) ([#311](https://github.com/EduardoJM/django-image-uploader-widget/issues/311), [#320](https://github.com/EduardoJM/django-image-uploader-widget/issues/320)).
- Added `AGENTS.md` with rules for AI agents ([#321](https://github.com/EduardoJM/django-image-uploader-widget/issues/321)).

## [2.0.0](https://github.com/EduardoJM/django-image-uploader-widget/releases/tag/2.0.0) (2026-12-22)

### Breaking changes

- **Django 5.2 or newer is required.** Supported versions are Django 5.2 (LTS), 6.0 and 6.1, on Python 3.10+. Projects on Django 4.2 or 5.1 should stay on `1.1.1` ([#250](https://github.com/EduardoJM/django-image-uploader-widget/issues/250), [#275](https://github.com/EduardoJM/django-image-uploader-widget/issues/275), [#285](https://github.com/EduardoJM/django-image-uploader-widget/issues/285)).
- **`ImageListField` with `blank=False` rejects an empty list.** `required` and model validators are now applied, and `max_images` is checked on the server as well as in the browser ([#238](https://github.com/EduardoJM/django-image-uploader-widget/issues/238), [#239](https://github.com/EduardoJM/django-image-uploader-widget/issues/239), [#240](https://github.com/EduardoJM/django-image-uploader-widget/issues/240)).
- **The global `initialize()` function of the inline uploader was removed.** The inline JavaScript no longer adds helpers to `window`. To initialize content inserted dynamically (for example with htmx), call `window.IUWInline.initialize(element)` ([#257](https://github.com/EduardoJM/django-image-uploader-widget/issues/257)).
- **`ImageListField` with a custom storage now writes it to migrations.** Projects that pass `storage=` get a one-time `AlterField` migration ([#236](https://github.com/EduardoJM/django-image-uploader-widget/issues/236), [#254](https://github.com/EduardoJM/django-image-uploader-widget/issues/254)).

### Important fix

- **Django 6.0+: uploads through `ImageListField` were stored as arrays of characters** (for example `{a,d,m,i,n,...}` instead of `{admin_test/a.png}`). On Django 5.2, saving the same instance twice did the same. Rows saved with an affected version need to be fixed by hand ([#293](https://github.com/EduardoJM/django-image-uploader-widget/issues/293)).

### Security

- `ImageListField` ignores submitted paths that are not already stored on the instance, so a forged hidden input can no longer point the field at another file in the storage ([#263](https://github.com/EduardoJM/django-image-uploader-widget/issues/263)).
- `ImageUploaderArrayWidget` limits `TOTAL_FORMS` to the number of submitted fields, so a forged value can no longer keep a worker in a long loop ([#270](https://github.com/EduardoJM/django-image-uploader-widget/issues/270)).

### New features

- `image_click_action` on all three widgets: `"replace"` (default), `"preview"` or `"none"` ([#212](https://github.com/EduardoJM/django-image-uploader-widget/issues/212)).
- `layout = "grid"` on `ImageUploaderInline` and `ImageUploaderArrayWidget`: images wrap into rows instead of scrolling horizontally, and drag-and-drop ordering still works ([#200](https://github.com/EduardoJM/django-image-uploader-widget/issues/200)).
- A message is shown when the dropped files are not accepted, and its text can be changed with `drop_error_text` on all three widgets ([#260](https://github.com/EduardoJM/django-image-uploader-widget/issues/260)).
- The `get_*` hooks of `ImageUploaderInline` receive the `request`. Overrides that take no argument keep working ([#253](https://github.com/EduardoJM/django-image-uploader-widget/issues/253)).
- `ImageUploaderArrayWidget` accepts `drop_text`, `empty_text`, `drop_icon`, `empty_icon`, `add_icon`, `add_image_text` and `accept`, which were ignored before ([#237](https://github.com/EduardoJM/django-image-uploader-widget/issues/237)).
- A form reset button restores `ImageUploaderWidget` to its initial image ([#227](https://github.com/EduardoJM/django-image-uploader-widget/issues/227)).

### Fixes

- `ImageUploaderWidget` no longer collapses to a thin bar in the Django 6.1 admin ([#284](https://github.com/EduardoJM/django-image-uploader-widget/issues/284)).
- Array widget: a field name other than `images` now works, and a missing or invalid `TOTAL_FORMS` no longer causes a server error ([#226](https://github.com/EduardoJM/django-image-uploader-widget/issues/226), [#233](https://github.com/EduardoJM/django-image-uploader-widget/issues/233)).
- Array widget: when a form is shown again after a validation error, the hidden paths stay matched to their previews, and pending uploads are no longer listed ([#234](https://github.com/EduardoJM/django-image-uploader-widget/issues/234), [#235](https://github.com/EduardoJM/django-image-uploader-widget/issues/235)).
- `ImageListField` honors its `storage` in the widget and the form field, and accepts a callable storage ([#236](https://github.com/EduardoJM/django-image-uploader-widget/issues/236), [#254](https://github.com/EduardoJM/django-image-uploader-widget/issues/254)).
- Inline: ordering numbers increase as expected, deleted rows no longer count toward `max_num`, drag-and-drop state is kept per widget, and new rows are inserted in the right place ([#241](https://github.com/EduardoJM/django-image-uploader-widget/issues/241), [#242](https://github.com/EduardoJM/django-image-uploader-widget/issues/242), [#243](https://github.com/EduardoJM/django-image-uploader-widget/issues/243), [#244](https://github.com/EduardoJM/django-image-uploader-widget/issues/244), [#256](https://github.com/EduardoJM/django-image-uploader-widget/issues/256)).
- Widget: works when its script is loaded after the page (htmx). Dropping several files keeps only the first accepted one, so the preview matches the saved file. The clear checkbox respects the `disabled` and `checked` attributes ([#245](https://github.com/EduardoJM/django-image-uploader-widget/issues/245), [#255](https://github.com/EduardoJM/django-image-uploader-widget/issues/255), [#260](https://github.com/EduardoJM/django-image-uploader-widget/issues/260)).
- Preview modal: closes with Escape, keeps focus inside the dialog and returns it on close, restores page scrolling, and is no longer duplicated when opened twice. The delete and preview controls are buttons with translated labels ([#259](https://github.com/EduardoJM/django-image-uploader-widget/issues/259)).
- Image preview URLs are released when an image is replaced or removed ([#258](https://github.com/EduardoJM/django-image-uploader-widget/issues/258)).
- The Spanish and Russian translations of the invalid item message no longer raise `KeyError` ([#259](https://github.com/EduardoJM/django-image-uploader-widget/issues/259)).

### Documentation

- New pages: custom texts and icons for the array field, image click action, grid layout, and how to delete removed files from storage ([#237](https://github.com/EduardoJM/django-image-uploader-widget/issues/237), [#212](https://github.com/EduardoJM/django-image-uploader-widget/issues/212), [#200](https://github.com/EduardoJM/django-image-uploader-widget/issues/200), [#246](https://github.com/EduardoJM/django-image-uploader-widget/issues/246)).

### Internal

- SVG icons moved to template partials ([#261](https://github.com/EduardoJM/django-image-uploader-widget/issues/261)).
- Packaging metadata and `MANIFEST.in` cleaned up ([#250](https://github.com/EduardoJM/django-image-uploader-widget/issues/250), [#251](https://github.com/EduardoJM/django-image-uploader-widget/issues/251), [#252](https://github.com/EduardoJM/django-image-uploader-widget/issues/252)).
- Test suite with a PostgreSQL CI job, a pinned PyPI publish action, and Dependabot for GitHub Actions ([#247](https://github.com/EduardoJM/django-image-uploader-widget/issues/247), [#248](https://github.com/EduardoJM/django-image-uploader-widget/issues/248), [#249](https://github.com/EduardoJM/django-image-uploader-widget/issues/249), [#276](https://github.com/EduardoJM/django-image-uploader-widget/issues/276), [#293](https://github.com/EduardoJM/django-image-uploader-widget/issues/293)).
- The demo project was cleaned up and reorganized ([#229](https://github.com/EduardoJM/django-image-uploader-widget/issues/229), [#262](https://github.com/EduardoJM/django-image-uploader-widget/issues/262)).

## [1.1.1](https://github.com/EduardoJM/django-image-uploader-widget/releases/tag/1.1.1) (2026-04-23)

- Fix broken documentation links.

## [1.1.0](https://github.com/EduardoJM/django-image-uploader-widget/releases/tag/1.1.0) (2025-05-20)

- Limit max number of images that user can choose on inline and array field ([#217](https://github.com/EduardoJM/django-image-uploader-widget/issues/217), [#216](https://github.com/EduardoJM/django-image-uploader-widget/issues/216)).
- Allow to upload multiple files ([#215](https://github.com/EduardoJM/django-image-uploader-widget/issues/215)).
- The styles no longer set `font-family` ([#211](https://github.com/EduardoJM/django-image-uploader-widget/issues/211)).

## [1.0.1](https://github.com/EduardoJM/django-image-uploader-widget/releases/tag/1.0.1) (2024-12-04)

- `ImageListField`: fix the `accept` attribute of the file inputs.
- Dropped files that are not images are ignored.

## [1.0.0](https://github.com/EduardoJM/django-image-uploader-widget/releases/tag/1.0.0) (2024-09-01)

- **Breaking:** drop support for Django 3.2, 4.0 and 4.1.

## Older versions

See the [GitHub releases](https://github.com/EduardoJM/django-image-uploader-widget/releases).
