"""Preview or explicitly apply RTK project hooks; never global."""
import argparse
import shutil
import subprocess
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("enable", "disable"))
    parser.add_argument("--target", required=True, type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    target = args.target.resolve()
    root = Path(__file__).resolve().parents[1]
    if not target.is_dir() or target == root or not (target / ".git").exists():
        parser.error("Choose an existing Git project root other than the library")
    rtk = shutil.which("rtk")
    if not rtk:
        parser.error("RTK is not installed or not on PATH. See docs/token-optimization.md")
    if Path(rtk).suffix.lower() in (".bat", ".cmd"):
        parser.error("Use a native RTK executable rather than a shell wrapper")
    command = [rtk, "init", "--codex"]
    if args.action == "disable":
        command.append("--uninstall")
    if not args.apply:
        command.append("--dry-run")
    print("Working directory:", target, flush=True)
    print("Command:", subprocess.list2cmdline(command), flush=True)
    return subprocess.run(command, cwd=target, check=False).returncode

if __name__ == "__main__":
    raise SystemExit(main())
