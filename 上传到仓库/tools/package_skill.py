"""Build the distributable ZIP-formatted skill, or verify it against the source tree."""
import argparse
import json
import subprocess
import sys
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SKILL = BASE / "skills" / "model-character"
OUT = BASE / "downloads" / "model-character-v6.skill"


def sources():
    files = [SKILL / "SKILL.md", SKILL / "LICENSE.md", SKILL / "agents/openai.yaml",
             *sorted((SKILL / "references").glob("*.md")),
             *sorted((SKILL / "scripts").glob("*.py"))]
    if any(not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(SKILL.resolve()) for p in files):
        raise ValueError("Missing or unsafe source")
    data = {p.relative_to(SKILL.parent).as_posix(): p.read_bytes().replace(b"\r\n", b"\n") for p in files}
    license_file = BASE / "LICENSE.md"
    if license_file.is_symlink() or not license_file.is_file():
        raise ValueError("Missing or unsafe root LICENSE.md")
    notice = license_file.read_bytes().replace(b"\r\n", b"\n")
    if not notice.strip() or notice != data["model-character/LICENSE.md"]:
        raise ValueError("Root and bundled LICENSE.md must match and be nonempty")
    return data


def package(data):
    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w") as z:
        for name, raw in sorted(data.items()):
            info = zipfile.ZipInfo(name, (2026, 12, 20, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, raw, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def verify(data):
    with zipfile.ZipFile(OUT) as z:
        if z.testzip() or len(z.namelist()) != len(data) or set(z.namelist()) != set(data):
            raise ValueError("Archive layout error")
        for name, raw in data.items():
            if z.read(name) != raw:
                raise ValueError("Stale archive entry: " + name)
    for name, expected in (("views-ok", 0), ("views-conflict", 1), ("views-incomplete", 2)):
        f = BASE / "examples" / (name + ".json")
        json.loads(f.read_text(encoding="utf-8"))
        p = subprocess.run([sys.executable, "-B", "-X", "utf8", str(SKILL / "scripts/check_turnaround.py"), str(f)])
        if p.returncode != expected:
            raise ValueError("Unexpected exit code: " + name)
    print(f"PASS: {len(data)} files, 3 example exit codes (0/1/2).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Replace the bundled .skill with the current source before checking")
    opts = parser.parse_args()
    data = sources()
    if opts.build:
        package(data)
    verify(data)
