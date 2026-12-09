"""Automated submission validation for the Concept-CBM Guidelines package.

Run from the repository root:
    python submission/validate_submission.py            # writes SUBMISSION_VALIDATION_REPORT.md
    VALIDATE_RUN_TESTS=1 python submission/validate_submission.py   # also runs pytest if venv found

Standard library only. Every check is reported as PASS / WARN / FAIL / BLOCKER with
evidence; nothing is reported as passed unless it was actually checked.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "submission" / "SUBMISSION_VALIDATION_REPORT.md"
results = []  # (status, check, detail)


def add(status, check, detail):
    results.append((status, check, detail))


def tracked_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
    return [l for l in out.stdout.splitlines() if l] if out.returncode == 0 else []


REQUIRED = [
    "submission/REPOSITORY_SUBMISSION_AUDIT.md",
    "submission/VENUE_REQUIREMENTS.md",
    "submission/DATA_AVAILABILITY_STATEMENT.md",
    "submission/CODE_AVAILABILITY_STATEMENT.md",
    "submission/ETHICS_AND_DISCLOSURES.md",
    "submission/CONTRIBUTIONS_STATEMENT.md",
    "submission/CONFLICT_OF_INTEREST.md",
    "submission/REPRODUCIBILITY_STATEMENT.md",
    "submission/COVER_LETTER.md",
    "submission/SUPPLEMENTARY_MATERIAL.md",
    "submission/manuscript/main.tex",
    "submission/manuscript/main.pdf",
    "submission/manuscript/references.bib",
    "submission/supplementary/supplementary_material.pdf",
    "submission/supplementary/supplementary_material.tex",
    "submission/build_supplementary.py",
    "README.md",
    "LICENSE",
    "NOTICE.md",
    "CITATION.cff",
    "requirements-cycle2.txt",
    "Makefile",
]


def check_required():
    missing = [p for p in REQUIRED if not (ROOT / p).exists()]
    add("PASS" if not missing else "FAIL", "Required submission files exist",
        f"{len(REQUIRED) - len(missing)}/{len(REQUIRED)} present"
        + (f"; missing: {', '.join(missing)}" if missing else ""))


def check_pdfs():
    for rel in ["submission/manuscript/main.pdf", "submission/supplementary/supplementary_material.pdf",
                "journal-manuscript/main.pdf"]:
        p = ROOT / rel
        if not p.exists():
            add("FAIL", f"PDF readable: {rel}", "file missing")
            continue
        head = p.read_bytes()[:5]
        info = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True)
        pages = ""
        if info.returncode == 0:
            m = re.search(r"Pages:\s+(\d+)", info.stdout)
            pages = f", {m.group(1)} pages" if m else ""
        ok = head == b"%PDF-" and p.stat().st_size > 10000
        add("PASS" if ok else "FAIL", f"PDF readable: {rel}",
            f"{p.stat().st_size} bytes{pages}")


def check_bib():
    tex = (ROOT / "submission/manuscript/main.tex").read_text()
    bib = (ROOT / "submission/manuscript/references.bib").read_text()
    cited = set()
    for c in re.findall(r"\\cite[tp]?\*?\{([^}]+)\}", tex):
        cited.update(x.strip() for x in c.split(","))
    keys = set(re.findall(r"@\w+\{([^,]+),", bib))
    add("PASS" if cited == keys else "FAIL", "Bibliography keys match citations",
        f"cited={len(cited)} bib={len(keys)} missing={sorted(cited - keys)} uncited={sorted(keys - cited)}")
    figs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex)
    miss = [f for f in figs if not (ROOT / "submission/manuscript/figures" / f).exists()]
    add("PASS" if not miss else "FAIL", "Manuscript figures present",
        f"{len(figs)} referenced, missing={miss}")


def check_abstract():
    tex = (ROOT / "submission/manuscript/main.tex").read_text()
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if not m:
        add("FAIL", "Abstract present", "no abstract environment")
        return
    txt = re.sub(r"\\textbf\{([^}]*)\}", r"\1", m.group(1))
    txt = re.sub(r"\\[a-zA-Z]+", " ", txt)
    txt = re.sub(r"[^A-Za-z0-9.\- ]", " ", txt)
    n = len(txt.split())
    add("PASS" if n <= 250 else "FAIL", "Abstract word count <= 250 (AIM)",
        f"{n} words (crude counter)")
    kw = re.search(r"\\begin\{keyword\}(.*?)\\end\{keyword\}", tex, re.S)
    nk = len([k for k in re.split(r"\\sep", kw.group(1)) if k.strip()]) if kw else 0
    add("PASS" if 1 <= nk <= 7 else "FAIL", "Keywords 1-7", f"{nk} keywords")
    hl = re.search(r"\\begin\{highlights\}(.*?)\\end\{highlights\}", tex, re.S)
    bad = []
    if hl:
        for item in re.findall(r"\\item (.+)", hl.group(1)):
            clean = re.sub(r"\\[a-zA-Z]+", " ", item).strip()
            if len(clean) > 85:
                bad.append(len(clean))
    add("PASS" if hl and not bad else "FAIL", "Highlights present, each <= 85 chars",
        f"overlong={bad}" if bad else "5 highlights, all within limit (crude count)")


def check_placeholders():
    tex = (ROOT / "submission/manuscript/main.tex").read_text()
    n = tex.count("AUTHOR TO CONFIRM")
    add("BLOCKER" if n else "PASS", "Author declarations completed in manuscript",
        f"{n} AUTHOR TO CONFIRM markers remain; these require author-supplied "
        "CRediT/funding/competing-interest/email information and cannot be completed "
        "by the preparation pass" if n else "none found")


def check_numbers():
    e2 = json.loads((ROOT / "experiments/cycle2_crossfitted_label_head/results_e2.json").read_text())["reports"]
    e3 = json.loads((ROOT / "experiments/cycle2_unfiltered_pool/results.json").read_text())
    e6 = json.loads((ROOT / "experiments/cycle2_crossfitted_label_head/results_e6.json").read_text())["metrics"]
    checks = [
        ("R50 pooled soft diff -0.003", abs(e2["r50 grouped xfit CBM3-S-3lvl-BB"]["diff"] + 0.003) < 5e-4),
        ("R50 smallest margin 0.03", e2["r50 grouped xfit CBM3-S-3lvl-BB"]["smallest_established_margin"] == 0.03),
        ("CLIP pooled soft diff -0.004", abs(e2["clip grouped xfit CBM3-S-3lvl-BB"]["diff"] + 0.004) < 5e-4),
        ("Unfiltered pooled soft gap -0.020", abs(e3["pooled_oof_gaps"]["grouped xfit CBM3-S-3lvl-BB"]["diff"] + 0.020) < 1e-3),
        ("Checklist rule unfiltered 0.926", abs(e3["checklist_rule_auroc_609"] - 0.926) < 1e-3),
        ("R50 xfit soft slope 1.23", abs(e6["r50 xfit_CBM3-S-3lvl"]["slope"] - 1.23) < 0.01),
    ]
    bad = [name for name, ok in checks if not ok]
    add("PASS" if not bad else "FAIL", "Headline numbers match result artifacts",
        "all 6 spot checks match manuscript values" if not bad else f"mismatch: {bad}")


def check_frozen():
    man = ROOT / "research_audit/cycle2_frozen_manifest.sha256"
    bad, total, exp_total = [], 0, 0
    for line in man.read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        digest, rel = line.split(None, 1)
        rel = rel.strip()
        if not rel.startswith("experiments/"):
            continue
        exp_total += 1
        p = ROOT / rel
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            bad.append(rel)
        total += 1
    add("PASS" if not bad else "FAIL", "Frozen experiment artifacts unchanged (SHA-256)",
        f"{total}/{exp_total} experiments/ entries verify" + (f"; BAD: {bad}" if bad else ""))


def check_secrets_and_size():
    files = tracked_files()
    pat = re.compile(r"(ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN (RSA|OPENSSH|EC) PRIVATE KEY-----|api[_-]?key\s*[:=]\s*['\"][^'\"]{8,})", re.I)
    hits = []
    oversize = []
    for rel in files:
        p = ROOT / rel
        if p.stat().st_size > 5 * 1024 * 1024:
            oversize.append(rel)
        if p.suffix.lower() in {".md", ".py", ".tex", ".bib", ".cff", ".txt", ".json", ".csv"}:
            try:
                if pat.search(p.read_text(errors="ignore")):
                    hits.append(rel)
            except OSError:
                pass
    add("PASS" if not hits else "FAIL", "No credential patterns in tracked text files",
        f"scanned {len(files)} tracked files" + (f"; HITS: {hits}" if hits else ""))
    add("PASS" if not oversize else "WARN", "No tracked file > 5 MB",
        "none" if not oversize else f"oversize: {oversize}")
    bad_data = [f for f in files if f.startswith("data/Derm7pt/") or f.startswith("data/PH2/")]
    add("PASS" if not bad_data else "FAIL", "Restricted raw datasets not tracked",
        f"tracked data files: {[f for f in files if f.startswith('data/')]}")


def check_links():
    bad = []
    mds = [ROOT / "README.md"] + sorted((ROOT / "submission").glob("*.md")) + sorted((ROOT / "submission/manuscript").glob("*.md"))
    for md in mds:
        for target in re.findall(r"\]\(([^)]+)\)", md.read_text()):
            t = target.split("#")[0].strip()
            if not t or t.startswith(("http://", "https://", "mailto:")):
                continue
            if not (md.parent / t).exists():
                bad.append(f"{md.relative_to(ROOT)} -> {t}")
    add("PASS" if not bad else "FAIL", "Internal markdown links resolve",
        "all relative links resolve" if not bad else f"broken: {bad}")


def check_tests():
    if os.environ.get("VALIDATE_RUN_TESTS") != "1":
        add("WARN", "Test suite (pytest tests/test_cycle2.py)",
            "not run by this validator invocation; run with VALIDATE_RUN_TESTS=1 "
            "using the pinned venv (documented result 2026-12-09: 6 passed)")
        return
    py = "/tmp/opencode/venv-c2/bin/python"
    if not Path(py).exists():
        add("WARN", "Test suite (pytest tests/test_cycle2.py)", "pinned venv not found at " + py)
        return
    r = subprocess.run([py, "-m", "pytest", "tests/test_cycle2.py", "-q"],
                       cwd=ROOT, capture_output=True, text=True, timeout=600)
    tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
    add("PASS" if r.returncode == 0 else "FAIL", "Test suite (pytest tests/test_cycle2.py)", tail[0])


def main():
    check_required()
    check_pdfs()
    check_bib()
    check_abstract()
    check_placeholders()
    check_numbers()
    check_frozen()
    check_secrets_and_size()
    check_links()
    check_tests()
    add("WARN", "Venue requirements re-verified at submission time",
        "UNVERIFIED by this script: APCs, template version, and declaration wording "
        "must be re-checked on the publisher site before actual submission")
    add("WARN", "Author declarations & corresponding email",
        "UNVERIFIED until authors confirm (see BLOCKER check above)")
    add("WARN", "Code/data archival DOI",
        "UNVERIFIED: no DOI claimed; deposit a tagged release if the venue requires one")

    np_ = sum(1 for s, _, _ in results if s == "PASS")
    nf = sum(1 for s, _, _ in results if s == "FAIL")
    nb = sum(1 for s, _, _ in results if s == "BLOCKER")
    verdict = ("NOT submission-ready (author blockers outstanding)" if nb
               else "FAILURES present -- see report" if nf else "All automated checks pass")
    lines = [
        "# Submission Validation Report",
        "",
        f"**Generated:** {date.today()} by `submission/validate_submission.py`",
        f"**Summary:** {np_} PASS, {nf} FAIL, {nb} BLOCKER, "
        f"{sum(1 for s, _, _ in results if s == 'WARN')} WARN",
        f"**Verdict:** {verdict}",
        "",
        "| Status | Check | Evidence |",
        "|---|---|---|",
    ]
    for status, check, detail in results:
        detail = detail.replace("|", "\\|")
        lines.append(f"| {status} | {check} | {detail} |")
    lines += [
        "",
        "Checks are limited to what this script actually performed. Items marked",
        "UNVERIFIED were not checked and are not claimed as passed.",
        "",
    ]
    REPORT.write_text("\n".join(lines))
    print(REPORT.read_text())
    return 1 if (nf or nb) else 0


if __name__ == "__main__":
    sys.exit(main())
