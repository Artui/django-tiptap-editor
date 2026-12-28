from __future__ import annotations

import importlib

import pytest

import django_tiptap_editor
from django_tiptap_editor.apps import DjangoTipTapEditorConfig


def test_public_api_reexports() -> None:
    assert django_tiptap_editor.TipTapWidget is not None
    assert django_tiptap_editor.AdminTipTapWidget is not None
    assert django_tiptap_editor.TipTapModelAdminMixin is not None
    assert django_tiptap_editor.TipTapFormField is not None
    assert django_tiptap_editor.TipTapJSONField is not None
    assert django_tiptap_editor.TipTapJSONFormField is not None
    assert django_tiptap_editor.TipTapValue is not None
    assert callable(django_tiptap_editor.get_default_config)
    assert callable(django_tiptap_editor.validate_config)


def test_app_config() -> None:
    assert DjangoTipTapEditorConfig.name == "django_tiptap_editor"


@pytest.mark.parametrize(
    ("module", "name", "exported_from"),
    [
        ("admin.mixin", "TipTapModelAdminMixin", "admin"),
        ("forms.fields", "TipTapFormField", "forms"),
        ("forms.json_field", "TipTapJSONFormField", "forms"),
        ("widgets.admin_tiptap", "AdminTipTapWidget", "widgets"),
        ("utils.get_import_map", "default_import_map", "utils.default_import_map"),
    ],
)
def test_the_module_paths_of_0_19_still_import(module: str, name: str, exported_from: str) -> None:
    old = importlib.import_module(f"django_tiptap_editor.{module}")
    current = importlib.import_module(f"django_tiptap_editor.{exported_from}")
    assert getattr(old, name) is getattr(current, name)
