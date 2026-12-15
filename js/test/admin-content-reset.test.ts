// The Django admin styles bare elements in its forms at up to one class and
// three elements, which beat the browser defaults inside the editor. jsdom does
// not resolve revert or :where(), so this reads the declared rules.
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

import { describe, expect, it } from "vitest";

const STYLES = readFileSync(
  join(dirname(fileURLToPath(import.meta.url)), "../src/styles.css"),
  "utf8",
);
const SCOPE = ":where(body[data-admin-utc-offset]) .django-tiptap .ProseMirror :where(";

function declared(element: string, property: string): string[] {
  const rules = [...STYLES.replace(/\/\*[\s\S]*?\*\//g, "").matchAll(/([^{}]+)\{([^{}]*)\}/g)];
  return rules
    .map(([, selector, body]) => [selector.trim(), body] as const)
    .filter(([selector]) => selector.startsWith(SCOPE) && selector.endsWith(")"))
    .filter(([selector]) =>
      selector.slice(SCOPE.length, -1).split(",").some((part) => part.trim() === element),
    )
    .flatMap(([, body]) => body.split(";"))
    .map((line) => line.split(":").map((part) => part.trim()))
    .filter(([name]) => name === property)
    .map(([, value]) => value);
}

describe("content on a Django admin page", () => {
  it.each(["h1", "h2", "h3", "h4", "h5", "h6"])("draws %s as a plain heading", (heading) => {
    for (const property of ["background", "color", "font-size", "font-weight", "padding"]) {
      expect(declared(heading, property)).toEqual(["revert"]);
    }
  });

  it.each(["ul", "ol"])("does not indent %s past the label column", (list) => {
    expect(declared(list, "margin")).toEqual(["revert"]);
    expect(declared(list, "padding")).toEqual(["revert"]);
  });

  it("gives a list item its list's marker, so an authored type survives", () => {
    expect(declared("li", "list-style")).toEqual(["inherit"]);
  });

  it("comes before the content rules of the same weight, which must win", () => {
    const spacing = STYLES.indexOf(".django-tiptap .ProseMirror > * + * {");
    expect(STYLES.lastIndexOf(SCOPE)).toBeGreaterThan(-1);
    expect(STYLES.lastIndexOf(SCOPE)).toBeLessThan(spacing);
  });
});
