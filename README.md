# django-tiptap-editor

[![CI](https://github.com/Artui/django-tiptap-editor/workflows/tests/badge.svg)](https://github.com/Artui/django-tiptap-editor/actions/workflows/tests.yml)
[![PyPI](https://img.shields.io/pypi/v/django-tiptap-editor.svg)](https://pypi.org/project/django-tiptap-editor/)
[![Python versions](https://img.shields.io/pypi/pyversions/django-tiptap-editor.svg)](https://pypi.org/project/django-tiptap-editor/)
[![Django versions](https://img.shields.io/pypi/djversions/django-tiptap-editor.svg)](https://pypi.org/project/django-tiptap-editor/)
[![Docs](https://img.shields.io/badge/docs-artui.github.io-blue.svg)](https://artui.github.io/django-tiptap-editor/)
[![Coverage](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Artui/django-tiptap-editor/gh-pages/coverage.json)](https://github.com/Artui/django-tiptap-editor/actions/workflows/tests.yml)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![License](https://img.shields.io/pypi/l/django-tiptap-editor.svg)](LICENSE)

The [TipTap](https://tiptap.dev) rich-text editor for Django forms and the admin, with no npm.

![The editor in the Django admin, holding a heading, a paragraph with a link, a table and a bulleted list](https://raw.githubusercontent.com/Artui/django-tiptap-editor/main/docs/images/admin-editor.png)

```python
class ArticleAdmin(TipTapModelAdminMixin, admin.ModelAdmin):
    pass  # every TextField becomes a TipTap editor
```

- **Safe by default.** HTML is cleaned on the server to what that field's editor can produce,
  so a request that skips the editor cannot store a script.
- **Ready to use.** Tables, images with upload, links, lists, colours and a source view, in
  English and Swedish.
- **HTML or JSON.** Store HTML, or keep TipTap's own document in a `TipTapJSONField`.
- **Extensible.** Add extensions, toolbar buttons and themes without a build step.

Django 4.2 and later, Python 3.10 and later. Alpha: the API may change between minor releases.

## Installation

```bash
pip install django-tiptap-editor
```

Add the app to `INSTALLED_APPS` (it ships the static bundle):

```python
INSTALLED_APPS = [
    # ...
    "django_tiptap_editor",
]
```

## Quickstart

```python
from django import forms
from django_tiptap_editor.forms.fields import TipTapFormField


class ArticleForm(forms.Form):
    body = TipTapFormField()
```

In the admin:

```python
from django.contrib import admin
from django_tiptap_editor.admin.mixin import TipTapModelAdminMixin


@admin.register(Article)
class ArticleAdmin(TipTapModelAdminMixin, admin.ModelAdmin):
    pass  # every TextField (and TipTapJSONField) becomes a TipTap editor
```

Render the field with `{{ form.media }}` (or `{% tiptap_media %}`) in your template, and
display the stored HTML with `{% load tiptap %}{{ article.body|tiptap_html }}`. See the
[documentation](https://artui.github.io/django-tiptap-editor/) for configuration,
the upload/image-list contracts, theming, extension authoring, asset modes, and the
migration guide.

## Documentation

Full documentation is published at
[artui.github.io/django-tiptap-editor](https://artui.github.io/django-tiptap-editor/).

## License

MIT — see [LICENSE](LICENSE).
