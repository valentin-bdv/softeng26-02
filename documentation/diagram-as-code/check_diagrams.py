#!/usr/bin/env python3
"""Check the diagrams and the SRS before a submission (issue #5).

Usage (from the repository root):
    python3 documentation/diagram-as-code/check_diagrams.py            # check only
    python3 documentation/diagram-as-code/check_diagrams.py --render   # also regenerate the .svg files

Checks:
  1. every expected diagram exists in both layered/ and mvc/ (22 files for Submission 1)
  2. no .puml file breaks the naming rule softeng26-02-[diagram_id].puml
  3. every diagram starts with "@startuml softeng26-02-[diagram_id]" and includes ../style.puml
  4. every diagram renders without a PlantUML error (needs the `plantuml` command)
  5. every diagram has a rendered .svg next to it
  6. the SRS has no "To be written" placeholder left and every link to a diagram resolves

Exit code: 0 if everything passes, 1 otherwise.
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

PREFIX = "softeng26-02-"
ARCHITECTURES = ("layered", "mvc")

# Diagrams due for Submission 1 (30/11/2026). Add "class", "api", "component", "deployment" later.
EXPECTED_IDS = [
    *(f"uc0{n}-activity" for n in range(1, 8)),
    "uc02-state",
    "state-custom-index",
    "state-import-job",
    "data-conceptual",
]

DIAGRAM_DIR = Path(__file__).resolve().parent
REPO_ROOT = DIAGRAM_DIR.parents[1]
SRS = REPO_ROOT / "documentation" / "requirements" / "srs-softeng26-02.md"
NAME_PATTERN = re.compile(rf"^{re.escape(PREFIX)}[a-z0-9]+(-[a-z0-9]+)*\.puml$")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []

    def section(self, title: str) -> None:
        print(f"\n== {title}")

    def ok(self, message: str) -> None:
        print(f"  OK    {message}")

    def fail(self, message: str) -> None:
        print(f"  FAIL  {message}")
        self.errors.append(message)


def check_presence(report: Report) -> None:
    report.section(f"1. Expected diagrams ({len(EXPECTED_IDS) * len(ARCHITECTURES)} files)")
    for diagram_id in EXPECTED_IDS:
        missing = [a for a in ARCHITECTURES if not (DIAGRAM_DIR / a / f"{PREFIX}{diagram_id}.puml").exists()]
        if missing:
            report.fail(f"{diagram_id}: missing in {', '.join(missing)}")
        else:
            report.ok(diagram_id)


def check_names(report: Report) -> None:
    report.section("2. File names")
    expected = {f"{PREFIX}{i}.puml" for i in EXPECTED_IDS}
    bad_names = 0
    for arch in ARCHITECTURES:
        for path in sorted((DIAGRAM_DIR / arch).glob("*.puml")):
            if not NAME_PATTERN.match(path.name):
                report.fail(f"{arch}/{path.name}: does not follow {PREFIX}[diagram_id].puml")
                bad_names += 1
            elif path.name not in expected:
                print(f"  INFO  {arch}/{path.name}: not in the Submission 1 list (fine if planned)")
    if bad_names == 0:
        report.ok("all .puml files follow the naming rule")


def check_headers(report: Report) -> None:
    report.section("3. @startuml name and style include")
    for arch in ARCHITECTURES:
        for path in sorted((DIAGRAM_DIR / arch).glob("*.puml")):
            lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
            label = f"{arch}/{path.name}"
            problems = []
            if not lines or lines[0] != f"@startuml {path.stem}":
                problems.append(f'first line should be "@startuml {path.stem}" (it sets the .svg file name)')
            if "!include ../style.puml" not in lines:
                problems.append('missing "!include ../style.puml"')
            if problems:
                for p in problems:
                    report.fail(f"{label}: {p}")
            else:
                report.ok(label)


def check_render(report: Report, render: bool) -> None:
    report.section("4. PlantUML rendering" + (" (regenerating .svg)" if render else ""))
    plantuml = shutil.which("plantuml")
    if plantuml is None:
        report.fail("the `plantuml` command is not installed (brew install plantuml)")
        return
    for arch in ARCHITECTURES:
        files = sorted((DIAGRAM_DIR / arch).glob("*.puml"))
        if not files:
            continue
        cmd = [plantuml, "-tsvg" if render else "-checkonly", *map(str, files)]
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=DIAGRAM_DIR / arch)
        if result.returncode == 0:
            report.ok(f"{arch}: {len(files)} diagrams render without error")
        else:
            output = (result.stdout + result.stderr).strip() or "unknown error"
            report.fail(f"{arch}: PlantUML error\n        " + output.replace("\n", "\n        "))


def check_svgs(report: Report) -> None:
    report.section("5. Rendered .svg next to each .puml")
    for arch in ARCHITECTURES:
        for path in sorted((DIAGRAM_DIR / arch).glob("*.puml")):
            svg = path.with_suffix(".svg")
            label = f"{arch}/{svg.name}"
            if not svg.exists():
                report.fail(f"{label}: missing (run with --render)")
            else:
                report.ok(label)


def check_srs(report: Report) -> None:
    report.section("6. SRS")
    if not SRS.exists():
        report.fail(f"{SRS.relative_to(REPO_ROOT)} not found")
        return
    text = SRS.read_text(encoding="utf-8")
    placeholders = [l.strip() for l in text.splitlines() if "To be written" in l]
    if placeholders:
        for p in placeholders:
            report.fail(f"placeholder left: {p}")
    else:
        report.ok("no placeholder left")
    broken = []
    for target in re.findall(r"\]\(([^)#\s]+\.(?:puml|svg))\)", text):
        if not (SRS.parent / target).resolve().exists():
            broken.append(target)
    if broken:
        for b in broken:
            report.fail(f"broken link: {b}")
    else:
        report.ok("every link to a diagram resolves")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--render", action="store_true", help="regenerate the .svg files with PlantUML")
    args = parser.parse_args()

    report = Report()
    check_presence(report)
    check_names(report)
    check_headers(report)
    check_render(report, args.render)
    check_svgs(report)
    check_srs(report)

    print()
    if report.errors:
        print(f"{len(report.errors)} problem(s) found.")
        return 1
    print("Everything is ready for the submission.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
