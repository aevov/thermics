#!/usr/bin/env python3
"""check_thermics.py — the gate for this record.

Every cell grades something in the tree, and every cell has a mutation in MUTANTS that breaks exactly that
thing. `--selftest` applies each mutation in memory and requires the named finding, so a cell that stops
working is caught here rather than after a publication. The DESIGNATION mutants are cut in
designation_mutants() from the figures the placement paragraph prints, so a pin that moves in the record moves
the mutation with it instead of leaving a stale literal in this file.

Modes
  python3 check_thermics.py            offline cells
  python3 check_thermics.py --anchors  fetch each cited blob at its pin and re-cut the line
  python3 check_thermics.py --net      re-run each route read in CONDITIONS.md 10.1 and each outbound link
  python3 check_thermics.py --selftest edit each cell's subject in memory, require a named finding
  python3 check_thermics.py --manifest print the path, byte length and sha256 of every file in the record

Cells
  FILES PRIVATE MONEY NAME ANCHORS COUNTS LINKS ROUTES DATES grade the tree as one artefact.
  DESIGNATION re-reads the estate's platform-designation record from its own checkout and requires the
  commit, byte count and digest printed in README.md 9 to equal that read, so a placement paragraph whose
  figures went stale fails the gate instead of reaching a reader with a pin that no longer exists.
"""
import hashlib
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

HAS_PDFTOTEXT = subprocess.call(["which", "pdftotext"], stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL) == 0

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ["README.md", "CONDITIONS.md", "PATHWAY.md", "TAXONOMY.md", "STATUS.md"]
FILES = DOCS + ["CITATION.bib", "LICENSE", "check_thermics.py", "make_anchors.py", ".gitignore"]
READ_DATE_ISO = "2026-12-14"
READ_DATE_LONG = "14 December 2026"
ORG = "aevov"
REPO = "thermics"

# ---------------------------------------------------------------- anchors

BEGIN, END = "<!-- anchors:begin -->", "<!-- anchors:end -->"

# prose name -> CONDITIONS.md 10 anchor-table Source. An entry is required for every Source the table
# carries and for every name the prose cites, which is graded in check_anchors(); a generator row that
# adds a source without naming it here fails the gate instead of going uncited.
ALIAS = {
    "delineations/02": "physics-of-intelligence:delineations/02-lbm-qualification-conditions.md",
    "delineations/06": "physics-of-intelligence:delineations/06-the-condition-set-is-not-substrate-neutral.md",
    "delineations/08": "physics-of-intelligence:delineations/08-the-three-senses-of-phase-lock.md",
    "neuronance README": "neuronance:README.md",
    "mathematical-foundations-neuroresonance.md": "neuronance:mathematical-foundations-neuroresonance.md",
    "falsifiability-criteria-neuroresonance.md": "neuronance:falsifiability-criteria-neuroresonance.md",
    "kuramoto-convergence-simulation.md": "neuronance:kuramoto-convergence-simulation.md",
    "QLBM README": "qlbm:README.md",
    "universal-brain-model README": "universal-brain-model:README.md",
    "universal-brain-model papers/04": "universal-brain-model:papers/04-what-a-name-is-worth.md",
    "declaration": "auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf",
    "AUF_Prior_Art_Proprietary_Declaration.pdf":
        "auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf",
    "tier specification": "auf-papers:papers-2026-10-12/"
                          "laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf",
    "pathway paper": "auf-papers:papers-2026-10-12/agent-to-thermic-evolution-pathway.pdf",
}

# fetch targets for --anchors. The table prints the short pin; the full value lives here and the prefix
# relation is graded, so a wrong pin in the table is a finding rather than a silent fetch of another commit.
REPOS = {
    "physics-of-intelligence": ("db933137ec8c7bcef2eb5b6655829feade625b30", "main"),
    "neuronance": ("654433a5a7f018378722bf4e95a352b3694b0276", "main"),
    "qlbm": ("371178408ec473d504bca7b862c4f6ce04ac0c38", "main"),
    "universal-brain-model": ("eb749f72d76cfe82414f6f20848a6d1febcaf9e7", "main"),
}
PDF_DIGESTS = {
    "auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf":
        ("https://raw.githubusercontent.com/aevov/auf-papers/master/"
         "AUF_Prior_Art_Proprietary_Declaration.pdf",
         "0dd991f0bf4298d059cc62f0ca26c6f2ace5a3b43676d6e0ff33de67c944071b", 161488),
    "auf-papers:papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf":
        ("https://raw.githubusercontent.com/aevov/auf-papers/master/papers-2026-10-12/"
         "laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf",
         "f35800fb1e8408b2c2d0b24269c95760c4feea04033e1a7577493e4d8b2413d1", 8506),
    "auf-papers:papers-2026-10-12/agent-to-thermic-evolution-pathway.pdf":
        ("https://raw.githubusercontent.com/aevov/auf-papers/master/papers-2026-10-12/"
         "agent-to-thermic-evolution-pathway.pdf",
         "f1c8c0b2118440b9709397c8e8b0fb2de73963876a067a6f6b554ca20aefa938", 10365),
}

HOSTS = ["github.com", "huggingface.co", "zenodo.org", "doi.org", "creativecommons.org", "static.hf.space"]
ALLOWED_ISO = ["2026-01-28", "2026-03-08", "2026-10-12", "2026-12-14"]
ALLOWED_MONTHS = ["January 2026", "March 2026", "June 2026", "October 2026", "December 2026"]

CITE = re.compile(r"`([A-Za-z][A-Za-z0-9 ./_-]{1,64}?):(\d{1,4}(?:-\d{1,4})?)`")
BARE = re.compile(r"`:(\d{1,4}(?:-\d{1,4})?)`")


def norm(s):
    return re.sub(r"[`*_\u2014\u2013-]+", " ", re.sub(r"[`*_]+", "", s)).lower()


def span_lines(span):
    if span == "text":
        return None
    a, _, z = span.partition("-")
    a = int(a)
    return set(range(a, int(z if z else a) + 1))


def anchor_rows(text):
    """Return (rows, route_rows) parsed from the generated region of CONDITIONS.md."""
    try:
        region = text.split(BEGIN, 1)[1].split(END, 1)[0]
    except IndexError:
        return None, None
    rows, routes, in_routes = [], [], False
    for line in region.split("\n"):
        if line.startswith("### 10.1"):
            in_routes = True
            continue
        if not line.startswith("| `"):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if in_routes and len(cols) == 3:
            routes.append((cols[0].strip("`"), cols[1], cols[2]))
        elif len(cols) == 5 and cols[1] in ("blob", "pdf"):
            rows.append({"source": cols[0].strip("`"), "kind": cols[1], "pin": cols[2].strip("`"),
                         "span": cols[3], "token": cols[4].strip("`").replace("\\|", "|"), "line": line})
    return rows, routes


