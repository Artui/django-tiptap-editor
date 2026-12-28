from __future__ import annotations

from django_tiptap_editor.constants import ESM_CDN, GLUE_IMPORT_SPECIFIERS, TIPTAP_VERSION


def default_import_map() -> dict[str, str]:
    """Pin every glue specifier to the validated TipTap version on the CDN."""
    return {spec: f"{ESM_CDN}/{spec}@{TIPTAP_VERSION}" for spec in GLUE_IMPORT_SPECIFIERS}
