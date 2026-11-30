"""Build dist/pc-hardware-advisor.plugin (a zip of the plugin) without dev-only files."""
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXCLUDED_DIRS = {".git", ".github", "tests", "research", "scripts", "dist", "graphify-out", ".claude", ".codex-plugin", ".agents"}
EXCLUDED_FILES = {"DECISIONS.md", "ORCHESTRATION.md", "REPORT.md", "AUDIT.md", "CLAUDE.md", ".gitignore", "requirements-dev.txt"}
REQUIRED = [".claude-plugin/plugin.json", "README.md", "LICENSE", "CONNECTORS.md", "agents/price-scout.md",
            "skills/model-build/assets/build-viewer.html", "skills/model-build/scripts/render_build.py"]


def included(rel: Path) -> bool:
    return rel.parts[0] not in EXCLUDED_DIRS and rel.name not in EXCLUDED_FILES


def tracked() -> list[Path]:
    """Files known to git: a local file it does not track (tool cache, .env) must never reach the package."""
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, stdout=subprocess.PIPE, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        sys.exit(f"The package is built from the files git tracks: run this in a git clone, with git installed ({e}).")
    return [Path(name) for name in out.decode("utf-8").split("\0") if name]


def build() -> Path:
    name = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["name"]
    out = ROOT / "dist" / f"{name}.plugin"
    out.parent.mkdir(exist_ok=True)
    files = sorted(ROOT / rel for rel in tracked() if included(rel) and (ROOT / rel).is_file())
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(ROOT).as_posix())
    # Self-check: required files present, nothing dev-only leaked.
    names = set(zipfile.ZipFile(out).namelist())
    missing = [r for r in REQUIRED if r not in names]
    leaked = [n for n in names if not included(Path(n))]
    hidden = [n for n in names if any(part.startswith(".") for part in n.split("/")) and not n.startswith(".claude-plugin/")]
    skills = [n for n in names if n.startswith("skills/") and n.endswith("/SKILL.md")]
    assert not missing, f"missing: {missing}"
    assert not leaked, f"dev-only files leaked: {leaked}"
    assert not hidden, f"hidden files in the package: {hidden}"
    assert len(skills) == 9, f"expected 9 skills, got {skills}"
    print(f"{out} : {len(names)} files, {out.stat().st_size} bytes")
    return out


if __name__ == "__main__":
    sys.exit(0 if build() else 1)
