#!/usr/bin/env python3
"""Compila la guida in un unico file HTML."""

import argparse
import hashlib
import json
from pathlib import Path

from catalog import load_catalog

ROOT = Path(__file__).resolve().parent


def find_reference():
    for path in (
        ROOT.parent / "docs/nexus-commands.md",
        ROOT / "reference/nexus-commands.md",
    ):
        if path.is_file():
            return path
    raise FileNotFoundError("Manca la reference docs/nexus-commands.md")


def git_blob(data):
    return hashlib.sha1(
        b"blob " + str(len(data)).encode() + b"\0" + data, usedforsecurity=False
    ).hexdigest()


def build_document(reference_path=None):
    metadata = json.loads((ROOT / "reference.json").read_text(encoding="utf-8"))
    reference_path = reference_path or find_reference()
    reference = reference_path.read_bytes().replace(b"\r\n", b"\n")
    if git_blob(reference) != metadata["blob"]:
        raise ValueError(
            "La reference non corrisponde alla revisione in reference.json"
        )
    source = reference.decode("utf-8")
    payload = load_catalog(source, metadata["commit"])
    payload.update(
        commit=metadata["commit"],
        version=metadata["version"],
        source=source,
        flowHtml=(ROOT / "src/flow-map.html").read_text(encoding="utf-8"),
    )
    styles = (ROOT / "src/guide.css").read_text(encoding="utf-8")
    scripts = '"use strict";\n' + "\n".join(
        (ROOT / name).read_text(encoding="utf-8")
        for name in ("src/flows.js", "src/command.js", "src/guide.js")
    )
    data = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", r"<\/")
    document = (ROOT / "src/template.html").read_text(encoding="utf-8")
    for marker, value in (
        ("/* GUIDE_STYLES */", styles),
        ('"__GUIDE_DATA__"', data),
        ("// GUIDE_SCRIPTS", scripts),
    ):
        if document.count(marker) != 1:
            raise ValueError("Segnaposto mancante o duplicato: " + marker)
        document = document.replace(marker, value)
    return document, payload


def main():
    parser = argparse.ArgumentParser(description="Compila la guida offline Nexus.")
    parser.add_argument("--output", type=Path, default=ROOT / "index.html")
    args = parser.parse_args()
    document, payload = build_document()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(document, encoding="utf-8")
    print(
        f"{args.output.name}: {len(payload['commands'])} comandi, "
        f"{sum(len(command['variants']) for command in payload['commands'])} varianti"
    )


if __name__ == "__main__":
    main()
