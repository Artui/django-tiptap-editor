# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.20.0] — 2026-12-22

### Removed

- **Python 3.10 support.** Python 3.10 reached its end of life in October 2026. This package now
  needs Python 3.11 or later; 0.19.1 is the last release that supports 3.10.

## [0.19.1] — 2026-12-15

### Fixed

- **Headings, lists and quotes in the Django admin look like headings, lists and quotes.** The
  admin's own stylesheet reached the editor's content: an `h2` was drawn as a blue title bar, and
  a bulleted list lost its bullets and moved right. On an admin page the content now starts from
  the browser's defaults. Only the display changes, not what is stored, and editors outside the
  admin are untouched. If you style `.ProseMirror` elements in the admin yourself, a rule now
  needs `.django-tiptap .ProseMirror` in front to win.

### Documentation

- **The README opens with what the editor does, a picture of it and the one mixin that adds it to the admin.**

## [0.19.0] — 2026-11-23

### Added

- **Ruled tables.** Inside a table, the table menu's **Table lines** item (a
  `menuitemcheckbox`, checked while the table is ruled; Swedish: *Tabellinjer*) rules it
  with `1px solid #d0d5dd`, and unchecking it takes the rules off it and every cell. Two
  toolbar controls follow `table` in the default toolbar: `tableBorderColor`, a swatch
  dialog like text color (presets from the new `tableBorderColors` config key, the custom
  colour under `colorPicker`, and **Remove** to take the lines off), and
  `tableBorderWidth`, a radio menu like font size whose trigger shows the table's width
  (presets from the new `tableBorderWidths` key). Each keeps the other half of the border
  and writes `<width> solid <colour>`; a border in another form reads as `1px` and
  `#d0d5dd`. They are disabled unless the caret is in a ruled table or while the editor is
  locked, and need the `table` feature. A ruled table is stored as `<table border="1">`
  with `border-collapse: collapse` merged into its width or min-width, and a literal
  inline `border` on every `th` and `td` (the colour in `rgb(...)` form), so it renders
  ruled with no stylesheet, in email too. Rows and columns added to it come out ruled. The
  editor commands are `setTableBorder(value)` and `unsetTableBorder()`. Tables start
  unruled, and an unruled table's markup is unchanged. Markup that arrives ruled now keeps
  its rules: a `<table border="1">` (any whole number above 0) loads ruled with its first
  cell's `border`, or the default lines when that cell has none, and a legacy `border="2"`
  is written back as `border="1"`; a cell's own `border` on an unruled table is kept. A
  document stored as JSON gains `"border": null` on every table, cell and header it saves.
- **The sanitiser keeps a table's rules.** The vocabulary gains `table[border]`, kept only
  as a whole number in ASCII digits (`border="2"` survives, `border="1px"` is dropped),
  `border-collapse` on `table`, and `border` on `th` and `td`. A `border` declaration on
  the `table` itself is still dropped: the rules live on the cells. `render_doc` rules a
  table as the editor does, `border="1"` and `border-collapse: collapse` on the table and
  each cell's `border` after its `text-align`; as before, it writes no table width or
  column sizes. The editor stores a cell's colour in the `rgb(...)` form the browser
  writes (`1px solid rgb(208, 213, 221)`), as it does text colour; JSON keeps the
  value as set.
- **`--tiptap-content-weight` sets the font weight of the editing area and the source
  view** (default `400`). Bold text is relative to it: `strong` and `b` take the browser's
  `bolder`, so a host that raises the token to `600` gets `900` bold.

### Changed

- **An unruled table's guide lines in the editor are dashed.** They were solid, which made
  a table look ruled in the editor that had no lines in the stored HTML. They keep the
  `--tiptap-content-border` colour, and a ruled table's own solid lines draw over them.
- **The editing area and the source view no longer inherit the host page's font weight.**
  On a page whose body weight was `500` or `600`, body text took that weight (bold rose to
  `900` at `600`), and headings at `700` barely stood out from `600` text. Both now sit at
  `--tiptap-content-weight`; the toolbar, menus and image picker still inherit the host's.
  A host whose body weight is below `400`, such as a light brand font at `300`, sees the
  content get heavier and restores it with `--tiptap-content-weight: 300`.

### Fixed

- **A field inside `<fieldset disabled>` mounts a locked editor.** The browser disables such
  a textarea (it matches `:disabled` and is not submitted) without setting its own
  `disabled`, so its editor stayed editable and announced no `aria-disabled`. The lock now
  reads `:disabled`, so a disabled fieldset at any depth locks the editor exactly as the
  field's own `disabled` does (toolbar disabled, `aria-disabled="true"`, out of the tab
  order, a label click does not focus it), while a field in the fieldset's first `<legend>`
  stays editable, as the browser leaves it enabled. Setting or clearing `disabled` on an
  ancestor fieldset later is followed both ways, and so is moving the field into or out of
  a disabled fieldset or inserting a `<legend>` ahead of the one that holds it.
- **A saved colour shows as the current one in the colour dropdowns.** The browser stores a
  colour as `rgb(...)`, so after a save and reload the text colour, highlight and table line
  colour dropdowns pressed no swatch and the custom colour input opened on black. Swatches
  now compare as hex, and an `rgb()` colour seeds the custom input.
- **Each image in the library picker is announced once (WCAG 2.2 4.1.2, 1.1.1).** A picker
  item read its title twice, as "Team photo Team photo": the thumbnail's `alt` repeated the
  caption beside it. The thumbnail is now decorative (`alt=""`) and the caption names the
  item; its `title` tooltip stays for a caption cut short.

## [0.18.0] — 2026-11-23

### Fixed

- **The editor has the accessible name, description and state of its field (WCAG 2.2
  4.1.2).** The editable area took focus with no name: the textarea that its `<label for>`
  points at is hidden, and nothing carried the label, help text or error state across. The
  editable now names its labels through `aria-labelledby` (a label without an `id` gets
  `<textarea id>-label`, then `-label-2` and so on by position), or carries the textarea's
  own `aria-labelledby`, `aria-label` or `title`, in the order the textarea itself was named
  by. A label that wraps the field is read as text, without the editor's content and
  toolbar. It also carries the textarea's `aria-describedby` and `aria-invalid`, sets
  `aria-required="true"` for a `required` field and `aria-multiline="true"`, and follows
  later changes to those attributes, as a morphing swap or a script makes them. A click on
  a label now focuses its editor and keeps the selection; the tab order is unchanged.
- **A `disabled` or `readonly` field mounts an editor that cannot be edited, and says so
  (WCAG 2.2 4.1.2).** Both attributes were ignored: the editor took typing, shortcuts and
  toolbar commands, and announced an ordinary editable textbox. Such a field now mounts with
  `isEditable` false, every control in the built-in toolbar carries `disabled` (a custom
  toolbar region or shell reads `editor.isEditable`), and the editable carries
  `aria-disabled="true"` for a disabled field or `aria-readonly="true"` for a read-only one
  (a field that is both is announced as disabled). A read-only editor stays in the tab order,
  as a read-only textarea does; a disabled one leaves it. Setting or clearing either
  attribute later, as a morphing swap or a script does, is followed both ways: an open
  source view is applied and closed and an open toolbar panel closes before the field locks,
  and unlocking leaves disabled what has nothing to act on, such as undo with no history or a
  control a custom button disabled itself. A read-only field's value is not rewritten, so it
  posts exactly what the server rendered.
  Image paste and drop upload and the image resize handles follow the same lock: they are
  off whenever the editor is not editable, including a consumer's own `editor.setEditable(false)`
  and an open source view (on 0.17.1 a dropped image still uploaded there), and a resize drag
  begun before the field locked commits nothing. A click on the label of a read-only field
  focuses its editor, as it does a native read-only textarea. A bubble or floating menu hides
  when the field locks while it is shown.

## [0.17.1] — 2026-11-23

### Changed

- **The image library picker is a native `<dialog>` opened with `showModal()`.** It sits
  in the browser's top layer, above any host modal, and the page behind it is inert, so
  `--tiptap-modal-z` no longer applies to it (it still stacks the dropdown panels portaled
  in a browser without the popover API). `.django-tiptap__modal-overlay` is now the
  `<dialog>` element itself, filling the viewport with the `--tiptap-overlay-bg` colour,
  and `.django-tiptap__modal` the box inside it; a press on the overlay outside the box
  still closes the picker. A host stylesheet that set `z-index` or `display` on
  `.django-tiptap__modal-overlay` should drop it.

### Fixed

