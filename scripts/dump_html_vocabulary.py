from __future__ import annotations

import json
import sys
from pathlib import Path

from django_tiptap_editor.constants import (
    DECORATING_FEATURES,
    DOCUMENT_FEATURES,
    EXTENSION_HTML_VOCABULARY,
    EXTRA_ATTRIBUTE_NAMES,
    EXTRA_ATTRIBUTE_TAGS,
    FEATURE_CORE,
    FEATURE_DEPENDENCIES,
)

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "js" / "test" / "fixtures" / "html-vocabulary.json"
FEATURES_FIXTURE = ROOT / "js" / "test" / "fixtures" / "feature-model.json"


def build() -> dict[str, object]:
    """The built-in vocabulary as plain JSON; a project's TIPTAP_EXTRA_EXTENSIONS stay out of it."""
    attributes: dict[str, set[str]] = {}
    styles: dict[str, set[str]] = {}
    for vocabulary in EXTENSION_HTML_VOCABULARY.values():
        for tag, entry in vocabulary.items():
            attributes.setdefault(tag, set()).update(entry.get("attrs", ()))
            styles.setdefault(tag, set()).update(entry.get("styles", ()))
    return {
        "generatedBy": "scripts/dump_html_vocabulary.py",
        "extensions": sorted(EXTENSION_HTML_VOCABULARY),
        "tags": {
            tag: {"attributes": sorted(attributes[tag]), "styles": sorted(styles[tag])}
            for tag in sorted(attributes)
        },
        "byExtension": {
            name: {
                tag: {
                    "attributes": sorted(entry.get("attrs", ())),
                    "styles": sorted(entry.get("styles", ())),
                }
                for tag, entry in sorted(vocabulary.items())
            }
            for name, vocabulary in sorted(EXTENSION_HTML_VOCABULARY.items())
        },
        "decorating": sorted(DECORATING_FEATURES),
        "documentFeatures": dict(sorted(DOCUMENT_FEATURES.items())),
        "extraAttributes": {
            "names": sorted(EXTRA_ATTRIBUTE_NAMES),
            "tags": {name: list(tags) for name, tags in sorted(EXTRA_ATTRIBUTE_TAGS.items())},
        },
    }


def build_features() -> dict[str, object]:
    """The always-on core and the dependency closure, which the JS build restates."""
    return {
        "generatedBy": "scripts/dump_html_vocabulary.py",
        "core": sorted(FEATURE_CORE),
        "features": sorted(set(EXTENSION_HTML_VOCABULARY) - FEATURE_CORE),
        "dependencies": {name: sorted(deps) for name, deps in sorted(FEATURE_DEPENDENCIES.items())},
    }


def render() -> str:
    """Return the fixture's exact bytes, so a byte comparison is the check."""
    return json.dumps(build(), indent=2) + "\n"


def render_features() -> str:
    """Return the feature-model fixture's exact bytes."""
    return json.dumps(build_features(), indent=2) + "\n"


def main(argv: list[str]) -> int:
    if argv == ["--check"]:
        fresh = (
            FIXTURE.read_text(encoding="utf-8") == render()
            and FEATURES_FIXTURE.read_text(encoding="utf-8") == render_features()
        )
        return 0 if fresh else 1
    FIXTURE.write_text(render(), encoding="utf-8")
    FEATURES_FIXTURE.write_text(render_features(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