# ---------------------------------------------------------------- cells

def check_files(files):
    out = []
    have = sorted(files)
    want = sorted(FILES)
    for missing in [f for f in want if f not in have]:
        out.append("FILES missing %s" % missing)
    for extra in [f for f in have if f not in want]:
        out.append("FILES unexpected %s (README.md 7 lists the inventory)" % extra)
    for f in want:
        if f in files and not files[f].strip():
            out.append("FILES %s is empty" % f)
    return out


def check_private(files):
    out = []
    pats = [("/home/", "a local path"), ("/mnt/", "a local mount point"), ("/media/", "a local mount point"),
            ("Yishai", "the disused middle form of the author name (CSR ERRATA E1)"),
            ("admin/", "confidential cr8OS material"), (".netrc", "a credential file"),
            ("Bearer ", "an authorisation header"), ("hf_token", "a Hugging Face token"),
            ("Authorization:", "an authorisation header")]
    for f in PROSE:
        body = files.get(f, "")
        for pat, why in pats:
            for m in re.finditer(re.escape(pat), body):
                ln = body[:m.start()].count("\n") + 1
                out.append("PRIVATE %s:%d carries %s (%s)" % (f, ln, pat, why))
        for m in re.finditer(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", body):
            if "example" not in m.group(0):
                out.append("PRIVATE %s carries an e-mail address %s" % (f, m.group(0)))
    return out


def check_money(files):
    out = []
    for f in PROSE:
        body = files.get(f, "")
        for m in re.finditer(r"[€$£]\s?\d", body):
            out.append("MONEY %s carries a currency figure %r" % (f, m.group(0)))
        for m in re.finditer(r"\b\d[\d,]*(?:\.\d+)?\s?(USD|usd|dollars|naira)\b", body):
            out.append("MONEY %s carries a price %r" % (f, m.group(0)))
        for m in re.finditer(r"\b(price|pricing|invoice|fee|cost)\b[^.\n]{0,40}\d", body, re.I):
            out.append("MONEY %s attaches a number to %r" % (f, m.group(0).strip()[:40]))
    return out


def check_name(files):
    out = []
    want_author = "Author: Babatope Afolabi"
    for f in DOCS:
        body = files.get(f, "")
        if f == "STATUS.md":
            if want_author not in body:
                out.append("NAME STATUS.md carries no author line")
            continue
        if want_author not in body:
            out.append("NAME %s carries no %r line" % (f, want_author))
    lic, bib, rdm = files.get("LICENSE", ""), files.get("CITATION.bib", ""), files.get("README.md", "")
    o1 = set(re.findall(r"\b0009-\d{4}-\d{4}-\d{4}\b", lic))
    o2 = set(re.findall(r"orcid\s*=\s*\{([^}]*)\}", bib))
    if not o1:
        out.append("NAME LICENSE carries no ORCID")
    elif o1 != o2:
        out.append("NAME ORCID differs: LICENSE %s vs CITATION.bib %s" % (sorted(o1), sorted(o2)))
    company = "WPWakanda LLC d/b/a Aevov Corporation"
    for f, body in [("LICENSE", lic), ("README.md", rdm), ("CITATION.bib", bib)]:
        if company not in " ".join(body.split()):
            out.append("NAME %s does not carry the company form %r" % (f, company))
    for body in [files.get(f, "") for f in PROSE]:
        for bad in re.findall(r"\b(Avolv|Aevovs|Aolbi|Afolbi)\b", body):
            out.append("NAME carries the misspelling %r" % bad)
    if ("%s/%s" % (ORG, REPO)) not in bib:
        out.append("NAME CITATION.bib does not cite %s/%s" % (ORG, REPO))
    return out


def check_anchors(files):
    out = []
    rows, _routes = anchor_rows(files.get("CONDITIONS.md", ""))
    if rows is None:
        return ["ANCHORS CONDITIONS.md carries no %s markers" % BEGIN]
    # The region and the generator are two artefacts of one run. A citation added to ROWS without --apply, or
    # a row hand-edited into the table, shows up here as a count that cannot be reproduced from the source.
    m = re.search(r"^ROWS = \[\n(.*?)^\]", files.get("make_anchors.py", ""), re.S | re.M)
    declared = len(re.findall(r'^\s*\("', m.group(1), re.M)) if m else -1
    if declared < 0:
        out.append("ANCHORS make_anchors.py carries no ROWS block to cut the region from")
    elif declared != len(rows):
        out.append("ANCHORS make_anchors.py ROWS carries %d citations, the generated region carries %d"
                   % (declared, len(rows)))
    if len(rows) < 40:
        out.append("ANCHORS only %d rows in 10; the region is a truncation, not a re-cut" % len(rows))
    by_source = {}
    for r in rows:
        by_source.setdefault(r["source"], []).append(r)
        if r["kind"] == "blob":
            repo = r["source"].split(":")[0]
            full = REPOS.get(repo, ("", ""))[0]
            if not full.startswith(r["pin"]):
                out.append("ANCHORS %s pin %s is not a prefix of the fetched commit %s" % (r["source"], r["pin"], full))
            if span_lines(r["span"]) is None:
                out.append("ANCHORS blob row %s carries span %r" % (r["source"], r["span"]))
        else:
            full = PDF_DIGESTS.get(r["source"], ("", "", 0))[1]
            if not full.startswith(r["pin"]):
                out.append("ANCHORS %s digest prefix %s does not match %s" % (r["source"], r["pin"], full[:16]))
        if not r["token"]:
            out.append("ANCHORS %s %s has an empty token" % (r["source"], r["span"]))
    for src in by_source:
        if src not in ALIAS.values():
            out.append("ANCHORS table source %s has no prose alias in check_thermics.py" % src)
    used = set()
    for f in DOCS:
        cur = None
        body = files[f]
        if f == "CONDITIONS.md":
            body = body.split(BEGIN, 1)[0] + body.split(END, 1)[-1]
        for para in body.split("\n\n"):
            # A table row is its own statement: a bare `:NNN` in a row may not inherit the source named in
            # the row above it, which is how STATUS.md 4 came to read as a citation of the wrong document.
            lines = para.split("\n")
            units = lines if any(l.startswith("|") for l in lines) else [para]
            for unit in units:
                cur = None
                for m in re.finditer(r"`(?:([A-Za-z][A-Za-z0-9 ./_-]{1,64})|()):(\d{1,4}(?:-\d{1,4})?)`", unit):
                    name, span = m.group(1), m.group(3)
                    if name in ("http", "https", "doi.org"):
                        continue
                    if name is None:
                        if cur is None:
                            out.append("ANCHORS %s cites :%s with no named source in the sentence or row" % (f, span))
                            continue
                        name = cur
                    # A base name the estate carries in several repositories cannot stand alone: `README:226`
                    # is ambiguous between neuronance, qlbm and universal-brain-model, so the row is graded
                    # against nothing and the citation would survive any of those files changing.
                    if re.fullmatch(r"(?i)README(\.md)?", name) or name in ("paper", "spec", "specification"):
                        out.append("ANCHORS %s cites %s:%s with an unqualified source name" % (f, name, span))
                        continue
                    src = ALIAS.get(name)
                    if src is None:
                        out.append("ANCHORS %s cites unknown source %r at :%s" % (f, name, span))
                        continue
                    used.add(name)
                    cur = name
                    want = span_lines(span)
                    got = [x for x in by_source.get(src, []) if x["span"] != "text"]
                    if not any(span_lines(x["span"]) and (want & span_lines(x["span"])) for x in got):
                        if any(x["span"] == "text" for x in by_source.get(src, [])):
                            continue
                        out.append("ANCHORS %s cites %s:%s but no 10 row covers that line" % (f, name, span))
    prose = " ".join(files.get(f, "") for f in DOCS)
    for src in by_source:
        keys = [k for k, v in ALIAS.items() if v == src] + [src.split(":")[0]]
        if not any(k in prose for k in keys):
            out.append("ANCHORS table source %s is never named in the prose (%s)" % (src, keys))
    return out


def check_counts(files):
    out = []
    words = {"three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}

    def rows_between(body, heading, pred):
        try:
            tail = body.split(heading, 1)[1]
        except IndexError:
            return -1
        n = 0
        for line in tail.split("\n"):
            if line.startswith("## "):
                break
            if pred(line):
                n += 1
        return n

    derived = [
        ("conditions in README.md 2",
         rows_between(files.get("README.md", ""), "## 2. The conditions",
                      lambda l: bool(re.match(r"\| (C-\d|SEC-\d) \|", l))),
         re.compile(r"all (eight|seven|nine) conditions|satisfying all (eight|seven|nine)", re.I),
         files.get("CONDITIONS.md", "")),
        ("wave rungs in PATHWAY.md 2",
         rows_between(files.get("PATHWAY.md", ""), "## 2. The ladder", lambda l: l.startswith("| Wave ")),
         re.compile(r"(seven|six|eight)-rung"), files.get("README.md", "")),
        ("tiers in TAXONOMY.md 4",
         rows_between(files.get("TAXONOMY.md", ""), "## 4. The four tiers",
                      lambda l: bool(re.match(r"\| \d \|", l))),
         re.compile(r"(four|three|five) (deployment )?tiers"), " ".join(files.get(f, "") for f in DOCS)),
        ("LBM senses in TAXONOMY.md 3",
         rows_between(files.get("TAXONOMY.md", ""), "## 3. What the tier letters mean",
                      lambda l: bool(re.match(r"\| (I|II|III|IV) \|", l))),
         re.compile(r"(four|three|five) simultaneous uses"), files.get("TAXONOMY.md", "")),
        ("defects in STATUS.md 4",
         rows_between(files.get("STATUS.md", ""), "## 4. Defects read", lambda l: bool(re.match(r"\| S\d \|", l))),
         re.compile(r"(five|six|seven|eight) (defects|findings)"), files.get("CITATION.bib", "")),
    ]
    for label, n, claim, where in derived:
        if n < 0:
            out.append("COUNTS %s: heading not found" % label)
            continue
        m = claim.search(where)
        if not m:
            out.append("COUNTS %s derives %d but no sentence states the figure" % (label, n))
            continue
        cap = [g for g in m.groups() if g]
        if words[cap[0]] != n:
            out.append("COUNTS %s derives %d but the prose says %r (%r)" % (label, n, m.group(0), cap[0]))
    listed = rows_between(files.get("README.md", ""), "## 7. Files", lambda l: l.startswith("| `"))
    if listed >= 0 and listed != len(FILES):
        out.append("COUNTS README.md 7 lists %d files, the tree has %d" % (listed, len(FILES)))
    pairs = [
        ("condition set", "README.md", "## 2. The conditions", lambda l: bool(re.match(r"\| (C-\d|SEC-\d) \|", l)),
         "STATUS.md", "## 1. The conditions", lambda l: bool(re.match(r"\| (C-\d|SEC-\d) \|", l))),
        ("Senton/Septon classes", "TAXONOMY.md", "## 1. Thermic is a physical class",
         lambda l: l.startswith("| Senton") or l.startswith("| Septon"),
         "STATUS.md", "## 3. Taxonomy rows", lambda l: l.startswith("| Senton class") or l.startswith("| Septon class")),
    ]
    for label, fa, ha, pa, fb, hb, pb in pairs:
        na, nb = rows_between(files.get(fa, ""), ha, pa), rows_between(files.get(fb, ""), hb, pb)
        if na < 0 or nb < 0:
            out.append("COUNTS %s: heading not found (%s=%d %s=%d)" % (label, fa, na, fb, nb))
        elif na != nb:
            out.append("COUNTS %s set differs: %s 2 carries %d rows, %s carries %d" % (label, fa, na, fb, nb))
    return out


def check_links(files):
    out = []
    for f in DOCS:
        body = files[f]
        for m in re.finditer(r"\]\(([^)\s]+)\)", body):
            url = m.group(1)
            ln = body[:m.start()].count("\n") + 1
            if url.startswith(("http://", "https://")):
                host = re.sub(r"^https?://", "", url).split("/")[0]
                if not any(host == h or host.endswith("." + h) for h in HOSTS):
                    out.append("LINKS %s:%d host %s is outside the estate allowlist" % (f, ln, host))
                if "@" in url or re.search(r"(?i)token|key=", url):
                    out.append("LINKS %s:%d carries a credential-shaped URL" % (f, ln))
                if "/blob/main/" in url:
                    out.append("LINKS %s:%d links an unpinned blob path; the anchor table pins it" % (f, ln))
            else:
                target = url.split("#")[0]
                if target and target not in FILES:
                    out.append("LINKS %s:%d relative link %s has no file in the record" % (f, ln, target))
    return out


def check_routes(files):
    out = []
    for f in DOCS:
        body = files[f]
        for m in re.finditer(r"`(README|CONDITIONS|PATHWAY|TAXONOMY|STATUS|LICENSE|CITATION\.bib)\.?(md)?`\s*§(\d+(?:\.\d+)?)", body):
            tgt = (m.group(1) + (".md" if m.group(2) else ""))
            if tgt not in files:
                out.append("ROUTES %s points at %s, not in the record" % (f, tgt))
                continue
            sec = m.group(3)
            pat = r"^%s\.\s" % re.escape(sec) if tgt == "LICENSE" else r"^#+\s*%s[.\s]" % re.escape(sec)
            if not re.search(pat, files[tgt], re.M):
                out.append("ROUTES %s points at %s §%s, which has no heading" % (f, tgt, sec))
        for m in re.finditer(r"`STATUS\.md` (S\d+)", body):
            if not re.search(r"^\| %s \|" % m.group(1), files.get("STATUS.md", ""), re.M):
                out.append("ROUTES %s points at STATUS.md %s, no such row" % (f, m.group(1)))
    blocks = []
    for f in ["README.md", "STATUS.md"]:
        m = re.search(r"```\npython3 check_thermics\.py.*?```", files.get(f, ""), re.S)
        if not m:
            out.append("ROUTES %s carries no command block" % f)
        else:
            blocks.append(m.group(0))
    if len(blocks) == 2 and blocks[0] != blocks[1]:
        out.append("ROUTES README.md and STATUS.md command blocks differ; one instrument has two documented calls")
    flags = set(re.findall(r"check_thermics\.py (--\w+)", "\n".join(blocks)))
    for fl in sorted(flags):
        if ('"%s" in argv' % fl) not in files.get("check_thermics.py", ""):
            out.append("ROUTES the block advertises %s but check_thermics.py does not read it" % fl)
    for name in re.findall(r"`(check_[a-z_]+\.py)`", files.get("README.md", "")):
        if name not in FILES:
            out.append("ROUTES README.md names %s, which the record does not carry" % name)
    return out


def check_dates(files):
    out = []
    today = READ_DATE_ISO
    allf = PROSE
    for f in allf:
        body = files.get(f, "")
        for m in re.finditer(r"\b(\d{4}-\d{2}-\d{2})\b", body):
            d = m.group(1)
            if d > today:
                out.append("DATES %s carries a future date %s" % (f, d))
            if d not in ALLOWED_ISO:
                out.append("DATES %s carries %s, which is not a date this record read or is dated to (%s)"
                           % (f, d, ", ".join(ALLOWED_ISO)))
        for m in re.finditer(r"\b(\d{1,2} (?:January|February|March|April|May|June|July|August|September|"
                             r"October|November|December) \d{4})\b", body):
            if m.group(1) != READ_DATE_LONG:
                out.append("DATES %s reads %r; every anchor read is dated %s" % (f, m.group(1), READ_DATE_LONG))
        for m in re.finditer(r"\b((?:January|February|March|April|May|June|July|August|September|October|"
                             r"November|December) 2026)\b", body):
            if m.group(1) not in ALLOWED_MONTHS:
                out.append("DATES %s carries the month %r, outside the register" % (f, m.group(1)))
    lic = files.get("LICENSE", "")
    m = re.search(r"Designation (\d{4}-\d{2}-\d{2}), version (\d+\.\d+)", lic)
    if not m:
        out.append("DATES LICENSE carries no Designation date and version")
    else:
        if m.group(1) != READ_DATE_ISO:
            out.append("DATES LICENSE designates %s but the reads are dated %s" % (m.group(1), READ_DATE_ISO))
        bib = files.get("CITATION.bib", "")
        if "date          = {%s}" % m.group(1) not in bib:
            out.append("DATES CITATION.bib has no date = {%s} matching LICENSE" % m.group(1))
        v = re.search(r"version\s*=\s*\{([^}]*)\}", bib)
        if not v or v.group(1) != m.group(2):
            out.append("DATES CITATION.bib version %r differs from LICENSE %s"
                        % (v.group(1) if v else None, m.group(2)))
    return out


# ---------------------------------------------------------------- designation placement

# The estate's platform designation is a separate record, checked out beside this one. README.md 9 places it,
# and the figures it prints are read from that checkout on every run rather than copied from a sentence, so
# the placement degrades into a finding the moment the record moves under it.
OPENS_DIR = os.path.normpath(os.path.join(HERE, os.pardir, "opensi-repo"))
# Printed in findings instead of OPENS_DIR, so the gate never writes this machine's checkout
# location into a message a record quotes.
OPENS_AT = os.path.relpath(OPENS_DIR, HERE)
OPENS_FILE = "DESIGNATION.md"
DESIGNATION_HEADING = "## 9. The platform designation this record sits on"
OPENS_ROUTES = ["https://github.com/aevov/opensi",
                "https://github.com/aevov/opensi/blob/",
                "https://huggingface.co/spaces/wpwakanda/opensi",
                "https://wpwakanda-opensi.static.hf.space/index.html",
                "https://wpwakanda-opensi.static.hf.space/conditions.html"]
# The two turns the owner ruled into every estate placement, plus the relation sentence that is this
# record's own. They are graded as whole sentences: a placement that keeps the routes and drops the bound
# is the failure mode this cell exists to catch.
OPENS_RELATION = ("This record states the physical conditions a substrate must satisfy; Open SI names the "
                  "substrate class those conditions bound.")
OPENS_BOUNDARIES = [
    "The designation is a definition with a status printed on every row rather than an enforceable exclusion, "
    "and general, commercial and political use of the words by others is not contested here.",
    "The estate holds none of the seven conventional labels for the name, since all seven resolve to third "
    "parties and the GitHub login `opensi` and the Hugging Face profile of that name are taken, and the route "
    "the estate uses runs through the Quantum Name Service, which a conventional browser does not resolve.",
]
# The Hub project route serves its root only: a page suffix under it resolves nowhere, so the static host
# above is the only route that reaches a page. Graded over every document, not just the index.
HUB_PAGE = re.compile(r"huggingface\.co/spaces/wpwakanda/opensi/[^\s)\]>\"'`]*\.html")


def _sh(cmd):
    """One shell pipeline, returned as (stdout, error). Used for the two piped reads of the record."""
    try:
        p = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    except Exception as e:
        return None, "%s" % e
    if p.returncode != 0:
        return None, (p.stderr.decode("utf-8", "replace").strip() or "exit %d" % p.returncode)
    return p.stdout.decode("utf-8", "replace").strip(), None


def designation_read():
    """Re-read the pin, byte count and digest from the designation record's own git object store.

    The pin is that record's `git log -1 --format=%H -- DESIGNATION.md`, the commit which wrote the cited file,
    rather than `git rev-parse HEAD`. A commit to any other file in the designation repository leaves
    `DESIGNATION.md` byte-identical, and a route pinned at that head would name a commit carrying nothing of the
    designation. The bytes and the digest are read at the pin, so this cell's figures describe the same object the
    route resolves to.
    """
    if not os.path.isdir(os.path.join(OPENS_DIR, ".git")):
        return None, "no checkout of the designation record at %s" % OPENS_AT
    d = shlex.quote(OPENS_DIR)
    pin, err = _sh("git -C %s log -1 --format=%%H -- %s" % (d, OPENS_FILE))
    if err or not re.fullmatch(r"[0-9a-f]{40}", pin or ""):
        return None, "git -C %s log -1 --format=%%H -- %s: %s" % (OPENS_AT, OPENS_FILE, err or "read %r" % pin)
    raw, err = _sh("git -C %s show %s:%s | wc -c" % (d, pin, OPENS_FILE))
    if err or not re.fullmatch(r"\d+", raw or ""):
        return None, "git -C %s show %s:%s | wc -c: %s" % (OPENS_AT, pin, OPENS_FILE, err or "read %r" % raw)
    dig, err = _sh("git -C %s show %s:%s | sha256sum" % (d, pin, OPENS_FILE))
    first = (dig or "").split()[0]
    if err or not re.fullmatch(r"[0-9a-f]{64}", first):
        return None, "git -C %s show %s:%s | sha256sum: %s" % (OPENS_AT, pin, OPENS_FILE,
                                                               err or "read %r" % dig)
    return {"pin": pin, "bytes": int(raw), "digest": first}, None


def designation_tip():
    """The designation repository's own head, read so the pin mutation has a second commit to retarget to.

    Kept apart from `designation_read()` because the two are meant to differ: the record is committed to for other
    files, and the route this record prints is the one carrying the cited bytes.
    """
    out, err = _sh("git -C %s rev-parse HEAD" % shlex.quote(OPENS_DIR))
    if err or not re.fullmatch(r"[0-9a-f]{40}", out or ""):
        return None
    return out


def check_designation(files):
    out = []
    flat = " ".join(files.get("README.md", "").split())
    reg, err = designation_read()
    if reg is None:
        out.append("DESIGNATION the placement cannot be graded against the record (%s)" % err)
    else:
        blob = "https://github.com/aevov/opensi/blob/%s/%s" % (reg["pin"], OPENS_FILE)
        if blob not in flat:
            out.append("DESIGNATION README.md carries no blob-pinned route: %s reads %s at that commit"
                       % (blob, reg["pin"]))
        printed = "%s bytes" % format(reg["bytes"], ",")
        if printed not in flat:
            out.append("DESIGNATION README.md does not print %s: %s is %d bytes at commit %s"
                       % (printed, OPENS_FILE, reg["bytes"], reg["pin"]))
        if reg["digest"] not in flat:
            out.append("DESIGNATION README.md does not print the SHA-256 %s: %s hashes to that at commit %s"
                       % (reg["digest"], OPENS_FILE, reg["pin"]))
    for u in OPENS_ROUTES:
        if u not in flat:
            out.append("DESIGNATION README.md carries no route %s" % u)
    for s in [OPENS_RELATION] + OPENS_BOUNDARIES:
        if " ".join(s.split()) not in flat:
            out.append("DESIGNATION README.md does not carry the sentence %r" % s[:64])
    for f in DOCS:
        body = files.get(f, "")
        for m in HUB_PAGE.finditer(body):
            out.append("DESIGNATION %s:%d prints the Hub page route %s, which resolves nowhere: the Space is "
                       "routed at its root and the pages on the static host"
                       % (f, body[:m.start()].count("\n") + 1, m.group(0)))
    return out


CELLS = [("FILES", check_files), ("PRIVATE", check_private), ("MONEY", check_money), ("NAME", check_name),
         ("ANCHORS", check_anchors), ("COUNTS", check_counts), ("LINKS", check_links),
         ("ROUTES", check_routes), ("DATES", check_dates), ("DESIGNATION", check_designation)]


# ---------------------------------------------------------------- network cells

def fetch(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": "thermics-check/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
        return (r.status, data) if binary else (r.status, data.decode("utf-8", "replace"))


def check_fetch(files):
    """--anchors: cut every cited line from the source at its pin."""
    out, skipped = [], []
    rows, _ = anchor_rows(files["CONDITIONS.md"])
    cache = {}
    for r in rows or []:
        src = r["source"]
        if r["kind"] == "blob":
            repo, path = src.split(":", 1)
            sha = REPOS[repo][0]
            url = "https://raw.githubusercontent.com/%s/%s/%s/%s" % (ORG, repo, sha, path)
            if url not in cache:
                try:
                    cache[url] = fetch(url)[1].split("\n")
                except Exception as e:
                    out.append("ANCHORS fetch failed %s (%s)" % (url, e))
                    cache[url] = None
                    continue
            if cache[url] is None:
                continue
            lines = cache[url]
            want = span_lines(r["span"])
            got = "\n".join(lines[i - 1] for i in sorted(want) if i <= len(lines)) if want else ""
            if norm(r["token"]) not in norm(got):
                out.append("ANCHORS %s:%s no longer reads %r at %s" % (src, r["span"], r["token"], sha[:7]))
        else:
            url, digest, size = PDF_DIGESTS[src]
            if url not in cache:
                txt = None
                try:
                    _st, data = fetch(url, binary=True)
                    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
                        out.append("ANCHORS %s digest/size read differs from the published pin" % src)
                        cache[url] = None
                        continue
                    if not HAS_PDFTOTEXT:
                        txt = ""
                    else:
                        # tempfile honours TMPDIR, so a caller with the scratch drive redirected keeps these
                        # bytes off the root partition; the directory is removed when the read finishes.
                        root = tempfile.mkdtemp(prefix="thermics-")
                        tmp = os.path.join(root, "%s.pdf" % digest[:8])
                        try:
                            with open(tmp, "wb") as fh:
                                fh.write(data)
                            # The same reading order make_anchors.py cuts: no -layout.
                            rc = subprocess.call(["pdftotext", tmp, tmp + ".txt"], timeout=120)
                            if rc != 0:
                                raise IOError("pdftotext exited %d" % rc)
                            txt = open(tmp + ".txt", encoding="utf-8", errors="replace").read()
                        except (OSError, subprocess.SubprocessError) as e:
                            # A failed extraction is an instrument error: named, not filed as a finding
                            # about the source, and not counted as a graded phrase cell either.
                            out.append("ANCHORS %s pdftotext read failed (%s)" % (src, e))
                            txt = None
                        finally:
                            shutil.rmtree(root, ignore_errors=True)
                    cache[url] = txt
                except Exception as e:
                    out.append("ANCHORS fetch failed %s (%s)" % (url, e))
                    cache[url] = None
                    continue
            if cache[url] is None:
                continue
            txt = cache[url]
            if not txt:
                skipped.append(src)
                continue
            want = span_lines(r["span"])
            if want is None:
                if norm(r["token"]) not in norm(txt):
                    out.append("ANCHORS %s text does not contain %r" % (src, r["token"]))
                continue
            # A PDF row that publishes line numbers is graded on those lines, the same way a blob row is:
            # otherwise the table's Line column is decoration and a page reflow passes the gate.
            plines = txt.split("\n")
            got = "\n".join(plines[i - 1] for i in sorted(want) if i <= len(plines))
            if norm(r["token"]) not in norm(got):
                out.append("ANCHORS %s:%s does not read %r at those lines of the pinned extraction"
                           % (src, r["span"], r["token"]))
    return out, skipped


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_NO_REDIRECT = urllib.request.build_opener(_NoRedirect())
UA = {"User-Agent": "thermics-check/1.0"}


def status(url, follow=True):
    """Return (code, location). doi.org answers the followed hop with a 500 often enough to be its own
    failure mode, so a 5xx gets one retry before it is reported as a route read."""
    last = None
    for _ in range(2):
        try:
            opener = urllib.request.build_opener() if follow else _NO_REDIRECT
            with opener.open(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.status, r.headers.get("Location") or r.geturl()
        except urllib.error.HTTPError as e:
            if e.code < 500:
                return e.code, e.headers.get("Location", "")
            last = e
        except Exception as e:
            last = e
    raise RuntimeError("unreadable after retry: %s" % last)


def check_net(files):
    """--net: re-run each route read in CONDITIONS.md 10.1 and each outbound link."""
    out = []
    _, routes = anchor_rows(files["CONDITIONS.md"])
    for url, _method, result in routes or []:
        codes = re.findall(r"\b(\d{3})\b", result)
        want = int(codes[0]) if codes else 200
        try:
            got, _loc = status(url, follow=False)
        except RuntimeError as e:
            out.append("NET %s %s" % (url, e))
            continue
        if got != want:
            out.append("NET %s reads %d un-followed, the record states %d" % (url, got, want))
            continue
        if len(codes) > 1 and codes[-1] != codes[0]:
            try:
                fin, _ = status(url, follow=True)
            except RuntimeError as e:
                out.append("NET %s %s" % (url, e))
                continue
            if fin != int(codes[-1]):
                out.append("NET %s followed reads %d, the record states %d" % (url, fin, int(codes[-1])))
    for f in DOCS:
        for m in re.finditer(r"\]\((https?://[^)\s]+)\)", files[f]):
            url = m.group(1)
            try:
                st, _loc = status(url.split("#")[0])
            except RuntimeError as e:
                out.append("NET link %s %s" % (url, e))
                continue
            if st >= 400:
                out.append("NET link %s reads %d" % (url, st))
    return out


# ---------------------------------------------------------------- selftest

def _drop_row(files, fname, heading, pred):
    body = files[fname]
    head, tail = body.split(heading, 1)
    lines = tail.split("\n")
    for i, l in enumerate(lines):
        if pred(l):
            del lines[i]
            break
    else:
        raise AssertionError("no row under %r in %s" % (heading[:30], fname))
    files[fname] = head + heading + "\n".join(lines)
    return files


def _drop_source(files, fname, source):
    """Remove every anchor-table row for one source, leaving the markers in place."""
    body = files[fname]
    head, rest = body.split(BEGIN, 1)
    region, tail = rest.split(END, 1)
    kept = [l for l in region.split("\n") if not l.startswith("| `%s`" % source)]
    if len(kept) == len(region.split("\n")):
        raise AssertionError("no anchor row for %s" % source)
    files[fname] = head + BEGIN + "\n".join(kept) + END + tail
    return files


def _keep_rows(files, fname, n):
    """Keep only the first n anchor rows of the generated region: a partial cut of the table."""
    body = files[fname]
    head, rest = body.split(BEGIN, 1)
    region, tail = rest.split(END, 1)
    kept, seen = [], 0
    for l in region.split("\n"):
        if l.startswith("| `"):
            seen += 1
            if seen > n:
                continue
        kept.append(l)
    if seen <= n:
        raise AssertionError("region carries %d rows, keeping %d edits nothing" % (seen, n))
    files[fname] = head + BEGIN + "\n".join(kept) + END + tail
    return files


def _sub(files, fname, old, new):
    # A mutation whose subject string is absent edits nothing, and an unevaluated cell reads as a pass.
    if not old:
        raise AssertionError("empty mutation subject for %s" % fname)
    if old not in files[fname]:
        raise AssertionError("no %r in %s" % (old[:40], fname))
    files[fname] = files[fname].replace(old, new, 1)
    return files


def _drop_region(files, fname, heading):
    """Cut one index section: the heading and everything up to the next section heading."""
    body = files[fname]
    i = body.find(heading)
    if i < 0:
        raise AssertionError("no %r in %s" % (heading[:40], fname))
    j = body.find("\n## ", i + len(heading))
    files[fname] = body[:i] + (body[j + 1:] if j >= 0 else "")
    return files


def designation_mutants(files):
    """The designation mutants take their needles from the placement paragraph as it stands, so a pin that
    moves in the record moves the mutation with it instead of leaving a stale literal in this file. The
    needles come from the section, not the whole index, so a figure quoted elsewhere is not what gets cut."""
    body = files.get("README.md", "")
    i = body.find(DESIGNATION_HEADING)
    sec = body[i:] if i >= 0 else body

    def printed(rx, group=1):
        m = re.search(rx, sec)
        return m.group(group) if m else ""

    pin = printed(r"opensi/blob/([0-9a-f]{40})/DESIGNATION\.md")
    digest = printed(r"`([0-9a-f]{64})`")
    nbytes = printed(r"(\d[\d,]*) bytes")
    # One more than the count the placement prints, so the row below cannot become a no-op edit if the record ever
    # reaches a replacement this file was authored against. A no-op leaves the bytes unchanged and the cell silent.
    nbytes_next = format(int(nbytes.replace(",", "")) + 1, ",")
    tip = designation_tip()
    if tip is None:
        raise SystemExit("the designation record at %s gives no readable head, so the pin mutation below has no "
                         "second commit to retarget to" % OPENS_AT)
    if tip == pin:
        raise SystemExit("DESIGNATION.md's writer commit is the designation record's head (%s), so the pin mutation "
                         "below retypes nothing and grades nothing" % tip[:12])
    return [
        ("DESIGNATION", "delete the placement section from README.md",
         lambda f: _drop_region(f, "README.md", DESIGNATION_HEADING), ["carries no route"]),
        ("DESIGNATION", "print a commit the designation record does not have",
         lambda f: _sub(f, "README.md", pin, "0" * 40), ["blob-pinned route"]),
        ("DESIGNATION", "route the designation at the record repository's head instead of the commit that wrote it",
         lambda f: _sub(f, "README.md", pin, tip), ["blob-pinned route"]),
        ("DESIGNATION", "alter the printed DESIGNATION.md digest",
         lambda f: _sub(f, "README.md", digest, hashlib.sha256(b"designation").hexdigest()),
         ["does not print the SHA-256"]),
        ("DESIGNATION", "age the printed DESIGNATION.md byte count",
         lambda f: _sub(f, "README.md", "%s bytes" % nbytes, "%s bytes" % nbytes_next), ["bytes at commit"]),
        ("DESIGNATION", "plant a Hub page route in place of the Hub root route",
         lambda f: _sub(f, "README.md", "spaces/wpwakanda/opensi)", "spaces/wpwakanda/opensi/conditions.html)"),
         ["Hub page route"]),
        ("DESIGNATION", "turn the non-exclusion bound into an exclusion",
         lambda f: _sub(f, "README.md", "is not contested here", "is reserved to this estate alone"),
         ["does not carry the sentence"]),
        ("DESIGNATION", "claim the conventional labels instead of disclaiming them",
         lambda f: _sub(f, "README.md", "since all seven resolve to third parties",
                        "since the estate holds all seven of them"),
         ["does not carry the sentence"]),
        ("DESIGNATION", "drop the record relation and leave the routes standing",
         lambda f: _sub(f, "README.md", "Open SI names the substrate class those", "Open SI is the estate's"),
         ["does not carry the sentence"]),
    ]


def _cite(files, fname, name):
    """The first citation one document prints for a prose name, as (literal, span), the literal carrying its backticks.

    The generated region is cut out of CONDITIONS.md first, because a citation inside it belongs to a table row and
    not to the prose the ANCHORS cell reads paragraph by paragraph. A subject that keeps the backticks cannot match a
    citation-shaped substring of a longer word, and the replacement is built the same way so the edit leaves a
    citation the cell reads rather than bare text.
    """
    body = files.get(fname)
    if body is None:
        raise SystemExit("ANCHORS the record carries no %s, so the citation mutant has no document to read a "
                         "citation from" % fname)
    if BEGIN in body and END in body:
        body = body.split(BEGIN, 1)[0] + body.split(END, 1)[-1]
    m = re.search(r"`%s:(\d{1,4}(?:-\d{1,4})?)`" % re.escape(name), body)
    if m is None:
        raise SystemExit("ANCHORS %s cites no line of %s, so the citation mutant has no subject to edit"
                         % (fname, name))
    return m.group(0), m.group(1)


def anchor_mutants(files):
    """The three ANCHORS citation rows, whose subjects and replacements are read from the record rather than typed.

    A re-cut moves a table row and the prose citation together: make_anchors.py renumbers a row when the source
    advance renumbers a passage, and the document that cites the line moves with it. A subject typed against one
    re-cut stops matching, the row reports that it could not be applied, and the selftest fails for a reason that has
    nothing to do with the cell it grades. Each row here reads the first citation its document prints for a named
    source and changes one part of that citation, so the replacement differs from the subject in exactly the part the
    cell reads: the line for the coverage row, the name for the other two.
    """
    body = files["CONDITIONS.md"]
    rows, _routes = anchor_rows(body)
    if rows is None:
        raise SystemExit("ANCHORS CONDITIONS.md carries no %s markers, so the citation mutants have no table to read "
                         "a covered line from" % BEGIN)
    neuronance, qlbm = "neuronance README", "QLBM README"
    src = ALIAS[neuronance]
    covered = set()
    for r in rows:
        if r["source"] == src:
            lines = span_lines(r["span"])
            if lines:
                covered |= lines
    if not covered:
        raise SystemExit("ANCHORS the table carries no line-numbered row for %s, so every citation to it is covered "
                         "and no line this mutant names can be uncovered" % src)
    # One past the greatest line the table covers. check_anchors reads a citation as 1 to 4 digits, so a replacement
    # past that is not read as a citation at all and the row would report a miss it did not earn.
    uncovered = max(covered) + 1
    if uncovered > 9999:
        raise SystemExit("ANCHORS the table covers line %d for %s, so one past it is five digits and the citation "
                         "grammar reads at most four; the mutant would name no citation" % (max(covered), src))
    moved, _ = _cite(files, "CONDITIONS.md", neuronance)
    bare, bare_span = _cite(files, "PATHWAY.md", neuronance)
    unknown, unknown_span = _cite(files, "STATUS.md", qlbm)
    # The ambiguous name is the base of the source path the table carries, which is the form check_anchors reads as
    # unqualified. The unknown name is invented by the mutation: no table source can name a source the alias table
    # does not carry, so only the span is read.
    base = src.split(":")[1]
    return [
        ("ANCHORS", "move a neuronance citation to a line the table does not carry",
         lambda f: _sub(f, "CONDITIONS.md", moved, "`%s:%d`" % (neuronance, uncovered)), ["no 10 row covers"]),
        ("ANCHORS", "make a source name ambiguous",
         lambda f: _sub(f, "PATHWAY.md", bare, "`%s:%s`" % (base, bare_span)), ["unqualified source name"]),
        ("ANCHORS", "cite a source the alias table does not know",
         lambda f: _sub(f, "STATUS.md", unknown, "`otherrepo README:%s`" % unknown_span), ["unknown source"]),
    ]


MUTANTS = [
    ("FILES", "delete PATHWAY.md from the inventory read",
     lambda f: {k: v for k, v in f.items() if k != "PATHWAY.md"}, ["FILES missing PATHWAY.md"]),
    ("FILES", "add a file the record does not list",
     lambda f: dict(f, **{"NOTES.md": "scratch"}), ["FILES unexpected NOTES.md"]),
    ("PRIVATE", "write a local build path into STATUS.md",
     lambda f: _sub(f, "STATUS.md", "## 5. Reproducing", "/home/baba/tmp ## 5. Reproducing"), ["PRIVATE"]),
    ("PRIVATE", "write the disused middle name form into README.md",
     lambda f: _sub(f, "README.md", "Author: Babatope Afolabi", "Author: Babatope Yishai Afolabi"), ["PRIVATE"]),
    ("MONEY", "put a price into TAXONOMY.md",
     lambda f: _sub(f, "TAXONOMY.md", "## 7. Licensing posture", "Tier seats are $1200 per month.\n\n## 7. Licensing posture"),
     ["MONEY"]),
    ("NAME", "break the ORCID agreement between LICENSE and CITATION.bib",
     lambda f: _sub(f, "CITATION.bib", "0009-0002-9146-2587", "0009-0001-1111-2222"), ["NAME"]),
    ("NAME", "drop the author line from PATHWAY.md",
     lambda f: _sub(f, "PATHWAY.md", "Author: Babatope Afolabi", "Author: Somebody Else"), ["NAME"]),
    ("ANCHORS", "delete every row for one cited source",
     lambda f: _drop_source(f, "CONDITIONS.md", "neuronance:README.md"), ["no 10 row covers"]),
    ("ANCHORS", "cut the generated region short of the 80 rows make_anchors.py emits",
     lambda f: _keep_rows(f, "CONDITIONS.md", 20), ["ANCHORS only"]),
    ("ANCHORS", "drop a citation from the generator without re-cutting the region",
     lambda f: _sub(f, "make_anchors.py", '    ("delineations/08", "165", "trademark"),\n', ""),
     ["ROWS carries"]),
    ("ANCHORS", "publish a source path the generator cannot fetch",
     lambda f: _sub(f, "CONDITIONS.md", "| `physics-of-intelligence:delineations/08-the-three-senses-of-phase-lock.md` |",
                    "| `physics-of-intelligence:delineations/08` |"),
     ["ANCHORS table source"]),
    ("COUNTS", "remove one condition row from README.md 2",
     lambda f: _drop_row(f, "README.md", "## 2. The conditions", lambda l: l.startswith("| C-1 |")), ["COUNTS"]),
    ("COUNTS", "remove one rung from the PATHWAY.md ladder",
     lambda f: _drop_row(f, "PATHWAY.md", "## 2. The ladder", lambda l: l.startswith("| Wave 7 |")), ["COUNTS"]),
    ("LINKS", "point a relative link at a file the record does not carry",
     lambda f: _sub(f, "CONDITIONS.md", "](README.md)", "](PATENTS.md)"), ["has no file in the record"]),
    ("LINKS", "unpin a blob link",
     lambda f: _sub(f, "CONDITIONS.md", "physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30",
                    "physics-of-intelligence/blob/main"), ["unpinned blob path"]),
    ("ROUTES", "point at a section that has no heading",
     lambda f: _sub(f, "CONDITIONS.md", "`TAXONOMY.md` §4", "`TAXONOMY.md` §77"), ["no heading"]),
    ("ROUTES", "make the two command blocks disagree",
     lambda f: _sub(f, "STATUS.md", "--anchors  # fetch each cited blob", "--anchorsx  # fetch each cited blob"),
     ["command blocks differ"]),
    ("DATES", "date a read to a day the record never read",
     lambda f: _sub(f, "STATUS.md", "14 December 2026", "3 November 2026"), ["DATES"]),
    ("DATES", "move the LICENSE designation off the read date",
     lambda f: _sub(f, "LICENSE", "Designation 2026-12-14", "Designation 2026-12-01"), ["designates"]),
]


PROSE = DOCS + ["CITATION.bib", "LICENSE"]


def load():
    return {f: open(os.path.join(HERE, f), encoding="utf-8").read() for f in FILES if os.path.exists(os.path.join(HERE, f))}


def run(cells, files):
    findings = []
    for name, fn in cells:
        findings += fn(files)
    return findings


def selftest(files, edits=None):
    out = []
    if edits is None:
        edits = MUTANTS + designation_mutants(files) + anchor_mutants(files)
    for cell, label, mutate, expect in edits:
        probe = dict((k, v) for k, v in files.items())
        try:
            probe = mutate(probe)
        except Exception as e:
            out.append("SELFTEST %s: %s could not be applied (%s)" % (cell, label, e))
            continue
        if probe == files:
            out.append("SELFTEST %s: %s edited nothing, so the cell was never graded" % (cell, label))
            continue
        fn = dict(CELLS)[cell]
        try:
            got = fn(probe)
        except Exception as e:
            out.append("SELFTEST %s: %s made %s raise %r" % (cell, label, cell, e))
            continue
        hit = [g for g in got if any(tok in g for tok in expect)]
        if not hit:
            out.append("SELFTEST %s: %s did not fire (%s expected %s, read %s)"
                       % (cell, label, cell, expect, got[:2]))
        else:
            print("  ok  %-8s %-58s -> %s" % (cell, label, hit[0][:78]))
    return out


def manifest():
    for f in FILES:
        p = os.path.join(HERE, f)
        if not os.path.exists(p):
            print("%-16s MISSING" % f)
            continue
        b = open(p, "rb").read()
        print("%-16s %8d %s" % (f, len(b), hashlib.sha256(b).hexdigest()))


def main():
    argv = sys.argv[1:]
    if "--manifest" in argv:
        manifest()
        return 0
    files = load()
    findings = run(CELLS, files)
    for f in findings:
        print("FAIL " + f)
    print("%d offline findings over %d files" % (len(findings), len(files)))
    rc = 1 if findings else 0
    if "--anchors" in argv:
        got, skipped = check_fetch(files)
        for g in got:
            print("FAIL " + g)
        for s in skipped:
            print("SKIP phrase cell not graded for %s (%s)"
                  % (s, "pdftotext absent on this host" if not HAS_PDFTOTEXT else "empty extraction"))
        print("%d anchor rows fetched, %d phrase cells skipped" % (len(anchor_rows(files["CONDITIONS.md"])[0] or []), len(skipped)))
        rc = rc or (1 if got else 0)
    if "--net" in argv:
        got = check_net(files)
        for g in got:
            print("FAIL " + g)
        print("%d net findings" % len(got))
        rc = rc or (1 if got else 0)
    if "--selftest" in argv:
        print("mutants:")
        edits = MUTANTS + designation_mutants(files) + anchor_mutants(files)
        got = selftest(files, edits)
        for g in got:
            print("FAIL " + g)
        print("%d of %d mutants fired" % (len(edits) - len(got), len(edits)))
        rc = rc or (1 if got else 0)
    return rc


if __name__ == "__main__":
    sys.exit(main())
