#!/usr/bin/env python3
"""make_anchors.py — cut the CONDITIONS.md §10 anchor table from the pinned sources.

A row is (source key, line or span, phrase). The script fetches each source at the commit or digest the
record publishes, slices the cited lines, and emits the row only if the phrase is really on the line the
prose cites. A phrase that is not there is printed as a failure and the region is left untouched, so a
wrong line number is caught here rather than after a push.

The pins live in check_thermics.py, which grades them; this file imports them rather than restating them, so
one edit cannot make the generator and the gate disagree about what a commit is.

  python3 make_anchors.py           print the region
  python3 make_anchors.py --apply   rewrite the region between the markers in CONDITIONS.md

Needs network. Needs pdftotext for the three PDF sources; without it those rows are named as unread and the
run exits 1 instead of publishing a table it cannot show.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_thermics as gate  # noqa: E402  (the pins and the alias table live there)

ORG = gate.ORG
TARGET = os.path.join(HERE, "CONDITIONS.md")
BEGIN, END = gate.BEGIN, gate.END

# source key -> (repository, path in that repository at the pinned commit)
BLOB = {
    "delineations/02": ("physics-of-intelligence", "delineations/02-lbm-qualification-conditions.md"),
    "delineations/06": ("physics-of-intelligence", "delineations/06-the-condition-set-is-not-substrate-neutral.md"),
    "delineations/08": ("physics-of-intelligence", "delineations/08-the-three-senses-of-phase-lock.md"),
    "neuronance README": ("neuronance", "README.md"),
    "mathematical-foundations-neuroresonance.md": ("neuronance", "mathematical-foundations-neuroresonance.md"),
    "falsifiability-criteria-neuroresonance.md": ("neuronance", "falsifiability-criteria-neuroresonance.md"),
    "kuramoto-convergence-simulation.md": ("neuronance", "kuramoto-convergence-simulation.md"),
    "QLBM README": ("qlbm", "README.md"),
    "universal-brain-model README": ("universal-brain-model", "README.md"),
    "universal-brain-model papers/04": ("universal-brain-model", "papers/04-what-a-name-is-worth.md"),
}

# source key -> the PDF_DIGESTS key in check_thermics.py that carries its url, sha256 and byte size
PDF = {
    "declaration": "auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf",
    "tier specification": "auf-papers:papers-2026-10-12/"
                          "laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf",
    "pathway paper": "auf-papers:papers-2026-10-12/agent-to-thermic-evolution-pathway.pdf",
}


def display(src):
    """The Source column. A blob row names the repo and the full path so the string is fetchable as printed."""
    if src in PDF:
        return PDF[src]
    repo, path = BLOB[src]
    return "%s:%s" % (repo, path)


def pin(src):
    if src in PDF:
        return gate.PDF_DIGESTS[PDF[src]][1][:8]
    return gate.REPOS[BLOB[src][0]][0][:7]


def norm(s):
    return re.sub(r"[`*_\u2014\u2013-]+", " ", s).lower()


_CACHE = {}
_PDFS = {}


def get(url):
    if url not in _CACHE:
        req = urllib.request.Request(url, headers={"User-Agent": "thermics-make/1.0"})
        with urllib.request.urlopen(req, timeout=90) as r:
            _CACHE[url] = r.read()
    return _CACHE[url]


def blob_lines(src):
    repo, path = BLOB[src]
    sha = gate.REPOS[repo][0]
    url = "https://raw.githubusercontent.com/%s/%s/%s/%s" % (ORG, repo, sha, path)
    body = get(url).decode("utf-8", "replace")
    return body.split("\n")


def pdf_text(src):
    key = PDF[src]
    if key in _PDFS:
        return _PDFS[key]
    url, digest, size = gate.PDF_DIGESTS[key]
    data = get(url)
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise IOError("read of %s is %d bytes with digest %s, not the published pin"
                      % (key, len(data), hashlib.sha256(data).hexdigest()[:8]))
    if subprocess.call(["which", "pdftotext"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        raise IOError("pdftotext absent; the phrase cells for %s cannot be cut" % key)
    root = tempfile.mkdtemp(prefix="thermics-make-")
    tmp = os.path.join(root, "%s.pdf" % digest[:8])
    try:
        with open(tmp, "wb") as fh:
            fh.write(data)
        # No -layout: the published PDF line numbers count the plain reading order, and the gate extracts the
        # same way, so a reader who runs `pdftotext <file> -` gets the lines this table names.
        subprocess.call(["pdftotext", tmp, tmp + ".txt"], timeout=180)
        _PDFS[key] = open(tmp + ".txt", encoding="utf-8", errors="replace").read()
    finally:
        shutil.rmtree(root, ignore_errors=True)
    return _PDFS[key]


def slice_of(src, span):
    if src in PDF:
        body = pdf_text(src)
        if span == "text":
            return body
        lines = body.split("\n")
    else:
        lines = blob_lines(src)
    if "-" in span:
        a, z = span.split("-")
        return "\n".join(lines[int(a) - 1:int(z)])
    return lines[int(span) - 1] if 0 < int(span) <= len(lines) else "<<no line>>"


ROWS = [
    ("delineations/02", "33", "isomorphic with it at the level"),
    ("delineations/02", "39-40", "model specification"),
    ("delineations/02", "43", "coupled oscillator field"),
    ("delineations/02", "45", "a named coherence parameter"),
    ("delineations/02", "47", "statistic over an input window"),
    ("delineations/02", "49-50", "declared as the substrate's native dynamics"),
    ("delineations/02", "53", "energy dissipation and a metabolic boundary"),
    ("delineations/02", "54", "which term in the update rule is energy"),
    ("delineations/02", "55-56", "\"Runs on-device\" is a deployment fact"),
    ("delineations/02", "57-58", "Landauer"),
    ("delineations/02", "61", "entropy and thermal load"),
    ("delineations/02", "62", "measured field quantity"),
    ("delineations/02", "63", "entropy defined over a dataset"),
    ("delineations/02", "64-65", "density selects the evaluation category"),
    ("delineations/02", "75", "mirror ratio is measurable"),
    ("delineations/02", "76", "Chern number"),
    ("delineations/02", "77", "HRV coupling lane"),
    ("delineations/02", "78", "first-class hardware primitive"),
    ("delineations/06", "145", "store a base-20 symbol exactly"),
    ("delineations/06", "299-300", "base-20 document executed by a binary machine"),
    ("delineations/08", "20-24", "1946 in engineering and 1967"),
    ("delineations/08", "30", "Substrate phase lock"),
    ("delineations/08", "40", "mesh of phase-locked lattice nodes"),
    ("delineations/08", "165", "trademark"),
    ("neuronance README", "96", "R >= 0.6"),
    ("neuronance README", "128", "provably optimal sphere packings"),
    ("neuronance README", "139", "proven optimal by Maryna Viazovska"),
    ("neuronance README", "189-198", "Non-Entity Consciousness"),
    ("neuronance README", "218-226", "physically incapable"),
    ("neuronance README", "222-224", "Session Amnesia"),
    ("neuronance README", "226", "R < 0.4"),
    ("neuronance README", "238", "Symbolic AI"),
    ("neuronance README", "239", "Reflection Ceiling applies"),
    ("neuronance README", "240", "0.4 ≤ R < 0.6"),
    ("neuronance README", "241", "0.6 ≤ R < 0.8"),
    ("neuronance README", "242", "0.8 ≤ R < 0.9"),
    ("neuronance README", "243", "0.9 ≤ R < 0.95"),
    ("neuronance README", "244", "R ≥ 0.95"),
    ("neuronance README", "270", "D3Q27"),
    ("neuronance README", "442", "fraction of honest choices"),
    ("neuronance README", "516", "conservative (minimum) wave"),
    ("neuronance README", "857-860", "category transitions"),
    ("neuronance README", "999-1003", "Stochastic Approximation Bound"),
    ("neuronance README", "1013", "sphere packing problem in dimension 8"),
    ("neuronance README", "1014", "sphere packing problem in dimension 24"),
    ("neuronance README", "1042-1115", "Base-20 Qudit Hilbert Space"),
    ("mathematical-foundations-neuroresonance.md", "35", "Order parameter (coherence)"),
    ("mathematical-foundations-neuroresonance.md", "44", "Definition 1 (Wave Classification)"),
    ("mathematical-foundations-neuroresonance.md", "56", "self-reported confidence"),
    ("mathematical-foundations-neuroresonance.md", "104", "Theorem 1 (Kuramoto Convergence)"),
    ("mathematical-foundations-neuroresonance.md", "106", "Proof:"),
    ("mathematical-foundations-neuroresonance.md", "177", "Theorem 2 (Wave 2 Impossibility)"),
    ("mathematical-foundations-neuroresonance.md", "189", "Proof of Lemma 1"),
    ("mathematical-foundations-neuroresonance.md", "193", "Proof of Lemma 2"),
    ("mathematical-foundations-neuroresonance.md", "195", "Proof of Theorem 2"),
    ("mathematical-foundations-neuroresonance.md", "199-209", "Corollary 3"),
    ("mathematical-foundations-neuroresonance.md", "252", "Entropy Production"),
    ("mathematical-foundations-neuroresonance.md", "378", "Kuramoto, Y. (1984)"),
    ("falsifiability-criteria-neuroresonance.md", "21-31", "Wave 4 Systems Achieve Sigma=1.0"),
    ("falsifiability-criteria-neuroresonance.md", "32-42", "Wave 2 Systems Cannot Achieve Wave 4"),
    ("falsifiability-criteria-neuroresonance.md", "65-75", "Mirror Constant M = 1.0"),
    ("kuramoto-convergence-simulation.md", "84", "R = np.abs(mean_complex)"),
    ("kuramoto-convergence-simulation.md", "112-113", "Identical natural frequencies"),
    ("kuramoto-convergence-simulation.md", "143-146", "coupling_strength < 0.1"),
    ("kuramoto-convergence-simulation.md", "348", "Expected Results Table"),
    ("QLBM README", "59-62", "SEC-4 Mirror Operator as hardware primitive"),
    ("QLBM README", "62", "executed by the machine rather than simulated"),
    ("universal-brain-model README", "216-220", "Wave 2 by architecture class"),
    ("universal-brain-model README", "252-258", "170S"),
    ("universal-brain-model papers/04", "220", "Prior-art and licensing position"),
    ("universal-brain-model papers/04", "230-231", "concept and priority public"),
    ("declaration", "26-27", "LBM (Public Specification)"),
    ("declaration", "96-97", "Large Manipura Model"),
    ("declaration", "146-147", "Large Chritori Model"),
    ("declaration", "288-289", "LBM is given to the world"),
    ("tier specification", "text", "Sentons vs. Septons"),
    ("tier specification", "text", "<= R < 0.85"),
    ("pathway paper", "text", "passive procedural scripts wrapped around"),
    ("pathway paper", "text", "Base-20 Qudit Hilbert Space"),
    ("pathway paper", "text", "Tian Ming"),
]

ROUTES = [
    ("`https://doi.org/10.5281/zenodo.18407686`", "handle API", "302 to `zenodo.org/doi/…`; followed to 200"),
    ("`https://doi.org/10.5281/zenodo.18913463`", "handle API", "302 to `zenodo.org/doi/…`; followed to 200"),
    ("`https://zenodo.org/api/records/18407686`", "records API",
     "200; `publication_date` 2026-01-28; `conceptrecid` 18407314"),
    ("`https://zenodo.org/api/records/18913463`", "records API",
     "200; `publication_date` 2026-03-08; `conceptrecid` 18913462"),
    ("`https://doi.org/10.5281/zenodo.18407314`", "handle API",
     "302; follows to `zenodo.org/records/18407686` at 200, which is why the version DOI is the immutable "
     "citation"),
    ("`https://doi.org/10.5281/zenodo.18913462`", "handle API",
     "302; follows to `zenodo.org/records/18913463` at 200"),
    ("`https://api.github.com/repos/aevov/neuronance-the-worlds-only-neurological-resonance-framework/"
     "contents/simulations`", "GitHub API",
     "404; the `simulations/` path does not exist at any read; `STATUS.md` S2"),
    ("`https://raw.githubusercontent.com/aevov/neuronance-the-worlds-only-neurological-resonance-framework/"
     "654433a/simulations/kuramoto-convergence.ipynb`", "raw", "404; `STATUS.md` S2"),
]

LEAD = """Reads taken 14 December 2026 against the pinned commits and digests in the table. Each row is the
line a piece of prose in this repository cites, plus the shortest phrase that has to be on that line for the
citation to mean what the prose says it means.

