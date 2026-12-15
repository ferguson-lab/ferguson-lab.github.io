#!/usr/bin/env python3
"""Check internal links, fragment anchors, and iframe sources in the static site.

Usage:
    python3 tools/check_links.py [site-root]

Exits non-zero when a local link/asset/iframe/anchor is broken.
External http(s) links are listed but not fetched. 404.html is checked separately
because its links are intentionally root-relative for GitHub Pages error serving.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for attr in ("href", "src"):
            value = attrs.get(attr)
            if value:
                self.links.append((tag, attr, value))


def parse(path):
    p = Parser()
    p.feed(path.read_text(encoding="utf-8", errors="replace"))
    return p


def main():
    errors = []
    external = []
    html_files = sorted(
        f for f in ROOT.rglob("*.html")
        if not any(part.startswith("_") or part == ".git" for part in f.relative_to(ROOT).parts)
    )
    parsed = {}
    for f in html_files:
        parsed[f] = parse(f)

    for f in html_files:
        rel = f.relative_to(ROOT)
        p = parsed[f]
        for tag, attr, value in p.links:
            if value.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue
            parts = urlsplit(value)
            if parts.scheme in ("http", "https"):
                if rel.name == "404.html":
                    continue
                external.append((str(rel), value))
                continue
            if rel.name == "404.html":
                # Root-relative links are deliberately not resolved offline.
                continue
            target_url = unquote(parts.path)
            if not target_url:
                target = f
            elif target_url.startswith("/"):
                errors.append(f"{rel}: root-relative link '{value}' breaks subpath previews")
                continue
            else:
                target = (f.parent / target_url).resolve()
                if target.is_dir():
                    target = target / "index.html"
            if not target.exists():
                errors.append(f"{rel}: missing target for {tag}[{attr}]='{value}' -> {target}")
                continue
            if parts.fragment:
                if target.suffix != ".html":
                    errors.append(f"{rel}: fragment on non-HTML target '{value}'")
                elif target in parsed:
                    if parts.fragment not in parsed[target].ids:
                        # Iframes point at demos outside our parsed set.
                        errors.append(f"{rel}: missing anchor '#{parts.fragment}' in {target.relative_to(ROOT)}")
                elif target.suffix == ".html":
                    ids = parse(target).ids
                    if parts.fragment not in ids:
                        errors.append(f"{rel}: missing anchor '#{parts.fragment}' in {target.relative_to(ROOT)}")

    print(f"HTML pages checked: {len(html_files)}")
    print(f"External links (not fetched): {len(external)}")
    for src, url in external:
        print(f"  external: {src} -> {url}")
    if errors:
        print(f"\nBROKEN ({len(errors)}):")
        for e in errors:
            print("  -", e)
        return 1
    print("All local links, assets, iframe sources, and fragment anchors resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
