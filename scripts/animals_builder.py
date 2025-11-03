#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

# Single authoritative data pipeline script per requirements.

GROUPS = ["mammals", "fish", "amphibians", "reptiles", "birds"]


@dataclass
class AnimalItem:
    id: str
    group: str
    commonName: str
    scientificName: str
    size: str
    lifeExpectancy: str
    habitat: str
    funFact: str
    image: str  # path under /public/animals/<group>/...
    source: str


def read_seeds(seeds_dir: Path) -> Dict[str, List[str]]:
    seeds: Dict[str, List[str]] = {}
    for group in GROUPS:
        path = seeds_dir / f"{group}.txt"
        if path.exists():
            names = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.strip().startswith("#")]
            seeds[group] = names
        else:
            seeds[group] = []
    return seeds


def slugify_scientific(name: str) -> str:
    return re.sub(r"[^a-z0-9-]", "-", name.lower().replace(" ", "-")).strip("-")


def ensure_dirs(base_public: Path) -> None:
    for group in GROUPS:
        (base_public / group).mkdir(parents=True, exist_ok=True)


def is_specific(value: str) -> bool:
    if not value:
        return False
    lowered = value.strip().lower()
    generic = {"unknown", "varies", "varied", "various", "n/a", "none"}
    return lowered not in generic and len(value.strip()) >= 3


def validate_items(items: List[AnimalItem]) -> None:
    seen_ids = set()
    seen_scientific = set()
    seen_images = set()
    for it in items:
        assert it.group in GROUPS, f"Invalid group: {it.group}"
        assert is_specific(it.size), f"Invalid size for {it.scientificName}"
        assert is_specific(it.lifeExpectancy), f"Invalid lifeExpectancy for {it.scientificName}"
        assert is_specific(it.habitat), f"Invalid habitat for {it.scientificName}"
        assert is_specific(it.funFact), f"Invalid funFact for {it.scientificName}"
        assert it.image.startswith("/animals/"), f"Image must be under /animals: {it.image}"
        if it.id in seen_ids or it.scientificName in seen_scientific or it.image in seen_images:
            raise AssertionError(f"Duplicate detected around {it.id}")
        seen_ids.add(it.id)
        seen_scientific.add(it.scientificName)
        seen_images.add(it.image)


def build_dataset(seeds_dir: Path, public_animals: Path) -> Dict:
    # NOTE: Stub implementation with seeds only; Britannica extraction to be added by B-2.
    ensure_dirs(public_animals)
    seeds = read_seeds(seeds_dir)
    items: List[AnimalItem] = []
    for group, names in seeds.items():
        for sci in names:
            slug = slugify_scientific(sci)
            item = AnimalItem(
                id=f"{group}:{slug}",
                group=group,
                commonName=sci,  # placeholder; replace with scraped common name
                scientificName=sci,
                size="",
                lifeExpectancy="",
                habitat="",
                funFact="",
                image=f"/animals/{group}/{slug}.jpg",
                source="",
            )
            items.append(item)
    # Filter out incomplete placeholders for now; the scraper will fill details.
    items = [it for it in items if is_specific(it.scientificName)]
    validate_items(items)  # Will fail until real fields are filled; keep for pipeline integrity.
    return {
        "version": 1,
        "groups": GROUPS,
        "items": [it.__dict__ for it in items],
    }


def save_json(data: Dict, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Build animals dataset from Britannica (single script)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build", help="Build dataset and download images")
    p_build.add_argument("--seeds", default=str(Path("scripts/seeds")), help="Directory with <group>.txt seeds")
    p_build.add_argument("--out", default=str(Path("data/animals.json")), help="Output JSON path")
    p_build.add_argument("--public", default=str(Path("public/animals")), help="Public animals images base dir")

    args = parser.parse_args(argv)
    if args.command == "build":
        seeds_dir = Path(args.seeds)
        public_dir = Path(args.public)
        out_path = Path(args.out)
        data = build_dataset(seeds_dir, public_dir)
        save_json(data, out_path)
        print(f"Wrote {out_path}")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())


