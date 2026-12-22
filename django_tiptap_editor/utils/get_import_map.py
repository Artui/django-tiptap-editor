from __future__ import annotations

from typing import Any

from django.conf import settings

from django_tiptap_editor.utils.default_import_map import default_import_map


def get_import_map() -> dict[str, Any]:
    """Return ``settings.TIPTAP_IMPORT_MAP``, or a known-good default."""
    configured = getattr(settings, "TIPTAP_IMPORT_MAP", None)
    if configured is not None:
        return configured
    return default_import_map()
