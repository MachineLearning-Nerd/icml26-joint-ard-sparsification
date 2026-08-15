"""Fail-closed audit of the published repository state."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
FINAL_URL = "https://github.com/MachineLearning-Nerd/icml26-joint-ard-sparsification"
SOURCE_SHA256 = "0a3ed827e899a92f2ed3b1e877ea2f6456ec3d827af184045acac3b8ebd4cb49"
EXPECTED_BRANCHES = {
    "main",
    "release/logbook-snapshot-2026-07-23",
    "evidence/frozen-baseline",
    "evidence/claim-3-conservative-endpoint",
    "evidence/claim-3-mackay-eta",
    "evidence/claim-3-paper-order-rff",
    "evidence/claim-4-bounded-thread-pools",
    "evidence/claim-4-convergent-huber",
    "evidence/claim-4-faithful-figure3-boston",
    "evidence/claim-4-full-basis-huber",
    "evidence/claim-4-paper-exact-full-basis",
    "evidence/claim-4-safeguarded-rvm",
}


def command(*args: str, timeout: int = 180) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        list(args),
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=timeout,
        check=False,
    )


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    required = [
        "README.md",
        "STATUS.md",
        "CLAIM_EVIDENCE.md",
        "SOURCE_MANIFEST.md",
        "BRANCH_AUDIT.md",
        "CITATION.cff",
        "docs/paper_evidence.md",
        "logbook.json",
        ".gitattributes",
        ".openresearch/artifacts/source/2605.29908.html",
        "outputs/claim1_paper_scale/validation.json",
        "outputs/claim1_paper_scale/route07_sensitivity.json",
        "evidence/claim1_paper_scale_bundle.zip",
        "outputs/claim1_paper_scale_bundle.zip",
    ]
    for relative in required:
        if not (ROOT / relative).is_file():
            fail(errors, f"missing required file: {relative}")

    readme = (ROOT / "README.md").read_text()
    status = (ROOT / "STATUS.md").read_text()
    claims = (ROOT / "CLAIM_EVIDENCE.md").read_text()
    attrs = (ROOT / ".gitattributes").read_text()
    if FINAL_URL not in readme:
        fail(errors, "README does not name the canonical repository URL")
    for phrase in ("VERIFIED_SCOPED_MIXED", "VERIFIED_SCOPED_EXACT", "C3", "C4"):
        if phrase not in readme or phrase not in status:
            fail(errors, f"status phrase missing: {phrase}")
    if "4/4" in status or "both claims" in status.lower():
        fail(errors, "stale superseded 4/4 narrative remains in STATUS.md")
    if "*.zip filter=lfs" in attrs:
        fail(errors, "ordinary evidence ZIPs are still declared as Git-LFS")
    for phrase in ("claim1_paper_scale.py", "verify_claim2_all_schemes.py", "claim3_table3.py", "claim4_faithful.py"):
        if phrase not in claims:
            fail(errors, f"claim production path missing: {phrase}")

    source = ROOT / ".openresearch/artifacts/source/2605.29908.html"
    if source.is_file() and sha256(source) != SOURCE_SHA256:
        fail(errors, "audited ar5iv source SHA-256 changed")

    try:
        logbook = json.loads((ROOT / "logbook.json").read_text())
        if logbook["paper"]["arxiv_id"] != "2605.29908":
            fail(errors, "logbook arXiv id mismatch")
        if logbook["paper"]["openreview_id"] != "vMcu1h3fOV":
            fail(errors, "logbook OpenReview id mismatch")
        for child in logbook["root"]["children"]:
            if not (ROOT / child["file"]).is_file():
                fail(errors, f"logbook child missing: {child['file']}")
    except (KeyError, json.JSONDecodeError) as exc:
        fail(errors, f"invalid logbook: {exc}")

    validation_path = ROOT / "outputs/claim1_paper_scale/validation.json"
    if validation_path.is_file():
        validation = json.loads(validation_path.read_text())
        if validation.get("approaches_executed") != 10:
            fail(errors, "C1 does not contain exactly ten routes")
        if validation.get("approach_numbers") != list(range(1, 11)):
            fail(errors, "C1 route numbers are not exactly 1..10")
        if validation.get("route_11_executed") is not False:
            fail(errors, "C1 route-11 fail-closed flag is not false")
        if validation.get("approaches_supported") != 9:
            fail(errors, "C1 supported-route count is not 9")
        if validation.get("approaches_adverse_or_mixed") != 1:
            fail(errors, "C1 adverse-route count is not 1")
        rows = []
        for path in sorted((ROOT / "outputs/claim1_paper_scale").glob("route*.csv")):
            with path.open(newline="") as handle:
                rows.extend(csv.DictReader(handle))
        if len(rows) != 360:
            fail(errors, f"C1 raw row count is {len(rows)}, expected 360")

    for relative in (
        "outputs/claim3_table3/results.json",
        "outputs/claim4_faithful/results.json",
    ):
        if (ROOT / relative).exists():
            fail(errors, f"blocked-track output unexpectedly present: {relative}")

    remote = command("git", "config", "--get", "remote.origin.url").stdout.strip()
    normalized_remote = remote.removesuffix(".git")
    if normalized_remote != FINAL_URL:
        fail(errors, f"origin is {remote!r}, expected {FINAL_URL!r}")
    if command("git", "branch", "--show-current").stdout.strip() != "main":
        fail(errors, "working tree is not on main")
    if command("git", "status", "--porcelain").stdout.strip():
        fail(errors, "working tree is not clean")
    refs = command("git", "ls-remote", "--heads", "origin").stdout.splitlines()
    remote_branches = {line.split("\t", 1)[1].removeprefix("refs/heads/") for line in refs}
    if remote_branches != EXPECTED_BRANCHES:
        fail(errors, f"remote branches differ: {sorted(remote_branches)}")
    if any(branch.startswith("orx/") for branch in remote_branches):
        fail(errors, "old orx branch remains public")
    if command("git", "for-each-ref", "--format=%(refname)", "refs/original/").stdout.strip():
        fail(errors, "filter-branch backup refs remain")

    identities = command("git", "log", "--all", "--format=%an%x09%ae%x09%cn%x09%ce").stdout.splitlines()
    expected_identity = "MachineLearning-Nerd\tMachineLearning-Nerd@users.noreply.github.com"
    for identity in identities:
        author_name, author_email, committer_name, committer_email = identity.split("\t")
        if f"{author_name}\t{author_email}" != expected_identity or f"{committer_name}\t{committer_email}" != expected_identity:
            fail(errors, f"non-canonical identity remains: {identity}")
            break

    if not errors:
        c1 = command(sys.executable, "repro/src/verify_claim1_paper_scale.py")
        if c1.returncode != 0:
            fail(errors, "C1 verifier failed: " + c1.stderr[-500:])
        c2 = command(
            sys.executable,
            "repro/src/verify_claim2_all_schemes.py",
            "--paper-html",
            ".openresearch/artifacts/source/2605.29908.html",
        )
        if c2.returncode != 0:
            fail(errors, "C2 verifier failed: " + c2.stderr[-500:])
        tests = command(
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "repro/tests/test_ard.py",
            "repro/tests/test_claim1_outputs.py",
            "repro/tests/test_paper_scale_ard.py",
            "repro/tests/test_claim3_table3.py",
            "repro/tests/test_claim4_faithful.py",
        )
        if tests.returncode != 0:
            fail(errors, "focused tests failed: " + (tests.stdout + tests.stderr)[-700:])

    if errors:
        print("FINAL_VERIFY_FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("FINAL_VERIFY_PASS claims=C1-scoped-mixed,C2-scoped-exact,C3-blocked,C4-blocked branches=12 clean=true")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
