"""Refresh the live directory using only public data from perng/tutorials main."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

from build import DOCUMENT, HERE, publish, put

API = "https://api.github.com/repos/perng/tutorials/git/"


def fetch(resource):
    req = Request(API + resource, headers={
        "User-Agent": "perng-tutorials-publisher",
        "Accept": "application/vnd.github.raw+json",
    })
    with urlopen(req, timeout=40) as response:
        return response.read()


def object_id(data):
    # Compare against Git's blob identifiers to avoid downloading unchanged PDFs.
    return hashlib.sha1(b"blob %d\0" % len(data) + data, usedforsecurity=False).hexdigest()


def blob(sha, local=None):
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Invalid Git object ID")
    if local and local.is_file() and not local.is_symlink():
        data = local.read_bytes()
        if object_id(data) == sha:
            return data
    data = fetch("blobs/" + sha)
    if object_id(data) != sha:
        raise ValueError("Unexpected blob contents")
    return data


def refresh(destination):
    tree = json.loads(fetch("trees/main?recursive=1"))
    if tree.get("truncated", True):
        raise ValueError("Incomplete repository listing")
    files = {f["path"]: f["sha"] for f in tree["tree"]
             if f["type"] == "blob" and f["mode"] in ("100644", "100755")}
    docs = {m[1]: sha for path, sha in files.items() if (m := DOCUMENT.fullmatch(path))}
    # Save no state in the public directory. A failed run is retried next time.
    state = HERE / "published.json"
    revision = {"documents": docs, "catalog": files.get("site/catalog.json"),
                "renderer": [object_id((HERE / name).read_bytes())
                             for name in ("build.py", "index.template.html")]}
    if (state.exists() and json.loads(state.read_text()) == revision
            and (destination / "index.html").is_file()
            and all((destination / (key + ".pdf")).is_file() for key in docs)):
        return
    catalog = json.loads(blob(revision["catalog"])) if revision["catalog"] else {}
    documents = {slug: blob(sha, destination / f"{slug}.pdf") for slug, sha in docs.items()}
    publish(destination, documents, catalog)
    put(state, json.dumps(revision, sort_keys=True).encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    refresh(parser.parse_args().destination)
