"""Standalone public SHA-256 manifest verifier (standard library only).

This is an independently written release-integrity utility, not SKYNET cognitive
or protected P1 source code. No runtime integration is implied.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys

_LINE = re.compile(r"^([0-9a-fA-F]{64})  ([^\r\n]+)$")


class ManifestError(ValueError):
    """Manifest has an invalid or unsafe entry."""


def _valid_relative_name(name: str) -> Path:
    p = PurePosixPath(name)
    if (not name or "\\" in name or name.startswith("/") or
            any(seg in ("", ".", "..") for seg in name.split("/")) or
            p.is_absolute()):
        raise ManifestError(f"unsafe manifest path: {name!r}")
    return Path(*p.parts)


def verify(root: Path, manifest: Path) -> tuple[bool, list[str]]:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ManifestError("root must be a directory")
    if manifest.is_symlink() or not manifest.is_file():
        raise ManifestError("manifest must be a regular file")
    lines = manifest.read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ManifestError("manifest is empty")
    errors: list[str] = []
    seen: set[str] = set()
    for index, line in enumerate(lines, 1):
        match = _LINE.fullmatch(line)
        if match is None:
            raise ManifestError(f"invalid manifest syntax at line {index}")
        expected, name = match.groups()
        relative = _valid_relative_name(name)
        if name in seen:
            raise ManifestError(f"duplicate manifest path: {name}")
        seen.add(name)
        current = root
        for part in relative.parts:
            current = current / part
            if current.is_symlink():
                raise ManifestError(f"symlink path refused: {name}")
        try:
            info = current.stat()
        except FileNotFoundError:
            errors.append(f"MISSING {name}")
            continue
        if not stat.S_ISREG(info.st_mode):
            errors.append(f"NOT_REGULAR {name}")
            continue
        sha = hashlib.sha256()
        with current.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                sha.update(chunk)
        if sha.hexdigest() != expected.lower():
            errors.append(f"MISMATCH {name}")
    return not errors, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify trusted SHA-256 manifest entries")
    parser.add_argument("root", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args(argv)
    try:
        success, errors = verify(args.root, args.manifest)
    except (ManifestError, OSError, UnicodeError) as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 2
    for error in errors:
        print(error, file=sys.stderr)
    print("PASS" if success else "FAIL")
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