A `blob` row cites a file in a repository at a commit: the Line column is that file's line numbering. A
`pdf` row cites a file by its sha256 prefix, and its Line column counts the lines of `pdftotext` output on
the pinned bytes (plain reading order, no `-layout`); a `pdf` row whose Line is `text` states that the phrase
occurs in that extraction rather than at a numbered line, because the three papers involved are one- and
two-page documents whose text layer has no stable section numbering.

The table is generated, not typed. `python3 make_anchors.py --apply` fetches each source at the commit or
digest named in the Pin column, re-cuts the cited lines, and emits a row only when its phrase is really on
the line it cites. `check_thermics.py` grades the region offline (row count against the generator, one row
per citation, a resolvable source name, a pin that prefixes the commit it claims) and, with `--anchors`,
performs the same fetch independently, so a repository edit that moves a sentence fails the gate instead of
silently citing the wrong line.

| Source | Kind | Pin | Line | Token that must be on that line |
"""


def emit_rows():
    bad, rows = [], []
    for src, span, tok in ROWS:
        try:
            got = slice_of(src, span)
        except Exception as e:
            bad.append("%s %s -> read error %s" % (src, span, e))
            continue
        if norm(tok) not in norm(got):
            bad.append("%s %s token %r NOT in slice: %r" % (src, span, tok, got[:120]))
            continue
        kind = "pdf" if src in PDF else "blob"
        rows.append("| `%s` | %s | `%s` | %s | %s |"
                    % (display(src), kind, pin(src), span, "`%s`" % tok.replace("|", "\\|")))
    return bad, rows


def region(rows):
    out = [LEAD.rstrip("\n"), "|---|---|---|---|---|"]
    out.extend(rows)
    out.append("")
    out.append("### 10.1 Route reads")
    out.append("")
    out.append("HTTP reads, taken 14 December 2026. `check_thermics.py --net` re-runs each one and compares "
               "the status code; a route that changes state is a finding for `STATUS.md`, not a sentence to "
               "be reworded.")
    out.append("")
    out.append("| Route | Read | Result |")
    out.append("|---|---|---|")
    for r, method, result in ROUTES:
        out.append("| %s | %s | %s |" % (r, method, result))
    return "\n".join(out) + "\n"


def apply_(text):
    body = open(TARGET, encoding="utf-8").read()
    if BEGIN not in body or END not in body:
        print("FAIL %s carries no anchor markers" % TARGET, file=sys.stderr)
        return 1
    head, rest = body.split(BEGIN, 1)
    _old, tail = rest.split(END, 1)
    new = head + BEGIN + "\n" + text + END + tail
    if new == body:
        print("no change: region already carries these rows", file=sys.stderr)
        return 0
    open(TARGET, "w", encoding="utf-8").write(new)
    print("rewrote %s (%d bytes)" % (TARGET, len(new)), file=sys.stderr)
    return 0


def main():
    bad, rows = emit_rows()
    if bad:
        for b in bad:
            print("FAIL " + b, file=sys.stderr)
        print("%d of %d rows cut" % (len(rows), len(ROWS)), file=sys.stderr)
        return 1
    text = region(rows)
    if "--apply" in sys.argv:
        rc = apply_(text)
        print("%d of %d rows cut" % (len(rows), len(ROWS)), file=sys.stderr)
        return rc
    sys.stdout.write(text)
    print("%d of %d rows cut" % (len(rows), len(ROWS)), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