- **The image library picker takes keyboard focus and gives it back.** Since 0.17.0 a
  pick in the image menu focused the editor, which for "From library…" left focus behind
  the modal. The picker is now a labelled modal dialog (`aria-modal="true"`, named by its
  heading): focus goes to its close button, then to the first image once the list loads;
  Tab and Shift+Tab cycle inside it; Escape, the close button, a press on the overlay or
  a pick closes it and returns focus to the editor, unless the editor was destroyed.
  [Theming](https://artui.github.io/django-tiptap-editor/theming/#dropdowns-and-the-keyboard)
  lists the keys.

## [0.17.0] — 2026-11-21

### Added

- **The toolbar dropdowns work from the keyboard, as WAI-ARIA menus and dialogs.** Font
  size and font family open as menus of radio items (`role="menu"`, `menuitemradio` with
  `aria-checked` on the current value); image, merge tags and table as menus of actions
  (`menuitem`, the table's groups divided by `role="separator"`); text color and highlight
  as non-modal dialogs (`role="dialog"`, swatches with `aria-pressed` on the current
  colour). Enter, Space, ArrowDown or ArrowUp on a trigger opens its panel and moves focus
  into it (the current value, else the first entry; ArrowUp the last action). In a menu,
  ArrowDown and ArrowUp move and wrap, Home and End go to the ends, a letter or digit
  jumps to the next item starting with it, and one item is tabbable at a time, so Tab
  closes the menu and moves on and Shift+Tab closes it and returns to the trigger; a
  colour dialog stays open on Shift+Tab and closes when focus leaves it for another part
  of the page. After a pick focus is in the editor, also when the image URL prompt is
  cancelled or the file dialog opens (the library picker takes focus itself, as of
  0.17.1); Escape returns it to the trigger. A mouse
  open still leaves focus, and the editor's selection, where it was. Menu items, swatches
  and the custom colour row show a `:focus-visible` ring distinct from the current-value
  marking. [Theming](https://artui.github.io/django-tiptap-editor/theming/#dropdowns-and-the-keyboard)
  names the keyboard model.

### Changed

- **`aria-haspopup` on the dropdown triggers names the popup**: `"menu"` on font size,
  font family, image, merge tags and table, `"dialog"` on text color and highlight (it was
  `"true"` on all seven). A stylesheet or test that selects `[aria-haspopup="true"]` needs
  the new values.

## [0.16.1] — 2026-11-20

### Fixed

- **A toolbar dropdown works again inside a modal, including a native `<dialog>`.** 0.16.0
  moved the open panel to `<body>` (or the shadow root) so the editor's edge could not cut
  it off, which took it out of any modal around the editor: in a Bootstrap modal, Tab from
  an open dropdown's trigger sent focus to the modal's first control instead of into the
  panel, and in a `<dialog>` opened with `showModal()` every panel was dead to mouse and
  keyboard. The open panel now stays inside its dropdown, right after the trigger, and is
  shown as a popover in the top layer, so nothing clips it and a modal's focus trap sees
  it as inside. In a browser without the popover API it is portaled into the nearest
  `dialog[open]`, `[role=dialog]`, `[aria-modal=true]` or `.modal`, else to `<body>` or the
  shadow root, and only there does `--tiptap-modal-z` still apply to it. Escape on an open
  panel now closes the panel only, not the modal around it, and a panel closes when the
  `<dialog>` it sits in is closed (also through a shadow host) or when its trigger stops
  rendering, as when a script hides the Bootstrap modal around it.
- **`font-family` whitespace is ASCII only.** The 0.16.0 grammar matched `\s`, which in Python
  also takes U+000B, U+001C to U+001F, U+0085, U+00A0, U+1680, U+2000 to U+200A, U+2028,
  U+2029, U+202F, U+205F and U+3000 around a comma and inside `var()`; a value holding any of
  them was kept. Only space, tab, CR, LF and form feed separate items now, and the rest drop
  the whole value. The same holds at either end: a value that starts or ends with one of the
  others (`"\u00a0Arial"`) is dropped instead of kept with it stripped.

## [0.16.0] — 2026-11-20

### Changed

- **The editor's border is darker, so the field's edge meets WCAG 1.4.11 non-text
  contrast (3:1) in both schemes.** `--tiptap-border` is `#858b97` in light (was
  `#d0d5dd`) and `#7a8190` in dark (was `#5b6270`). The toolbar and group separators, the
  menu and panel borders, the source note, the footer, the modal header and the image
  picker share the token and darken with it. Table cells in the editing area keep
  `#d0d5dd` in light: `--tiptap-content-border` now has that light default, so they no
  longer follow `--tiptap-border`; a project that sets `--tiptap-border` and wants tables
  to match sets `--tiptap-content-border` as well. A project that sets `--tiptap-border`
  keeps its value in both schemes, and the 3:1 is then the project's to keep.
- **`font-family` is validated by its own grammar, stricter than before.** Values that 0.15.0
  kept and that are now dropped: a dotted name (`Font.Name`), a value holding `#` or `%`, an
  empty item or trailing comma (`a,,b`, `a,`), and a newline between bare words
  (`Times\nNew Roman`). Quoted names, `var(--name)` and a line break at a comma are kept.

### Fixed

- **A toolbar dropdown is no longer cut off by the editor's edge.** On a narrow field
  the font-size, colour and other panels ran past the shell's right edge, and on a
  short one past its bottom, where they were clipped and could not be clicked. The open
  panel now moves to `<body>` (or to the shadow root holding the editor), takes the
  editor's tokens, font and direction with it, and is placed beside its trigger:
  end-aligned at the right edge of the viewport, above the trigger when there is more
  room there, and re-placed on scroll and resize. Tab still runs trigger, panel, next
  control; Escape and every other close return focus to the trigger; the textarea's
  `change` still fires once when focus leaves the editor and its panel together. A
  mousedown on a panel item inside a shadow root no longer closes the panel before the
  click lands. The panel stacks at `--tiptap-modal-z` (default `2000`), like the image
  picker.

- **The colour picker's "Custom…" row renders in the Django admin.** The row was a
  `<label>`, and the admin's `.aligned label` rules (display, padding, width and an
  `::after` pseudo) outranked its styling, collapsing the chip to its border and widening
  the panel. The row is now a `<div>`: no host label rule reaches it. The native input is
  named with `aria-label` (the translated "Custom…") and covers the whole row, so a click
  on the text still opens the picker. Class names are unchanged; a host selector written
  as `label.django-tiptap__picker` no longer matches.
- **Quoted `font-family` names are kept.** `sanitize_html` and the JSON mirror dropped any family
  containing a quote, including the built-in Times New Roman and Courier New presets and the
  double-quoted form browsers write. They are now kept as written. A quoted name containing a
  quote of its own kind, `;`, `\`, `<`, `>` or a line break is still refused. `var(--name)` and
  `var(--name, fallback)` are kept as one item, and a list may break across lines at a comma.

## [0.15.0] — 2026-11-18

### Added

- **Text labels on toolbar buttons, through `toolbarLabels`.** A new config key maps a
  toolbar button key to a label, e.g. `{"mergeTags": "Insert token"}`. The label shows as
  text after the button's glyph (before a dropdown's caret), and is the button's tooltip
  and accessible name. It works on every built-in button, the seven dropdown triggers and
  `ui.registerButton` buttons; on `fontSize` it replaces the size readout. Labels are
  set as text, never markup, and are not translated. `""` counts as no label, and a key the
  toolbar does not render is ignored. `validate_config` refuses anything but a dict of
  strings to strings. Fields without the key render as before.

- **Toolbar state for assistive technology.** Every toolbar button with an active state
  carries `aria-pressed` (`"true"` / `"false"`) that follows `.is-active` on each refresh:
  the built-in toggles, `link` (which opens a prompt rather than toggling, but reports the
  same state sighted users see), and any `ui.registerButton` spec with `isActive`. Buttons
  without one (`undo`, `redo`, `unlink`, `clearFormatting`) stay without it. Every dropdown
  trigger carries `aria-expanded`, `"false"` until opened and again after every way of
  closing it. Before, both states were visible only as classes.

- **Placeholders in translated strings.** The translator takes optional named parameters,
  `t(key, { name: "..." })`, filling `{name}` in the string; a key called without them
  returns what it did before. The new `fontSizeValue` key (`"{name}: {value}"` in en and
  sv) names the font-size trigger.

- **A `horizontalRule` toolbar button.** Name it in `toolbar` to insert a rule at the cursor;
  it is opt-in, so the default toolbar is unchanged, and it is hidden (with one warning) when
  the field's `features` leave `horizontalRule` out. Before, a toolbar naming it logged
  `unknown toolbar button` and rendered nothing.

- **A dark colour scheme, opt-in through `TIPTAP_COLOR_SCHEME`.** The setting takes
  `"light"` (the default, which changes nothing), `"dark"` or `"system"`, which follows
  `prefers-color-scheme`. The widget carries it and the glue writes it to `<html>` as
  `data-tiptap-theme`, unless the page set that attribute itself: a host template or toggle
  always wins, and setting the attribute is the API for a site with its own switch. Any
  other value raises `ImproperlyConfigured`. In the dark scheme the chrome goes dark and
  the editing area is a dark paper a step lighter than the toolbar; a highlighted run with
  no colour of its own gets a dark ink, and stored content is never rewritten. Every
  colour token has a dark value, and a token set by `ui.setTokens` or a host rule still
  beats either scheme. New tokens: `--tiptap-content-bg`, `--tiptap-content-fg`,
  `--tiptap-content-border`, `--tiptap-highlight-ink`, `--tiptap-highlight-glyph-bg`,
  `--tiptap-highlight-glyph-fg`, `--tiptap-swatch-border`, `--tiptap-swatch-border-hover`,
  `--tiptap-shadow-color`, `--tiptap-modal-shadow-color`, `--tiptap-overlay-bg` and
  `--tiptap-color-scheme`; their light defaults are the 0.14.0 colours. `get_color_scheme`
  reads the setting. See [Dark mode](https://artui.github.io/django-tiptap-editor/theming/#dark-mode).

- **`autolink` turns a typed URL into a link.** Off by default, so typing behaves as on
  0.14.0. It follows `linkProtocols`: with `["http", "https"]` a typed `ftp://` URL or bare
  email address stays plain text. On a field whose `features` leave out `link` it does
  nothing. A non-boolean value raises `ImproperlyConfigured`. See
  [Configuration](https://artui.github.io/django-tiptap-editor/configuration/).

- **The bound textarea fires `input` and `change`.** Every mounted field now dispatches a
  bubbling `input` on its textarea once per edit that changes the stored value, toolbar
  edits included, and `change` when focus leaves the editor with the value changed, so an
  auto-mounted field works with htmx `hx-trigger="input changed"`, a form autosave or a
  dirty-form check. Mounting, and opening or closing source view without an edit, fire
  nothing. While source view is open each keystroke now updates the bound value. The
  editor's native events keep bubbling to the form, so a form-level listener filters on
  `event.target`. `onChange` is unchanged. See
  [Events on the bound textarea](https://artui.github.io/django-tiptap-editor/api/#events-on-the-bound-textarea).

### Changed

- **The font-size trigger shows the current size instead of the `AA` glyph.** It reads
  `Default` (translated) on unsized text and the preset label (`16`) inside a sized run, a
  size off the `fontSizes` list showing without its `px`; its accessible name follows
  (`Font size: 16`), so the visible text is inside the name, and its tooltip stays the
  plain `Font size`. The trigger is as wide as its widest label, so it does not shift as
  the caret moves. `fontFamily` and the other dropdowns keep their glyphs.

- **Pasted plain URLs outside `linkProtocols` no longer become links in the editor.**
  Tiptap's own list (`ftp`, `sms`, `xmpp`, a bare email address as `mailto` and others) used
  to apply to pasted text whatever `linkProtocols` said, and the server then dropped the
  link on save. Stored output is unchanged; the editor now shows what will be stored.

### Fixed

- **A non-string `TIPTAP_ASSET_MODE` raises `ImproperlyConfigured`.** A list or dict (any
  unhashable value) raised a bare `TypeError` from the membership check instead of the
  settings error every other bad value gets.

## [0.14.0] — 2026-11-13

### Added

- **`extraAttributes` keeps a `class` on paragraphs and headings.** The config key takes
  `{"paragraph": ["class"], "heading": ["class"]}`; `TIPTAP_DEFAULT_CONFIG` grants it and a
  field may narrow that grant, not widen it. The editor parses the attribute, so it
  survives the source view, and the HTML sanitiser keeps it without admitting a tag the
  field's `features` leave out. In JSON storage the `doc` keeps it and the `html` mirror
  renders the project grant. Other node types and attribute names, or a
  name that is not a string, raise `ImproperlyConfigured`. `render_doc` gains an
  `extra_attributes` keyword, and `get_extra_attributes` reads a grant.

### Changed

- **Every `@tiptap/*` pin moves from 3.31.4 to 3.34.0.**
  The committed bundles are rebuilt from the new pins and pass the fidelity corpus.
  `TIPTAP_VERSION`, and with it the default external-mode import map, now names 3.34.0; a
  `TIPTAP_IMPORT_MAP` you set yourself keeps the versions it names.

### Fixed

- **A custom extension factory that reads `ctx.tiptap` no longer throws in the conversion helpers.**
  `DjangoTipTap.renderHTML`, `htmlToJSON` and `htmlToStored` passed an empty `tiptap` namespace,
  so the factory shown in the extending guide failed with "Cannot read properties of undefined
  (reading 'create')" whenever the config named it; they now pass the same namespace as the editor.

### Docs

- **Storage and the API reference say when the `html` mirror is re-derived.** A `doc` with no
  content keeps its stored `html` on save, and an in-place edit to `TipTapValue.doc` does not
  refresh `.html`.

## [0.13.0] — 2026-10-11

### Upgrade note — a custom extension may not declare a raw-text or MathML tag

`TIPTAP_EXTRA_EXTENSIONS` now refuses `math`, `noembed`, `noframes`, `plaintext`,
`textarea`, `title` and `xmp` with `ImproperlyConfigured`, as it already refused
`script`, `iframe`, `svg` and the other forbidden tags. A browser reads the content
of each by rules of its own, as raw text or as MathML, where the sanitiser reads
ordinary markup, so a kept one was checked as one thing and rendered as another:
escaped text inside `xmp` rendered as a literal `&lt;` and grew on every save.

A declaration that was accepted before can therefore start failing, and **not at
startup**: the system checks pass, and the error is raised where the setting is
read, which is when a TipTap form field cleans a value, when the `tiptap_html`
filter renders HTML-stored content, when a widget's config names custom
extensions, and when a `TipTapJSONField` validates a document. Have the extension
emit an ordinary element instead, such as a `span` or `div` with a class or data
attribute. A name given in the list form declares no tags and is unaffected.

### Added

- **`sanitize_html` is held against nh3 in the test suite.** Seeded fragments of
  hostile markup are sanitised, and every element of the result is cleaned again,
  on its own, by nh3 under the same allowlist; an attribute, style declaration or
  URL nh3 would refuse fails the run. Elements are compared one at a time because
  the two parse malformed markup differently, and a whole-document comparison is
  dominated by that difference. A pull request runs 10,000 fragments per field
  shape and the weekly drift run 100,000 (`SANITIZE_ORACLE_CASES`). Against the
  sanitiser before the duplicated-attribute fix above it fails, on an `href`
  written twice; it now passes. nh3 joins the development group only, and the
  package still depends on Django alone.

### Changed

- **Markup the input ends inside of is stored as text.** `<p>a<!-- b`,
  `<p>a<strong`, `<p>a<a href="b` and `<p>a</strong` each end inside a comment, a
  tag or an attribute value, and what became of that tail depended on the Python
  patch release: earlier ones, such as 3.10.11, 3.11.6 and 3.12.0, wrote it as
  text, and current releases of every supported version dropped it, so the field
  was saved without what was typed there. It is now written as text on every
  version, so `<p>a<!-- b` is stored as `<p>a&lt;!-- b</p>`, and a field posted
  this way stores the tail as visible text. This is deliberately not the
  browser's reading: a browser drops an unfinished tag, attribute value or
  comment, and ends an unfinished CDATA section at its first `>`, parsing what
  follows. Text keeps everything that was typed and runs none of it. Finished
  markup is unaffected, and so is the content of a `script`, `style`, `textarea`
  or other raw-text element the input ends inside of. The editor never writes a
  field that ends mid-tag.

### Fixed

- **On Python 3.14, an unfinished character reference no longer lets markup
  through `sanitize_html`.** From 3.14, `html.parser` hands a numeric reference
  left unfinished at the end of the input to the sanitiser as a reference whose
  name is the whole rest of the document, and a decimal reference running into a
  hex letter, such as `&#1a`, counts as unfinished wherever it sits. The
  sanitiser wrote that name out as it came, so
  `<p>&#1a<img src=x onerror=alert(1)></p>` was stored and rendered with the
  event handler intact, on the form path and through the `tiptap_html` filter.
  A name that is not a reference's is now written as text, so on 3.14 the rest of
  the field is stored as visible text rather than markup:
  `<p>&amp;#1a&lt;img src=x onerror=alert(1)&gt;&lt;/p&gt;</p>`. Python 3.10 to
  3.13 were not affected: they pass the reference along as text, and where a
  semicolon comes later in the field they go on to parse what follows as markup,
  which the sanitiser filters as usual.
- **End tags no longer make `sanitize_html` quadratic.** Each end tag scanned
  every element open below it, unknown tags included, and a client can open as
  many unknown tags as it likes, so `"<div>" * 40000 + "</b>" * 40000` took half a
  minute to clean, on restricted and unrestricted fields alike, and so did a
  closing `</div>` or `</strong>` under that many unknown tags. A count of the open
  elements per tag now answers a stray end tag at once, and the search for a match
  runs down from the innermost element, closing everything it passes, so each
  element is passed once. The same inputs take a fraction of a second, and the
  output is unchanged.
- **An attribute written twice keeps its first occurrence.** `sanitize_html` wrote
  every copy of it, so `<a href="/a" href="/b">` was stored with both, and it worked
  out `target` and `rel` from the last copy, where a browser reads the first. Only
  the first occurrence is now checked and written, so the stored value means what
  the browser made of the markup that was posted. Markup with no attribute written
  twice comes back unchanged.
- **A named character reference missing its semicolon keeps its meaning.**
  `sanitize_html` wrote a semicolon after the whole name, so `&ltimg`, which a
  browser shows as `<img`, was stored as `&ltimg;`, which it shows as `<img;`, and
  `&hellip`, shown as typed, became an ellipsis. Such a reference is now written as
  a browser reads it: the longest legacy name it starts with, then the rest as text
  (`&lt;img`), or all of it as text when it starts with none (`&amp;bar`). A
  reference with its semicolon, and a legacy one without (`&amp`, `&copy`), comes
  back as before. A reference that is the very last thing in the input is the
  exception on Python 3.10 to 3.13, whose `html.parser` passes it along as text:
  `x &lt` is stored as `x &amp;lt`, as it was in earlier releases.
- **A newline at the start of a `pre` no longer disappears on display.** A browser
  drops a newline that comes directly after `<pre>`. In `<pre><font>` followed by a
  newline it is not directly after, so the browser shows it, but `sanitize_html`
  unwraps the `font` and the stored `<pre>` began with the newline, which the
  browser then dropped. A second newline is now written ahead of it in that case,
  and ahead of a newline written as a reference (`&#10;`, `&NewLine;`), which the
  browser drops the same way. A newline directly after `<pre>` in the posted markup
  is dropped by the browser from both, and is left as it was.

## [0.12.0] — 2026-10-11

### Upgrade note — the admin renders a TipTap widget you configured

`TipTapModelAdminMixin` now renders a TipTap widget a project gives a field, where it
used to replace it with a bare `AdminTipTapWidget`. Three things can start failing,
each of which was silently ignored before:

- **A TipTap widget for `TipTapJSONField` in `formfield_overrides` must be in JSON
  storage.** It used to be replaced, so its storage never mattered. Rendered as
  given, one in HTML storage writes HTML into a field that parses a JSON envelope,
  and every save fails. A new system-check warning, `django_tiptap_editor.W001`,
  reports it on the admin class at startup; pass `storage="json"` to the widget. It
  skips a field the widget cannot reach (one with its own widget in `Meta.widgets`,
  one the form declares, one left off the form by `readonly_fields`, `exclude`,
  `fields` or `fieldsets`), and it is a warning because the admin's request-taking
  hooks (`get_form`, `get_fields` and the rest) can keep the widget off a field
  where no startup check can see it.
- **Only a TipTap widget in `formfield_overrides` is honoured.** An entry there is
  class-wide, so a non-TipTap widget on `models.TextField` (a smaller `Textarea`
  for the fields the mixin leaves alone, say) is still replaced by the editor on
  the fields the mixin applies to, as before. A TipTap widget there, a
  `TipTapWidget` subclass or an instance of one, now applies to every such field. A
  form's `Meta.widgets` names one field, and any widget given there is rendered,
  TipTap or not.
- **`height` and `maxHeight` must be CSS lengths**, and a `height` that was accepted
  before now raises `ImproperlyConfigured` when the widget renders: an integer
  (`500`, which the editor read as no height at all), a `var()` reference, and a
  percentage, whether plain or inside `calc()`. Write `"500px"`, set the
  `--tiptap-height` token instead of a `var()`, and use a viewport unit (`"60vh"`)
  or `calc(100vh - ...)` where a percentage was meant. `None` and `""` still read
  as unset.

### Added

- **A field can restrict what its editor can do with the `features` config key.**
  Hiding a button with `toolbar` left its feature reachable: an email field without
  heading buttons still made headings from `## `, Ctrl+Alt+2 and a pasted `<h2>`, and
  the same held for tables, images and colours. `features` lists the built-in
  extensions a field may use. The widget writes the resolved set into
  `data-tiptap-config`: the listed names, an always-on core (document, paragraph,
  text, line breaks, undo and the two cursors), and what each name needs, so
  `table` brings its rows and cells and `highlight` brings `textStyle`.
  `resolve_features` in `django_tiptap_editor.utils` returns the same set. A name
  that is not a built-in raises `ImproperlyConfigured`, `[]` leaves paragraphs and
  text, and a config without the key behaves as before. `AdminTipTapWidget` and a
  project-wide `TIPTAP_DEFAULT_CONFIG` resolve it the same way, and a field's own
  list wins. The server narrows with it, as the next entry describes. `docs/configuration.md` lists the
  names, the core and the dependency table, and `tests/test_configuration_documentation.py`
  holds that page equal to `constants`. In the browser an excluded extension is not
  mounted at all, so its input rules, shortcuts and paste handling do not exist;
  built-in toolbar buttons for it are not rendered (an explicit `toolbar` naming one
  logs a warning), image files dropped or pasted into a field without `image` are
  ignored, and a custom button can declare the feature it needs with `requires`.
  JSON-stored content that the restricted schema cannot build opens from its HTML
  mirror rather than empty, and so does an unrestricted field whose stored document
  names a node type nothing mounts (a removed custom extension, for example), where
  the editor used to open empty and the next keystroke saved that over the stored
  value. Naming a table row, cell or header alone gives the whole table.
- **A field's server-side sanitisation follows that field's own `features`.**
  Restricting the editor alone left the boundary where it was: a client posting the
  field directly, skipping the editor, could still store a heading, a table or a
  colour on a field whose editor could make none of them. `TipTapFormField` now
  cleans against `get_html_schema(config)` for its widget's merged config, which
  admits only the vocabularies of the resolved features plus the custom extensions
  that config names; a config without `features` gets exactly the allowlist it had,
  which `tests/fixtures/unrestricted_html_schema.json` holds. What the field lacks
  is converted rather than deleted: a heading, quote, code block, list item or
  table cell becomes a paragraph, with the list or table around it unwrapped, a
  paragraph the sanitiser opens is never nested inside another it opened, and
  cleaning twice changes nothing. An image goes whole, `alt` text included. An
  attribute or style property goes with its feature, so `text-align` needs
  `textAlign`, and the text-style features decorate tags without admitting any.
  `TipTapJSONFormField` narrows the submitted `doc` the same way with the new
  `narrow_doc` (in `django_tiptap_editor.utils`), driven by the
  `DOCUMENT_FEATURES` table in `constants`, and its mirror is, for most content,
  the markup the HTML path keeps for the same content; where a tag is shared
  between features (inline code on a field with only code blocks, a code block on
  one with only inline code, a style span whose feature is missing) the HTML path
  keeps an emptied tag the field admits and the document path drops the mark, as
  `docs/security.md` tabulates. A submitted value with an empty `doc` now has
  its HTML cleaned against the field's schema too, rather than the global one.
  `HtmlSchema` gains `paragraph_blocks`, empty by default, so a schema built by
  hand behaves as before. ORM and API writes, `loaddata` and the `tiptap_html`
  filter are not narrowed per field, a field's `linkProtocols` still limits only
  its editor, and changing `features` does not rewrite stored rows;
  `docs/security.md` lists each. The JS suite builds an editor for each built-in
  feature alone and checks what it can emit and hold against the allowlist and
  document table the server would clean that field against.
- **A `maxHeight` config key caps the editor.** `height` is a minimum, so an editor
  grew with its content for as long as anyone typed. With `maxHeight` set, the
  editing area stops at that height and its content scrolls inside it, under a
  toolbar that stays in view; source view is capped the same way. It takes the same
  CSS lengths as `height`, is also the `--tiptap-max-height` token, and defaults to
  no cap, so a field without it behaves as before.

### Fixed

- **A height configured for the admin's editors is the height they get.**
  `TipTapModelAdminMixin` put a bare `AdminTipTapWidget` on every field it applied
  to, replacing the widget a project gave the field in `formfield_overrides` or in
  its form's `Meta.widgets`, so a `height` (or any other config) set there never
  arrived. A TipTap widget from `formfield_overrides`, and any widget from
  `Meta.widgets`, is now rendered as given, for `TextField`s and `TipTapJSONField`s
  alike, and `AdminTipTapWidget` is only the default. The entry is found the way
  Django applies it; a `formfield_overrides` widget that is not a TipTap widget,
  the admin's own `AdminTextareaWidget` default included, is still replaced, since
  an entry there is class-wide. A TipTap widget on a `TipTapJSONField` that would
  write HTML is reported at startup with the warning `django_tiptap_editor.W001`
  (see the upgrade note). A `TextField`
  keeps `TipTapFormField` whichever widget renders it.
- **A `height` that is not a CSS length is refused instead of collapsing the
  editor.** A bare number or `"auto"` was written into the page as given and sized
  the editing area to a single line. A percentage, plain or inside `calc()`,
  resolves against the height of the element around the editor: where that element
  has none, as in the admin and most forms, it collapsed the editor the same way,
  and where it has one it rendered. `height` and `maxHeight` now take a number with
  a CSS length unit, or `calc()` / `min()` / `max()` / `clamp()` over such lengths;
  anything else raises `ImproperlyConfigured` naming the key and the value (the
  upgrade note above lists what newly raises and what to write instead). The browser runs the same rule on a config passed to
  `DjangoTipTap.init()`, reporting a refused value with `console.error` and keeping
  the default. Both sides are held to one table of accepted and refused values,
  and both read an empty string as unset.
- **Design tokens set on `:root`, including through `ui.setTokens`, reach the
  editor.** The defaults were declared on `.django-tiptap` itself, and an element's
  own declaration beats an inherited one, so `setTokens`, which writes onto the
  document root, changed nothing, and neither did a token in a `:root` rule. The
  defaults now sit on `:where(:root, :host)`, so every editor inherits them and any
  rule a project writes overrides them; a field's own `height` / `maxHeight` still
  wins over a page-wide token. `:host` keeps the defaults for a stylesheet loaded
  inside a shadow root, where `:root` matches nothing; there a token is set on the
  host element. No default value changed.

- **`TipTapModelAdminMixin` did not sanitise the fields it put an editor on.** It
  swapped the widget onto every `TextField` and left the form field a plain
  `CharField`, so an admin page stored whatever was posted, `<script>` included.
  It now makes the form field a `TipTapFormField` as well, unless the admin names
  its own `form_class` for `TextField` in `formfield_overrides` or the field in
  `Meta.field_classes`, and options given there (`max_length`, `strip`,
  `empty_value`) still reach the field. An empty submission is returned as the
  field's `empty_value`, `None` included, rather than sanitised into `""`, which is
  what `TipTapFormField` now does wherever it is used.

## [0.11.1] — 2026-10-06

### Changed

- **Every scheduled drift job now closes the issue it opened once the cause is
  gone.** The unpinned resolve, the newest-in-line build and the pin check each
  opened or updated an issue when they failed or found drift, and nothing closed
  it after a clean run, so an issue stayed open with no way to tell whether it
  was current. Each now comments on a clean run and closes its issue, as the
  next-major report already did. Each job names its issue once, since the step
  that opens it and the step that closes it find it by exact title, and
  `tests/test_upstream_drift_workflow.py` checks on every pull request that
  every job opening an issue can close it and that no two share one.

### Fixed

- **A stored document carrying a value of the wrong type renders instead of
  raising.** `render_doc` raised `TypeError` on a list or object where a
  heading's `level`, a link's `target` or a mark's `type` belongs, because each
  was looked up in a set or a dict, and `AttributeError` on `attrs` that is not a
  mapping, on any node or mark; `sanitize_doc` raised the same on a link's. A
  crafted POST through `TipTapJSONFormField` was therefore a 500 rather than a
  cleaned value, and so was saving such a document through `TipTapJSONField` or
  rendering it with the `tiptap_html` filter. Such a value is now skipped rather
  than raised on. `attrs` that is not a mapping gives every attribute its default,
  as it does in the editor. A mark type or link target that is not a string is
  ignored and its text kept, where the editor's JavaScript would turn
  `["_blank"]` into `_blank`: the server does not guess. A heading's level is
  read as a number, as the editor reads it, so `2.0` renders `h2` rather than
  `<h2.0>` and `true` renders `h1` rather than `<hTrue>`. An ordered list's start
  is read as a whole JSON number, so `2.0` numbers the list from 2, as the editor
  does, rather than from 1. Anything else writes no start, though the editor's
  browser reads `"2"`, `2.5` and `[2]` each as 2.
- **A body `TipTapJSONFormField` cannot parse is a field error in every case.**
  Its parse caught a syntax error, but `json.loads` also raises `RecursionError`
  on nesting deeper than its decoder recurses (about a thousand levels on Python
  3.10, so a 2 KB POST) and `ValueError` on an integer longer than 4300 digits.
  Both were a 500. `TipTapJSONField` had the same gap where it parses a string
  value from a fixture or a deserializer, and raises `ValidationError` there now.
- **A JSON document nested deep inside a node's `attrs` is a field error rather
  than a 500 through a `ModelForm` or the admin.** Such a body parses, and
  `sanitize_doc` bounds only how deeply nodes nest, so the form field accepted
  it. Django's `JSONField` then re-encodes the value with `json.dumps` in
  `validate` and again on save, and the encoder recurses once per level: on
  Python 3.10 an array some 945 levels deep, a 2 KB POST, passed validation and
  raised `RecursionError` in `save()`. Any value nested deeper than the new
  `MAX_JSON_DEPTH` (400 levels, counting every object and array) is now refused
  with a `ValidationError` by `TipTapJSONFormField`, by `TipTapJSONField.validate`
  and by `TipTapJSONField.get_prep_value`, the last because `save()` runs no
  validation. A document at the node limit reaches about 200 levels. Reading and
  rendering are unchanged, so a row already stored deeper still renders, but
  saving it again raises `ValidationError` until its document is replaced;
  `save(update_fields=...)` that leaves the document out still works.
- **Tables in the editor are readable under the Django admin's dark theme.** The
  editor keeps a light content area in both themes, and the admin's stylesheet
  paints every table row, near-black under its dark theme, so a table showed
  dark text on a near-black row. Its cell rules also gave header cells a
  different size and weight from the text around them. The editor's own rules
  now make rows transparent, give cells the editor's font size and line height,
  and make header cells bold. A cell's own background colour still applies, and
  so does a host's alignment for header cells: the admin's are left and top
  aligned.
- **`dumpdata` serializes a model with a `TipTapJSONField`.** Since the field
  was added, it handed the serializer the `TipTapValue` on the instance, which
  no serializer can encode, so `dumpdata` raised `CommandError` on the first row
  with a document and the whole dump failed, every other app's tables included.
  A fixture now carries the stored `{doc, html}` mapping, the column's own
  shape, and `loaddata` reads it back to the same value in JSON, JSONL and YAML.
  `TipTapValue.to_stored()` now returns the mirror as a plain `str` rather than
  a `SafeString`, which a YAML dumper refuses. An XML fixture is written but
  still does not load: Django's XML deserializer decodes a `JSONField` value a
  second time after `to_python`, which this field has already parsed into a
  `TipTapValue`.
- **`TipTapJSONField` sanitizes on save on every supported Django.** Django
  4.2.0 and 4.2.1 never call a `JSONField`'s `get_prep_value` when saving. On
  those two releases a mapping written through the ORM, an API or a fixture was
  stored exactly as given, a `javascript:` link in the `doc` and an event
  handler in the mirror included, and saving a `TipTapValue`, which is what the
  form field and the admin save, raised `TypeError`. Reading a row back
  re-sanitizes the mirror but not the `doc`. The Django floor is now 4.2.2,
  where Django restored the call.

## [0.11.0] — 2026-10-06

### Upgrade note — the editor moves to Tiptap 3

All `@tiptap/*` pins move from 2.27.3 to **3.31.4**, and the committed bundles are
rebuilt from them. The fidelity corpus round-trips 48 of 48 cases as before, and the
HTML the editor writes is byte-identical to 2.27.3's on 46 of them; the two that differ
are tables, below. Outside the corpus, nested styled spans change too. Tiptap 3 changes the primitive API custom extensions are written
against, so under the stability policy this is a breaking release.

**What to check before upgrading.**

- **Custom extensions** now receive Tiptap 3's `Editor`, `Extension`, `Mark`, `Node`
  and `mergeAttributes` from `ctx.tiptap` and `DjangoTipTap.tiptap`.
  `editor.commands.setContent` takes an options object, and a Tiptap 2 boolean is not
  rejected: it is read as empty options, so `setContent(html, false)` now emits an
  update. Write `{ emitUpdate: false }`. A node view's `getPos()` can return
  `undefined`. The undo extension is named `undoRedo` rather than `history`; its
  `undo`/`redo` commands are unchanged, and `config.extensions`, where every built-in
  name is a no-op, still names it `history` and refuses `undoRedo`. Extending has a
  section on each.
- **A `TIPTAP_IMPORT_MAP` override needs an `@tiptap/extensions` entry, and no longer
  needs `@tiptap/extension-character-count`.** Character count now comes from
  `@tiptap/extensions`, where Tiptap 3 moved it, so the glue imports that instead. An
  override replaces the default map rather than adding to it, and a module importing a
  specifier no map entry resolves does not run. The default map follows on its own.
  A self-hosted map pointing at the packages' own `dist/` files also has to resolve
  what those files import, which in Tiptap 3 includes `@tiptap/core/jsx-runtime`,
  `@tiptap/extension-list` and the StarterKit packages; Asset modes lists every one.
- **Tables re-save without the default `colspan="1" rowspan="1"`.** Tiptap 3 omits
  them, so a table stored by an earlier version changes its markup, not its content,
  the next time it is saved.
- **JSON storage keeps a colour as it was written.** Tiptap 3 reads `color` and
  `background-color` from the style as authored, so a pasted `#ff0000` is stored as
  `#ff0000` where 2.27.3 stored `rgb(255, 0, 0)`, and `render_doc` renders it that
  way. The HTML the editor writes is unchanged, because ProseMirror sets styles
  through the browser, which serialises colours as `rgb()`.
- **Nested styled spans are stored as one span.** Tiptap 3 turns on TextStyle's
  `mergeNestedSpanStyles`, so `<span style="color: red"><span style="font-size: 18px">`
  is read as both styles on the inner text, where 2.27.3 kept only the inner span's
  and dropped the colour. Such content, usually pasted, keeps a style it used to
  lose, and its markup changes the next time it is saved; the sanitiser keeps the
  merged span as written. The corpus has no nested span, which is why it does not
  show this.
- **Backspace and Delete behave differently at the edges of a list item.** StarterKit 3
  includes ListKeymap and it is on: Backspace at the start of the last item lifts it
  out of the list, and Delete at the end of an item joins the next item onto it,
  where both used to move the paragraph into the item before it. It adds no schema and
  no markup.
- **The bundle is about a fifth larger**: `tiptap.bundle.js` goes from 399,688 to
  479,348 bytes (125,350 to 149,909 gzipped). Most of it is `@tiptap/core` itself and
  the list package StarterKit 3 imports. The external-mode glue grows by 55 bytes.

### Added

- **The sanitiser keeps a link `title` and table-cell `text-align`.** Tiptap 3 parses
  both and renders them back, so without this the editor showed them and every save
  stripped them. `text-align` on `td`/`th` passes the same value gate as on
  paragraphs and headings, and `render_doc` writes both the way the editor's
  `renderHTML` does, rendering a cell alignment only for the `left`, `center` and
  `right` Tiptap renders, so a stored `justify` stays as invisible on the server as in
  the editor. The cases come from the editor itself:
  `js/test/editor-render-fixture.test.ts` generates
  `tests/utils/fixtures/editor_render.json` and fails while it is stale.
- **What the editor emits is now checked against what the server keeps.** Nothing
  compared them before, which is how Tiptap 3's two new attributes would have shipped
  stripped. `js/test/html-vocabulary.test.ts` renders every attribute in the editor's
  schema, and every corpus case, and fails on any tag, attribute or style property
  outside `EXTENSION_HTML_VOCABULARY`. It reads the vocabulary from a fixture
  `scripts/dump_html_vocabulary.py` writes and `tests/test_js_vocabulary_mirror.py`
  keeps current. The same test holds the JS registry's built-in names equal to the
  vocabulary's keys, which also had no check.

### Changed

- **The default import map is checked against the glue it serves.**
  `GLUE_IMPORT_SPECIFIERS` was a hand-kept list; `test_get_import_map` now reads the
  imports out of the committed `tiptap.glue.esm.js` and fails if the two differ.

### Fixed

- **The weekly next-major report now quotes what blocked it.** Since the job
  was added it has reported the newer Tiptap as blocked before any corpus case
  ran, and said the run's log named the error. It did not: the corpus ran under
  vitest's JSON reporter alone, which records a suite whose setup threw as every
  case skipped and the suite's message as an empty string, so the error was
  printed nowhere. The job now runs the default reporter beside the JSON one and
  the report quotes the error section vitest printed, frame and code excerpt
  included: the failed suite's, or the startup error when vitest cannot load at
  all, and the end of its output when it printed neither. For Tiptap 3 it names
  `Table.configure` on an import that has no default export -- the first of
  two, since `TextStyle` has none either and the suite stops at the first.
- **The same report stops once there is no newer major to price.** It set every
  Tiptap package to `latest`, which is the next major only while one exists;
  once the pins cross it, the job would have gone on reporting a corpus run
  under a heading about crossing a major. It now compares the major it resolved
  with the one `js/package.json` pins, and when they match it says so and closes
  the issue rather than updating it.

### Security

- **Tiptap 3.31.4 is outside GHSA-cp6q-959q-f8rh's affected range (`< 3.30.4`)**, so
  scanners stop flagging the bundled `@tiptap/core`. 2.27.3 already carried the code
  fix; this closes the alert as well.

### Docs

- **Extending has a section on writing extensions against Tiptap 3**, and Asset
  modes lists what a `TIPTAP_IMPORT_MAP` override must resolve, both for a rewriting
  CDN and for a self-hosted map of the packages' own files.
  `js/test/self-hosted-import-map.test.ts` regenerates both lists from the installed
  packages and fails while the page differs. Security lists the two new attributes.
- **A link on the Storage format page went nowhere on the published site.** It
  pointed at "Converting & rendering in the browser" with GitHub's slug for that
  heading, which keeps a hyphen on each side of the dropped `&`; MkDocs collapses
  them, so the anchor did not exist. MkDocs reports that at INFO, which a
  `--strict` build lets through. The link now uses the slug the site generates,
  and `mkdocs.yml` raises missing anchors to a warning, so the docs build fails
  on the next one.
- **The custom-extension example in Extending rendered a `div` while every
  settings block on the page declared an `aside`.** A reader who followed it
  exactly had the callout's wrapper unwrapped by the server-side sanitiser on
  the first save, and without the warning an undeclared extension gets,
  because the extension *had* declared a vocabulary, just not the one it used.
  The example now renders and parses `aside.callout`. `tests/test_documentation.py`
  reads both halves out of the page and sanitises what the one renders under
  what the other declares, so they cannot drift apart again.
- **The import map on the Asset modes page is now checked against the TipTap
  pin.** It restates the version a reader copies when overriding the default,
  and nothing compared it with `js/package.json`. `check_js_pins.py` now
  includes it, and the comparison of every restatement with the pin, which
  needs no network, also runs on every pull request through
  `tests/test_js_pin_mirrors.py` rather than only in the scheduled drift
  workflow, where a release that missed one would be reported after it had
  published.

## [0.10.1] — 2026-10-05

### Removed

- **`js/pnpm-lock.yaml`, which nothing read and which was answering for the
  tree on its own.** The Makefile and CI both install with `npm ci` against
  `package-lock.json`; nothing in the repository mentions pnpm. That file had
  not been regenerated since 0.10.0 and disagreed with `package.json` on three
  pins -- vitest 4.1.9 against 4.1.11, esbuild 0.28.1 against 0.28.2,
  typescript 5.7.3 against 5.9.3.

  An unread lockfile is not inert, because the dependency graph reads every
  lockfile it finds. Its stale vitest raised two advisories against versions
  this repository does not install and has not installed for weeks, and the
  security updater then failed on every attempt to patch a file no build
  consumes -- six red runs, none of which named anything a maintainer could
  act on. Deleting it removes the alerts and the failures together, and leaves
  one answer to "what does an install resolve here".

### Added

- **A weekly job that prices the next Tiptap major, in corpus cases.**
  `check_js_pins.py` already reports that a newer *line* exists and stops there,
  correctly -- crossing a major is a decision no check can make. What it could
  not say is what crossing would cost. `js-next-line` now answers that: it takes
  the newest Tiptap, holds the test toolchain at its pins, runs the fidelity
  corpus, and reports how many of the 48 documents still round-trip.

  It never gates and never proposes a bump. The pins have not moved. What it buys
  is that a parked migration is repriced every week instead of ageing quietly,
  and that the price moves on its own as upstream changes.

  **Two design choices came from running it rather than reasoning about it.**
  Moving every pin at once died on a jsdom/Node incompatibility that had nothing
  to do with the schema and would have been reported as a fidelity result, so
  only the Tiptap packages move. And a suite whose `beforeAll` throws leaves
  vitest marking every case *skipped*, not failed -- counted naively that reads
  as 48 documents losing their content, when in truth none were measured, so the
  report distinguishes the three outcomes and says "blocked" rather than "zero".

### Changed

- **The fidelity corpus is named for what it tests, not where it came from.**
  `tinymce-corpus.json` is now `fidelity-corpus.json`, the round-trip suite is
  "fidelity corpus round-trip", and the migration recipe is
  `recipes/migrating-from-another-editor.md`. The corpus outgrew its origin: what
  it asserts is that arbitrary real-world markup survives this schema, and naming
  one vendor made that read as a compatibility claim about that vendor.

  **The fixture's own `source` field is deliberately kept.** It records which
  editor and version produced the 48 samples, which is what regenerating them
  needs to know — a fixture that stopped naming its origin would be a double
  describing content no editor actually emits. Naming a source inside the data is
  provenance; naming it in the filename and the docs was positioning.

  Note that **`docs/recipes/migrating-from-tinymce.md` moves**, so any external link to
  that page will 404. No redirect plugin is configured; adding one for a single
  rename did not seem proportionate.

- **The three JavaScript build pins moved to the newest release in their own
  line** — `esbuild` 0.28.1 to 0.28.2, `typescript` 5.7.3 to 5.9.3, `vitest`
  4.1.9 to 4.1.11.

  Taken on evidence rather than on sight: the weekly `js-line-latest` job relaxes
  these exact pins to carets, installs whatever that resolves, and runs the suite
  and the bundle build against it. It was green on precisely these three
  versions before the bump was made, which is what that job exists to answer.

  **The committed bundles were rebuilt and did not change.** Moving a pin
  obliges a rebuild, because the bundles are built from the pins and the fidelity
  corpus is validated against that build — but an esbuild patch with no codegen
  change produces the same bytes, and `typescript` and `vitest` are type-checking
  and test tooling that never reach the output. All three are `devDependencies`,
  so nothing a consumer installs is affected.

  Tiptap 3, `jsdom` 30, `typescript` 7 and `vitest` 5 are deliberately **not**
  moved here. Each is a newer *line* rather than a newer release within one,
  which is a migration decision no CI job can make; the weekly check lists them
  so the gap stays on the record.

### Security

- **The shipped editor moves to Tiptap 2.27.3**, all sixteen `@tiptap/*` pins,
  and the committed bundles are rebuilt from it. External mode's default import
  map follows, since it pins the same version.

  **Its one source change is to `mergeAttributes()`**, the helper
  `DjangoTipTap.tiptap` and `ctx.tiptap` hand to custom extensions. An own
  `__proto__` key in an argument is now stored as a plain property instead of
  replacing the merged object's prototype. Before, ProseMirror's serializer
  walked that prototype like ordinary attributes, so a key on it could render as
  an event handler.

  **The editor's own extensions and the `docs/extending.md` example were not
  affected**: none of them hands `mergeAttributes()` an object taken from the
  document. What was exposed is a custom extension that does -- in practice one
  reading JSON storage, where `JSON.parse` keeps an own `__proto__` key and
  `sanitize_doc` checks only link and image URLs. The new
  `merge-attributes.test.ts` builds such an extension, and on 2.27.2 it renders
  `<span onclick="alert(1)">`.

  **External mode, a self-hosted Tiptap or a custom `TIPTAP_IMPORT_MAP` does
  not get this from the bundle.** There `mergeAttributes()` comes from your own
  `@tiptap/core`, which needs to be 2.27.3 or later. The startup version check
  warns only on a different major, so an import map still pinned at 2.27.2
  produces no warning.

  It is the same change, line for line, that `@tiptap/core` 3.30.4 made for
  GHSA-cp6q-959q-f8rh. That advisory's affected range is `< 3.30.4` and does
  not list this backport, so a scanner reading it will keep flagging 2.27.3 even
  though the code it describes is fixed here.

  **`@tiptap/pm` 2.27.3 also raises its `prosemirror-view` floor**, so the
  bundle moves `prosemirror-view` 1.41.9 to 1.42.6 and `prosemirror-model`
  1.25.9 to 1.25.12. One consequence is visible to scripts: in every browser,
  ProseMirror now puts a zero-size `img.ProseMirror-separator` in front of an
  inline atom such as an image when it opens a block or follows another atom, so
  `querySelector("img")` inside the editor can return the separator rather than
  the image. Take an image's element
  from `editor.view.nodeDOM(pos)`, as the resize overlay already does. The
  separator is view-only and never reaches saved content.

## [0.10.0] — 2026-08-26

### Upgrade note — content is now sanitised on the server

**What changes.** Until now nothing on the server inspected what a project stored.
The editor's schema drops scripts and unknown tags, but it runs in the browser, and
the widget is a plain `<textarea>`: a client that never loads the editor posted
whatever it liked, and the docs told you to render it with `|safe`. That is fixed.

- Submitted HTML is put through an allowlist when the form cleans it
  (`TipTapFormField`), and again when it is displayed (`{{ value|tiptap_html }}`).
- The allowlist is built from the extensions the editor mounts, so markup the editor
  produces round-trips byte-identically. Anything else has its tag unwrapped and keeps
  its text; `script` and `style` bodies are dropped whole.
- `TipTapValue` sanitises its `html` mirror on construction, so a value is safe to
  render however it was built — including the one a `ModelForm` leaves on
  `form.instance` after validation fails.
- A `<a target="_blank">` always carries `rel="noopener noreferrer"`, whatever the
  stored document asked for.
- No new dependency: the package still requires only `django>=4.2`.

**What to check before upgrading.**

1. **Custom extensions.** If you set `TIPTAP_EXTRA_EXTENSIONS`, declare what each
   extension emits, or its markup is unwrapped on the next save. The list form still
   works and now warns, naming the extension:

   ```python
   TIPTAP_EXTRA_EXTENSIONS = {
       "callout": {"aside": {"attrs": ["class"], "styles": ["background-color"]}},
       "shortcuts": {},  # emits no markup of its own
   }
   ```

2. **Templates.** Swap `{{ article.body|safe }}` for
   `{% load tiptap %}{{ article.body|tiptap_html }}`. `|safe` still renders whatever
   the column holds; the filter sanitises it first, which is what makes it right for
   rows written before this release.

3. **Anything that writes the JSON field directly.** Values that used to become an
   empty document now raise `ValidationError`: assigning a string, a list, or any
   non-mapping to a `TipTapJSONField`, and posting `[]` / `"oops"` / `42` to
   `TipTapJSONFormField`. If you were relying on the old coercion, you were storing
   empty documents.

4. **Very deeply nested content.** Documents and markup nested deeper than 100 levels
   are refused with a `ValidationError` instead of raising `RecursionError` out of a
   save.

**Content already stored.** Nothing is rewritten in place — existing rows keep exactly
the bytes they have. Rendering them with `|tiptap_html` cleans them at display time.
To clean the column itself, run the sanitiser over it in a data migration:

```python
from django_tiptap_editor import sanitize_html

for article in Article.objects.all().iterator():
    cleaned = str(sanitize_html(article.body))
    if cleaned != article.body:
        article.body = cleaned
        article.save(update_fields=["body"])
```

JSON-stored rows are re-derived from their sanitised `doc` on their next save, as
before.

### Added

- **`sanitize_html`** — an allowlist HTML sanitiser in pure Python, exported from the
  package root. Unknown tags are unwrapped rather than deleted, so no pass can quietly
  empty a document; `script` and `style` bodies are the exception and are dropped
  whole. Link and image URLs are protocol-allowlisted, inline styles keep only allowed
  properties with values that pass the same conservative CSS gate the JSON renderer
  uses, and character references are re-emitted as written so an author's `&nbsp;`
  survives a save.
- **`get_html_schema` / `HtmlSchema`** — the allowlist itself, built from
  `EXTENSION_HTML_VOCABULARY`: one entry per built-in extension declaring the tags,
  attributes and style properties it emits. `BUILTIN_EXTENSIONS` is derived from that
  table's keys, so the names the editor knows and the markup the server accepts come
  from one place and cannot drift apart.
- **`TIPTAP_EXTRA_EXTENSIONS` accepts a vocabulary.** A mapping of extension name to
  `{tag: {"attrs": [...], "styles": [...]}}` joins the allowlist, so a custom node's
  markup survives sanitisation. A tag that executes script or loads a document, and
  any `on*` attribute, are refused with `ImproperlyConfigured`.
- **`tiptap_html` renders a stored HTML string**, not only a `TipTapValue` or a bare
  doc — one filter for both storage formats, and the display-time boundary for content
  stored before this release.

### Fixed

- **A JSON string assigned to `TipTapJSONField` is parsed instead of refused.**
  `models.JSONField` defines no `to_python`, so this field's `super()` call was
  `Field.to_python` -- a no-op that handed the string on unparsed. A value from a
  fixture or a deserializer became an empty document without a word.

- **A row seeded by the HTML-to-JSON migration survives its next save.** The
  documented recipe seeds rows as `{"doc": {}, "html": "<p>legacy</p>"}`, and the
  stored mirror was unconditionally re-derived from the doc -- which, for an empty
  doc, renders `""`. Every migrated row was blanked the next time it was saved. The
  seeded mirror is now kept when the doc has no content, and it is still sanitised,
  because the value runs its HTML through the allowlist on construction.

- **Stored XSS on the HTML path.** `TipTapFormField` accepted the POST body verbatim:
  a plain `forms.Form` fed `<img src=x onerror=…>` reported success and handed that
  string back on `cleaned_data`, and the docs said to render it with `|safe`. The field
  now sanitises in `to_python`, so length validation counts what will be stored and the
  value a view saves is already reduced to markup the editor could have produced.
- **Stored XSS on the JSON path without a model.** A plain `forms.Form` with
  `TipTapJSONFormField` put the client's `html` on `cleaned_data` as a `SafeString`:
  the mirror was only re-derived at the ORM boundary, so any preview, wizard or
  non-`ModelForm` handler rendered attacker markup. The form field now validates the
  envelope, protocol-allowlists the `doc`, and re-derives the mirror from it.
- **`TipTapValue.from_stored` marked caller-supplied HTML safe.** The mirror is now
  sanitised in `__post_init__`, so the invariant holds for every instance rather than
  for values that happen to have made a database round trip.
- **`tiptap_html` returned a `TipTapValue`'s mirror verbatim** while rendering a bare
  doc safely. Both branches now end at the same guarantee.
- **Assigning a non-mapping to a `TipTapJSONField` persisted an empty document.**
  A string, a list or a number silently emptied the row; the migration case the docs
  describe (copying a legacy HTML column across) would have emptied every row with no
  error. `from_stored` now raises `ValidationError` and says what the value should have
  been.
- **`'[]'`, `'"oops"'` and `42` cleaned successfully into an empty document** through
  `TipTapJSONFormField`. They are field errors now: a form that reports success while
  discarding the submission is worse than one that refuses it.
- **Unbounded document nesting.** A few kilobytes of nesting validated fine and then
  raised `RecursionError` out of `get_prep_value` — a 500, not a field error. Both the
  document walker and the HTML sanitiser now refuse content deeper than
  `MAX_DOCUMENT_DEPTH`.
- **Link `rel` and `target` were emitted from the document with no allowlist**, so a
  stored `rel="opener"` re-enabled the `window.opener` handle `target="_blank"` implies
  away. `target` is restricted to `_blank`/`_self`, `rel` to known-safe tokens, and
  `_blank` always carries `noopener noreferrer`.
- **`TipTapWidget`'s docstring described a config precedence no subclass follows** —
  it claimed subclass overrides win over a per-instance `config=`, while
  `AdminTipTapWidget` (and its own docstring) do the opposite.
- **`docs/security.md` argued for `|safe` from browser-side controls alone** and its
  Caveats section never mentioned that a direct POST bypasses every one of them. The
  page now describes where sanitisation actually happens and enumerates what survives.


- **`TipTapJSONField` works in a `ModelForm`, `full_clean()` and the admin.** The
  field had no `validate()`, so Django's `JSONField.validate` ran `json.dumps()`
  over the `TipTapValue` the field hands back -- a dataclass, not JSON -- and
  every non-empty document failed with "Value must be valid JSON". The plain ORM
  path accepted the identical value, so the two entry points disagreed
  completely and the field did not work in either of its most common
  deployments. Validation now checks the `{doc, html}` mapping that actually
  reaches the column, which keeps the JSON contract honest (a document carrying
  something unserializable is still a validation error) while letting the real
  Django paths through.

- **Submitting with the source view open saves what the source view shows.**
  Nothing flushed the raw-HTML textarea back into the form field, and the two
  storage modes failed in opposite directions: HTML storage copied raw mid-edit
  markup into the field on every keystroke, so a submit persisted markup the
  schema would have dropped, while JSON storage copied nothing at all, so the
  edit was silently lost. Both are the same defect -- the bound field held
  something other than what the schema produces. Submitting now re-parses the
  source through the schema first, exactly as closing the source view does, and
  closes the view so the author sees the normalized result. The flush is wired
  to `submit` (native and `requestSubmit()`) and to `formdata` (the ajax
  submissions that build a `FormData` from the form), and the per-keystroke raw
  sync is gone: the field only ever carries a schema-produced value in its
  storage format.

- **A `tiptap_fields` entry that matches nothing is a system-check error.**
  `TipTapModelAdminMixin` silently ignored a name that is not a field on the
  model, or one naming a field the widget cannot apply to: the admin just
  rendered a plain textarea and nothing said why. Such an entry is now reported
  by Django's check framework at startup (`django_tiptap_editor.E002` and
  `E003`). A bare string other than `"__all__"` is reported too
  (`django_tiptap_editor.E001`) -- it was matched with `in`, i.e. a substring
  test, so `"somebody"` quietly turned `body` into an editor.

### Changed

- Text and attribute values rendered by `render_doc` escape `&`, `<`, `>` and (in
  attributes) `"`, rather than also rewriting `'` to `&#x27;`. Escaping exactly what a
  browser's own serialiser escapes is what lets a document round-trip through the
  sanitiser unchanged; an apostrophe is inert in text and inside a double-quoted
  attribute either way.
- `get_extra_extensions()` returns a mapping of name to declared vocabulary (`None`
  when undeclared) rather than a `frozenset` of names.

- **`TipTapJSONField` validates a document's node and mark vocabulary.** Nothing
  checked a stored document's `type` names against anything. The only vocabulary
  that existed at rest was the server-side renderer's dispatch, which keeps an
  unknown node's children and drops the wrapper -- so because the `html` mirror
  is re-derived from the `doc` on every save, a custom node registered by the
  documented extension recipe round-tripped in the editor and was flattened out
  of the stored mirror on the first save, silently. `full_clean()`, a
  `ModelForm` and the admin now reject a document whose node or mark types the
  mirror cannot render. Types your own extensions add are declared in
  `TIPTAP_EXTRA_EXTENSIONS`, which already declares extension names for config
  validation; declaring one means the `doc` keeps it and the derived mirror
  still cannot represent it, so render those documents from `doc`. Documents the
  editor itself produces are unaffected. Writes through the plain ORM are not
  validated, as everywhere else in Django.

### Docs

- Extending: a section on custom nodes under JSON storage -- what
  `TIPTAP_EXTRA_EXTENSIONS` now declares, and why a declared type still has to
  be rendered from `doc` rather than from the `html` mirror.


## [0.9.0] — 2026-08-18

### Added

- **Images resize by dragging their corners.** Selecting an image in the editor
  body now shows four corner handles; dragging one sets the width and height the
  document asks for, preserving the aspect ratio and clamping to the editor's
  own width. Set `imageResize: False` to pin images to their inserted size.

  This is a display size, not a re-encode: the uploaded file is untouched and
  keeps its own resolution. The size is committed as the unitless `width` /
  `height` attributes the corpus already uses, so it survives both storage
  formats, and the whole drag lands as one transaction -- one undo step, not one
  per pixel. Legacy content whose size lives in `style="width: 500px"` has those
  declarations cleared on resize (`float` and `margin` are kept), since a style
  width would otherwise outrank the attribute and the drag would appear to do
  nothing.

  The handles are an overlay that tracks the selected image, not a wrapper
  around it. That is deliberate: the caret's height is taken from the box beside
  it, so a bare `<img>` -- an inline replaced element -- gets a caret spanning
  the image, while a wrapper drops it to a text-height stub. Leaving the image
  node's own DOM untouched keeps the caret, the line box and the serialized
  value identical whether resizing is on or off.

- **Optional native color picker on the text-color and highlight dropdowns.**
  Both dropdowns offered a fixed swatch grid and nothing else, so any color
  outside the configured palette was unreachable from the toolbar. Setting
  `colorPicker: True` appends a native `<input type="color">` under both grids,
  seeded from the current color. Off by default, because the swatch grid alone
  is what keeps a document's colors to a house palette.

  The picker commits on `change` rather than `input`, so dragging through the
  OS color wheel produces one undo step instead of one per intermediate shade.
  Values in a notation the native control can't take (`rgb()`, a named color)
  leave it on black rather than showing a wrong color.

### Fixed

- **Server-rendered images keep their layout styling.** `render_doc` never read an
  image's stored `style`, so under JSON storage an image carrying
  `style="float: right; margin: 8px"` rendered with the float and margins
  silently dropped -- while the same document stored as HTML kept them. One
  document, two renderings, depending only on the storage format. The editor
  round-trips that attribute deliberately (the fidelity corpus depends on it),
  and this path now does too.

  The style is not passed through raw: it is split into declarations and each
  one filtered, keeping only layout properties (`float`, `display`,
  `vertical-align`, `margin`/`padding` and their per-side forms, `border`,
  `border-radius`, `width`, `height`) with every value still passing the
  existing conservative CSS allowlist -- so nothing carrying its own `;` or `:`
  survives, and `render_doc` output stays safe to mark safe. Where a style
  width or height meets a `width`/`height` attribute, the attribute wins, since
  a style declaration would otherwise outrank the size the editor writes.

- **Server-rendered images no longer carry an invalid CSS length.** `render_doc`
  emitted a resized image as `width="300" style="width: 300"`, and a bare number
  is not a CSS length, so every browser discarded that declaration -- the
  attribute had been doing the work alone. The style is now emitted only for
  values that carry a unit (`50%`, `300px`), which the attribute cannot express
  on its own. Resizing makes this path hot, which is what surfaced it.

## [0.8.0] — 2026-08-14

### Fixed

- **Enter inside a list now starts the next item under every `enterKey` mode.**
  With `enterKey` set to `"hardBreak"` or `"swap"`, the high-priority Enter
  binding applied inside list items too: pressing Enter in a bullet appended a
  `<br>` to the same `<li>` instead of creating the next one. There was no
  keyboard route to a second bullet — and none out of the list either, since the
  empty-item Enter that normally lifts out was swallowed the same way. The two
  handlers now decline the key inside a list item, which hands it to the list
  keymap that splits the item and lifts out of an empty one. `"swap"` also no
  longer nests a second `<p>` inside one bullet on Shift-Enter. The default
  `"paragraph"` mode was never affected.

  Documented as a rule rather than an accident: `enterKey` configures behaviour
  *outside* lists; inside a list item Enter starts the next item and Shift-Enter
  breaks the line.

### Added

- **`harness/`** — a no-build page (`make harness`) that mounts real editors the
  way the widget does and replays scripted key presses across all three
  `enterKey` modes, asserting the serialized HTML. The manual mirror of
  `js/test/enter-key.test.ts`.

### Security

- **`linkify-it` → 5.0.2 and `postcss` → 8.5.26** (both HIGH), plus
  **`pymdown-extensions` → 11.0.1** (MEDIUM). All three open advisories closed.

  **None of them reached consumers**, and the distinction is worth stating
  rather than implying. `linkify-it` arrives via `markdown-it` →
  `prosemirror-markdown` → `@tiptap/pm`, and **`markdown-it` is not in the
  shipped bundle at all** — the `linkify` strings in `tiptap.bundle.js` belong
  to `linkifyjs`, a different package. `postcss` is vite's, and
  `pymdown-extensions` is docs-only. The committed bundles are **byte-identical**
  after the upgrade, which is the evidence: had any of this been shipped, the
  rebuild would have changed them.

- **Tested against Django 6.1.** Django 6.1 removed
  `django.utils.cache.cc_delim_re`, which DRF 3.17.x imports at module level, so
  that pairing fails at `import rest_framework`.

## [0.7.0] — 2026-07-02

### Security

- **Fixed a `javascript:` scheme-allowlist bypass in the JSON-storage sanitizer.**
  `sanitize_doc` (and `render_doc` / the `tiptap_html` filter that build on it)
  detected a URL's scheme without stripping the ASCII whitespace and C0/DEL
  control characters a browser removes while resolving a URL. A stored `href` /
  image `src` such as `java\nscript:alert(1)`, `java\tscript:…`, or
  `\x01javascript:…` therefore slipped past the link/image protocol allowlist and
  executed on click. Whitespace and control characters are now removed before
  scheme detection, so these values are correctly dropped. Affects stored-JSON
  (`TipTapJSONField`) documents written outside the editor (API / import /
  hand-edit) since JSON storage was introduced in 0.2.0; HTML-mode storage and
  the editor-side JS path were unaffected.
- **The `TipTapJSONField` HTML mirror is now always re-derived from the sanitized
  `doc` on save**, never trusted from the caller. Previously a direct write of a
  `{doc, html}` envelope (API / import / hand-edit) kept a caller-supplied `html`
  verbatim when non-empty, so a benign `doc` could ship hostile markup through the
  rendered mirror. The mirror now reflects only the sanitized doc.

### Changed

- `TipTapModelAdminMixin` now also swaps the admin editor onto `TipTapJSONField`
  columns (in JSON storage mode), not just `TextField`s — so JSON-stored fields
  get the admin-tuned widget out of the box.

### Docs

- Corrected the "stores HTML, never JSON" claim in the README and docs to note
  the optional `TipTapJSONField` JSON storage, and updated the storage/security
  docs to describe the always-re-derived HTML mirror.

## [0.6.0] — 2026-07-01

### Added

- **Configurable text-color / highlight palettes.** Two new config keys —
  `textColors` and `highlightColors` (each a list of CSS colors) — override the
  swatches shown in the `color` (text) / `highlight` (background) toolbar
  dropdowns, per field or via `TIPTAP_DEFAULT_CONFIG`. Omit them to keep the
  built-in palettes (no change for existing consumers). Like the font lists,
  the swatches resolve per editor at render time; invalid values fail loudly via
  `validate_config`.

## [0.5.0] — 2026-07-01

### Added

- **Configurable font-family / font-size dropdowns.** Two new config keys —
  `fontFamilies` (a list of CSS font stacks) and `fontSizes` (a list of CSS
  lengths like `"16px"`) — override the presets shown in the `fontFamily` /
  `fontSize` toolbar dropdowns, per field or via `TIPTAP_DEFAULT_CONFIG`. Omit
  them to keep the built-in lists (no change for existing consumers). The lists
  resolve per editor at render time; invalid values (e.g. a string instead of a
  list of strings) fail loudly via `validate_config`.

## [0.4.0] — 2026-06-25

### Added

- **`manualMount` opt-out is now live.** Setting `manualMount: true` on a field (per widget
  or via `TIPTAP_DEFAULT_CONFIG`) makes the *automatic* triggers — the initial scan and the
  `MutationObserver` — skip it, so it never mounts before your renderers/extensions are
  registered. Mount it yourself afterwards with `DjangoTipTap.autoMount()` (which mounts every
  field, including `manualMount` ones) or `DjangoTipTap.init(el, config)`. The key was already
  accepted and serialized by the Python side; this wires it into the JS mount path.

### Fixed

- **htmx history (Back/Forward) restores a live editor.** With `hx-boost` / `hx-push-url` /
  `hx-history`, htmx caches a static snapshot of the page — capturing both the rendered shell
  and the hidden, already-bound textarea — and restores it on Back (firing
  `htmx:historyRestore`, not `afterSwap`). The restored field used to stay a frozen, dead shell
  because mount idempotency trusted the serialized `data-tiptap-bound` attribute. Idempotency
  now lives in the live editor map, so the restored field re-mounts a working editor and the
  dead snapshot shell is removed. Consumers can still set `hx-history="false"` to skip the
  snapshot entirely.
- **Morphing swaps no longer un-hide the raw textarea.** A morph (`hx-swap="morph"` /
  idiomorph) reconciles the live textarea's attributes back to the server markup, stripping
  `display:none` and `data-tiptap-bound` and exposing the raw field next to the editor. A
  narrow per-editor attribute observer now re-asserts the hidden state in place (no remount,
  no global attribute observation). Mark the editor region `hx-preserve` for pure-attribute
  morphs.

## [0.3.1] — 2026-06-24

### Changed

- **Framework-agnostic auto-mount.** Editors now mount and tear down via a single
  `MutationObserver` instead of a fixed set of framework events. A widget inserted
  into the DOM by htmx, Turbo, Unpoly, Livewire, Alpine, Django admin inlines, or
  any script mounts automatically, and removing it disposes its editor — with no
  per-framework wiring. ProseMirror's own DOM churn is ignored, so the observer
  stays cheap on a live page. `{% tiptap_media %}` / `{{ form.media }}` placement
  is unchanged.

### Fixed

- **Editor re-mounts cleanly after a destructive swap.** When a form was
  re-rendered via an `outerHTML` swap (e.g. returning validation errors), the
  server emits a fresh `<textarea>` with the same Django `id`, but the glue keyed
  liveness to its instances map and never tore the old editor down — so a bare,
  unstyled textarea appeared on top of an orphaned editor that only synced one
  way ([#25](https://github.com/Artui/django-tiptap-editor/issues/25)). Mounting
  is now keyed to the live DOM: a stale same-`id` instance whose node has left the
  document is destroyed and the new textarea is mounted in its place. A re-executed
  bundle (e.g. `{{ form.media }}` re-injected inside the swapped fragment) is now a
  no-op instead of clobbering the live glue module.
- **Image picker overlay no longer lingers after teardown.** The library image
  picker portals its overlay to `<body>` and registers a `document` key handler;
  if the editor was removed (e.g. a destructive DOM swap) while the picker was
  open, both were left orphaned over the page. They are now disposed when the
  editor is destroyed.
- **`DjangoTipTap.version` reports the real package version.** It was a hardcoded
  `0.0.0` placeholder; it is now injected from `version.py` at build time (`make
  release-bump` rebuilds the bundle, and CI's bundle diff-check keeps it in sync).

## [0.3.0] — 2026-06-22

### Added

- **Configurable Enter key.** A new `enterKey` config option controls Enter / Shift-Enter
  behaviour without writing JS: `"paragraph"` (default — Enter splits into a new paragraph,
  Shift-Enter inserts a line break), `"hardBreak"` (Enter inserts a `<br>`), or `"swap"`
  (exchange the two). Set it per field (`TipTapWidget(config={"enterKey": "hardBreak"})`) or
  project-wide via `TIPTAP_DEFAULT_CONFIG`. For arbitrary shortcuts, a new **keyboard
  shortcuts** recipe documents registering a high-priority keymap extension.

### Fixed

- **Image-picker overlay no longer trapped behind host modals.** The picker overlay is
  portaled to `<body>` and was fixed at `z-index: 1000`, below common modal stacks
  (Bootstrap 3/4/5 use 1050–1060), so it opened *behind* a host modal the editor was
  embedded in. It now defaults to `z-index: 2000` and is overridable without `!important`
  via the new `--tiptap-modal-z` token (set on `:root`/`html`/`body`, since the
  body-portaled overlay does not inherit from `.django-tiptap`). The in-editor bubble /
  floating / dropdown menus are unaffected — they render inside the editor shell, not on
  `<body>`, so they already stack correctly within a host modal.

## [0.2.0] — 2026-06-21

### Added

- **Theming tiers 2 & 3 — region & shell renderers.** `DjangoTipTap.ui.setRenderer(region, fn)`
  replaces a region — chrome (`"toolbar"` / `"statusbar"`) or a selection-anchored overlay
  (`"bubbleMenu"`, shown over a selection; `"floatingMenu"`, shown on an empty line) — while
  keeping the rest of the editor; `DjangoTipTap.ui.setShellRenderer(fn)` hands over the whole shell
  (the renderer must place the provided `ctx.content` host). Region renderers are **semi-stable**;
  the shell renderer is **experimental**. The bubble/floating menus use a lean built-in positioner
  (no `tippy.js`).
- **Optional JSON storage.** `TipTapJSONField` (a `JSONField`) stores the canonical ProseMirror
  document plus an editor-derived HTML mirror as a `{doc, html}` envelope; its value is a
  `TipTapValue` (`.doc` / `.html`). Render `{{ obj.body }}` server-side with no `|safe` needed.
  Opt in per field, or globally via `TIPTAP_STORAGE_FORMAT="json"` / `TipTapWidget(storage="json")`.
  HTML stays the default. The stored document's link/image protocols are allowlisted in pure
  Python on every save (no new dependency).
- **JSON converters + migration.** `DjangoTipTap.renderHTML(doc)`, `htmlToJSON(html)`, and
  `htmlToStored(html)` convert between HTML and ProseMirror JSON using the bundled schema (no Node,
  no new dependency). In JSON mode the editor falls back to the stored HTML mirror when the `doc`
  is empty, enabling a pure-Python "seed the mirror, convert on first edit" migration. A
  **migrate-into-`TipTapJSONField`** guide (lazy + eager paths) is included.
- **Server-side JSON rendering (Python).** `render_doc(doc)` renders a ProseMirror document to
  safe HTML in pure Python (no Node) — protocol-allowlisted, HTML-escaped, with CSS validation —
  for zero-JS display of programmatically-authored JSON. `TipTapJSONField` uses it to fill a
  missing mirror on save; a `{{ value|tiptap_html }}` template filter is also provided.

## [0.1.0] — 2026-06-20

### Added

- **Django integration**: `TipTapWidget`, `AdminTipTapWidget`,
  `TipTapModelAdminMixin`, and `TipTapFormField`. Stores HTML (render with
  `|safe`); the ProseMirror schema sanitizes on parse (scripts/unknown nodes
  dropped, link/image protocol allowlists).
- **Editor**: full toolbar — formatting, font size/family, text colour,
  highlight, headings, lists, alignment, links, images, tables, and a raw-HTML
  source view — plus a button registry (`ui.registerButton`) and design-token
  theming (`--tiptap-*` / `ui.setTokens`).
- **Images & content**: upload (toolbar/paste/drop, CSRF, protocol-validated)
  with the `{file} → {location}` contract, a library picker, merge tags, an
  `onChange` callback (explicit init / Path B), and `BaseImageUploadView` /
  `ImageUploadError` helpers.
- **Extensibility & i18n**: `registerExtension` (+ `TIPTAP_EXTRA_EXTENSIONS`),
  en/sv locales with `registerLocale`, and re-exported TipTap primitives for
  no-build authoring.
- **Asset modes**: a committed, self-contained bundle (default, node-free) and a
  glue-only ESM build for bring-your-own-TipTap via import maps, with a default
  CDN import map and a startup version-skew check.
- **Settings**: `TIPTAP_DEFAULT_CONFIG`, `TIPTAP_ASSET_MODE`,
  `TIPTAP_IMPORT_MAP`, `TIPTAP_EXTRA_EXTENSIONS`; `{% tiptap_media %}` and
  `{% tiptap_config %}` template tags.
- **Quality**: a TinyMCE-corpus round-trip fidelity test, 100% line+branch
  Python coverage, and full documentation.

[Unreleased]: https://github.com/Artui/django-tiptap-editor/compare/v0.20.0...HEAD
[0.20.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.19.1...v0.20.0
[0.19.1]: https://github.com/Artui/django-tiptap-editor/compare/v0.19.0...v0.19.1
[0.19.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.18.0...v0.19.0
[0.18.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.17.1...v0.18.0
[0.17.1]: https://github.com/Artui/django-tiptap-editor/compare/v0.17.0...v0.17.1
[0.17.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.16.1...v0.17.0
[0.16.1]: https://github.com/Artui/django-tiptap-editor/compare/v0.16.0...v0.16.1
[0.16.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.15.0...v0.16.0
[0.15.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.14.0...v0.15.0
[0.14.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.13.0...v0.14.0
[0.13.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.11.1...v0.12.0
[0.11.1]: https://github.com/Artui/django-tiptap-editor/compare/v0.11.0...v0.11.1
[0.11.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.10.1...v0.11.0
[0.10.1]: https://github.com/Artui/django-tiptap-editor/compare/v0.10.0...v0.10.1
[0.10.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/Artui/django-tiptap-editor/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Artui/django-tiptap-editor/compare/v0.0.0...v0.1.0
