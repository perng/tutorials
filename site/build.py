"""Build the public index and PDFs from the local tutorial folders."""

import argparse
import json
import os
import re
import subprocess
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile

HERE = Path(__file__).resolve().parent
SITE = "https://ai.perng.com/tutorials/"
DOCUMENT = re.compile(r"([a-z0-9]+(?:-[a-z0-9]+)*)/\1\.pdf")


def pdf_info(data):
    if not data.startswith(b"%PDF-"):
        raise ValueError("Expected a PDF")
    result = subprocess.run(
        ["pdfinfo", "-enc", "UTF-8", "-"], input=data, stdout=subprocess.PIPE,
        env={**os.environ, "LC_ALL": "C"}, timeout=30, check=True,
    )
    fields = {}
    for line in result.stdout.decode().splitlines():
        key, _, value = line.partition(":")
        fields[key] = value.strip()
    pages = int(fields["Pages"])
    if pages < 1:
        raise ValueError("Expected at least one page")
    return fields.get("Title"), fields.get("Subject"), pages


def render(documents, catalog):
    if not documents:
        raise ValueError("Refusing to publish an empty collection")
    template = (HERE / "index.template.html").read_text(encoding="utf-8")
    entries = []
    # Keep the curated order and include unlisted tutorials without requiring edits.
    for slug in list(catalog) + sorted(documents.keys() - catalog.keys()):
        if slug not in documents:
            continue
        title, subject, pages = pdf_info(documents[slug])
        item = catalog.get(slug, {})
        title = escape(item.get("title") or title or slug.replace("-", " ").title())
        description = escape(item.get("description") or subject or "")
        blurb = f"<p>{description}</p>" if description else ""
        art = slug if f'id="art-{slug}"' in template else "book"
        extent = f"{pages} page" + ("s" if pages != 1 else "")
        if item.get("lessons"):
            extent = f'{int(item["lessons"])} lessons <span>·</span> {extent}'
        entries.append(f'''    <li>
      <a class="tutorial" href="{slug}.pdf">
        <svg class="cover {art}" viewBox="0 0 112 132" aria-hidden="true">
          <use href="#art-{art}"/>
        </svg>
        <div class="summary">
          <h2>{title}</h2>
          {blurb}
          <span class="meta">{extent}</span>
        </div>
        <span class="read">Read PDF <svg viewBox="0 0 24 24" aria-hidden="true"><use href="#arrow"/></svg></span>
      </a>
    </li>''')
    return template.replace("<!-- entries -->", "\n".join(entries)).encode()


def put(path, data):
    """Replace a single file atomically and preserve unrelated files."""
    if path.is_symlink():
        raise ValueError(f"Refusing to overwrite link {path}")
    if path.exists() and path.read_bytes() == data:
        return
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp.write(data)
    Path(temp.name).chmod(0o644)
    os.replace(temp.name, path)


def publish(destination, documents, catalog):
    # Validate the whole collection before writing. Publish the links last.
    index = render(documents, catalog)
    destination.mkdir(parents=True, exist_ok=True)
    for slug, data in documents.items():
        put(destination / f"{slug}.pdf", data)
    put(destination / "index.html", index)


def stage(root, destination):
    if destination.exists() and any(destination.iterdir()):
        raise ValueError("Please stage the upload in an empty directory")
    documents = {}
    for path in root.glob("*/*.pdf"):
        match = DOCUMENT.fullmatch(path.relative_to(root).as_posix())
        if match and not path.is_symlink() and not path.parent.is_symlink():
            documents[match[1]] = path.read_bytes()
    catalog = json.loads((root / "site/catalog.json").read_text(encoding="utf-8"))
    publish(destination, documents, catalog)
    put(destination / "site.txt", (SITE + "\n").encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    stage(HERE.parent, parser.parse_args().destination)
