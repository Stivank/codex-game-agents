"""Copy a selected creative pack to an existing project. Dry run by default."""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKS = json.loads((ROOT / "packs.json").read_text(encoding="utf-8"))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--pack", choices=PACKS)
    parser.add_argument("--target", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if args.list:
        for name, pack in PACKS.items():
            print(f"{name}: {len(pack['skills'])} skills, {len(pack['agents'])} agents")
        return
    if not args.pack or args.target is None:
        parser.error("--pack and --target are required unless --list is used")
    target = args.target.resolve()
    if not target.is_dir() or target == ROOT:
        parser.error("Choose an existing project directory other than the toolkit")
    pack = PACKS[args.pack]
    paths = [Path(".agents/skills") / name for name in pack["skills"]]
    paths += [Path(".codex/agents") / (name + ".toml") for name in pack["agents"]]
    for rel in paths:
        src = ROOT / rel
        if not src.exists() or (src.is_dir() and not (src / "SKILL.md").is_file()):
            parser.error(f"Missing source: {rel}")
        if not (target / rel).resolve().is_relative_to(target):
            parser.error(f"Destination escapes project: {rel}")
    for rel in paths:
        src, dst = ROOT / rel, target / rel
        if dst.exists() or dst.is_symlink():
            print(f"SKIP existing: {dst}")
            continue
        print(f"{'COPY' if args.apply else 'WOULD COPY'}: {dst}")
        if args.apply:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_dir():
                shutil.copytree(src, dst)
            else:
                # exclusive creation prevents replacing a file created concurrently
                with src.open("rb") as source, dst.open("xb") as dest:
                    shutil.copyfileobj(source, dest)
    if not args.apply:
        print("Dry run only. Add --apply to copy.")
if __name__ == "__main__":
    main()
