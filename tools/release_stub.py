#!/usr/bin/env python3
"""KURONAMI EMC for Eternal Starlight - release template (do not run for upload here).

Real publishing goes through `kuronami-mods/tools/release.py` with the
release packet in `_docs/STORE_BODY_EN.md` / `_docs/STORE_SUMMARY_EN.txt`.
This file only records the shape (targets, deps, store text paths) so the
packet can be built later. Run with --check to validate the shape.

    python3 tools/release_stub.py --check
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MOD_SLUG = "eternal-starlight"
MOD_VERSION = "0.1.0"

CELLS = [
    {
        "loader": "neoforge",
        "mc": "1.21.1",
        "jar": "build/libs/emc-for-eternal-starlight-0.1.0+neoforge-1.21.1.jar",
        "display_name": "EMC for Eternal Starlight",
        "projecte_dep": "[1.1.0,)",
        "eternal_starlight_dep": "[0.9.1,)",
    },
]

STORE_BODY = ROOT / "_docs" / "STORE_BODY_EN.md"
STORE_SUMMARY = ROOT / "_docs" / "STORE_SUMMARY_EN.txt"


def check() -> int:
    errs = []
    for c in CELLS:
        jar = ROOT / c["jar"]
        if not jar.is_file():
            errs.append(f"missing jar {c['jar']}")
    for p in (STORE_BODY, STORE_SUMMARY):
        if not p.is_file():
            errs.append(f"missing {p.relative_to(ROOT)}")
    if errs:
        print("missing:", "\n".join(errs))
        return 1
    print("release shape ok (template only; no upload performed)")
    return 0


if __name__ == "__main__":
    sys.exit(check())
