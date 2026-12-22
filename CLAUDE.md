# django-tiptap-editor

A TipTap (ProseMirror) rich-text editor for Django: a form widget and its admin variant, a
`ModelAdmin` mixin, form and model fields, and the built JavaScript they load. It stores HTML
by default, and JSON through `TipTapJSONField`. Django is its only dependency, and a project
that installs it never needs Node.

The hard part is the editor's schema, which has to read real HTML and write it back without
losing content. The Django side is small.

## Commands

- What CI checks, except the version matrix, the bundle rebuild, the version of a release branch
  (`make release-check-branch`) and the scan of the history for secrets:
  `make lint format-check test docs-build && uv run pre-commit run --all-files`, and in `js/`
  after `npm ci`: `npm run typecheck && npm test`.
- One test file: `uv run pytest tests/forms/test_fields.py --no-cov`. Without `--no-cov` it
  fails the 100% coverage gate, which counts the whole package.
- After any change in `js/src/`: `make build-js`, and commit the bundles it writes to
  `django_tiptap_editor/static/`. CI rebuilds them and fails on a difference.
- After any change to the vocabulary tables in `constants.py`:
  `uv run python scripts/dump_html_vocabulary.py`, and commit the fixtures it writes to
  `js/test/fixtures/`.
- The editor by hand: `make harness`.

`js/` installs with npm from `package-lock.json`, never pnpm. It needs Node 20.19, or 22.12 or
later; CI has 22. `make build-js` runs `npm install`, and npm 10 deletes the lock's `libc` lines:
restore the lock unless you changed a version.

Style, layering, comment length and the like are checks, in `pyproject.toml` and
`.pre-commit-config.yaml`; their messages say what to do.

## The security boundary is the server

- The browser is not the boundary. The editor's schema drops scripts and unknown nodes, but the
  widget is a `<textarea>`, and a client that skips the editor posts what it likes.
- What the form fields and `TipTapJSONField` accept, and what the `tiptap_html` filter displays,
  is sanitized in Python: `sanitize_html` for HTML, `sanitize_doc` and then `render_doc` for JSON.
- `TipTapValue` sanitizes its own HTML in `__post_init__`, so that every instance is safe, not
  only one read from the database. That is why `types/tiptap_value.py` imports upwards from
  `utils/`, inside the method.
- There is one allowlist, `EXTENSION_HTML_VOCABULARY` in `constants.py`: what each built-in
  extension emits. The rules of `sanitize_html` and the extension names derive from it, so never
  write a second list. A new extension adds its entry in the same commit, with a fixture for each
  tag, attribute and style property in `tests/utils/test_sanitize_html.py`.
- `js/test/html-vocabulary.test.ts` compares that table with what the editor really emits. When
  a TipTap upgrade makes it fail, saves would strip what the editor shows: extend the table, or
  stop the editor from emitting it.
- Never drop content silently. An unknown tag is unwrapped and its text kept; only the bodies of
  `script` and `style` go. A malformed value is a `ValidationError`, never an empty document.
- No sanitizer dependency: the package's own is built on `html.parser`. `nh3` is there for the
  tests, as a second opinion.

## Decisions that look like mistakes

- `admin/mixin.py`, `forms/fields.py`, `forms/json_field.py` and `widgets/admin_tiptap.py` only
  re-export. They are the import paths of 0.19 and earlier, so they stay.
- `js/src/tiptap-runtime.ts` is the only file in `js/src/` that imports TipTap's values. The
  bundle inlines them, and the glue build leaves them to the page's import map, which is how a
  project brings its own TipTap.
- The versions in `js/package.json` are exact, because the committed bundles are built from them
  and the corpus is checked against those versions. `upstream-drift.yml` reports newer ones.
- The corpus (`js/test/fidelity.test.ts`) also fails when a recorded normalization starts to
  round-trip exactly. That is an improvement: delete its line from `NORMALIZED`.
- A TipTap major that changes the API custom extensions use is a major version here too.

## What does not belong here

- Anything about one application: an email pipeline, a preview view, resolving merge tags,
  models or routes. The package gives such a project a documented contract or an extension point.
- The API of another editor. Moving from one is a recipe in the docs, not a compatible signature.

## API and types

- Options are keyword arguments or a config object, not a tail of positional arguments.
- A frozen dataclass for structured data. `dict[str, Any]` only where it is serialized, as in the
  widget's config, and `Any` only where Django's own type is `Any`.
- A dataclass or other type goes in `types/`, one per file, not beside the code that uses it.
- An exported name is in its subpackage's `__all__`, and in the root's when users need it.

## Releasing

- A merge to `main` publishes only when the version in `version.py` has no tag yet. A release is
  a PR from `release/X.Y.Z` that includes `make release-bump VERSION=X.Y.Z`, which needs a clean
  tree and also rebuilds the bundles, because the version is inside them.
- PyPI trusts the workflow file `release.yml` and the environment `pypi` by name. Renaming
  either breaks the next release, and no check here fails first.
