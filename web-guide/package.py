#!/usr/bin/env python3
"""Crea il pacchetto della guida con sorgenti e reference."""

import argparse
import stat
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from build import ROOT, find_reference

FILES = (
    "README.md",
    "index.html",
    "build.py",
    "catalog.py",
    "content.py",
    "package.py",
    "reference.json",
    "serve.py",
    "avvia_macos.command",
    "avvia_windows.bat",
    "avvia_linux.sh",
    "avvia_lan.command",
    "avvia_lan.bat",
)


def package(output):
    if not (ROOT / "index.html").is_file():
        raise FileNotFoundError("Esegui prima python3 build.py")
    files = [(ROOT / name, name) for name in FILES]
    for directory in ("src", "tests"):
        files.extend(
            (path, path.relative_to(ROOT).as_posix())
            for path in sorted((ROOT / directory).glob("*"))
            if path.is_file()
        )
    files.append((find_reference(), "reference/nexus-commands.md"))
    license_path = ROOT.parent / "LICENSE"
    if license_path.is_file():
        files.append((license_path, "LICENSE"))
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path, name in sorted(files, key=lambda item: item[1]):
            entry = ZipInfo("web-guide/" + name, date_time=(1980, 1, 1, 0, 0, 0))
            mode = 0o755 if path.suffix in (".command", ".sh") else 0o644
            entry.external_attr = (stat.S_IFREG | mode) << 16
            entry.compress_type = ZIP_DEFLATED
            content = path.read_bytes().replace(b"\r\n", b"\n")
            if path.suffix == ".bat":
                content = content.replace(b"\n", b"\r\n")
            archive.writestr(entry, content)
    return output


def main():
    parser = argparse.ArgumentParser(description="Crea lo ZIP della guida Nexus.")
    parser.add_argument(
        "--output", type=Path, default=ROOT / "dist/nexus-web-guide.zip"
    )
    args = parser.parse_args()
    output = package(args.output)
    print(f"{output.name}: {output.stat().st_size} byte")


if __name__ == "__main__":
    main()
