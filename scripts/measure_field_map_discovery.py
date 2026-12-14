#!/usr/bin/env python3
"""Zero-cost measurement of how the Field Vocabulary Map is reached (2026-12-15).

Standard library only. Checks the agent surfaces, the page's structured data, the PDF, the Zenodo,
DataCite and OpenAlex records, and prints the browser queries a person runs by hand. Every check
exits 0 when it passes and 1 otherwise, so the script doubles as a gate.

  python scripts/measure_field_map_discovery.py --check-markdown [--base-url https://ilang.ai]
  python scripts/measure_field_map_discovery.py --check-lookup   [--base-url https://ilang.ai] [--mcp https://mcp.ilang.ai/mcp]
  python scripts/measure_field_map_discovery.py --check-schema-and-pdf [--base-url https://ilang.ai]
  python scripts/measure_field_map_discovery.py --check-hygiene [paths...]   (defaults to this repository's content and layouts)
  python scripts/measure_field_map_discovery.py --records [--doi 10.5281/zenodo.25202311]
  python scripts/measure_field_map_discovery.py --queries            (prints the 12 non-personalized browser URLs)
  python scripts/measure_field_map_discovery.py --tsv DAY            (prints one TSV line per automated observation)
"""
import argparse, json, os, re, sys, urllib.request, urllib.parse, urllib.error

PAGE = "/research/protocol/field-map/"
TERMS = ["hallucination", "CoT faithfulness", "sycophancy", "goal drift", "commitment drift", "reward tampering",
         "rollback", "AI control", "scalable oversight", "PRM", "AGENTS.md", "instruction hierarchy"]
QUERIES = [
    "site:ilang.ai/research/protocol/field-map",
    "LLM agent failure control vocabulary hallucination sycophancy goal drift",
    "LLM agent hallucination CoT faithfulness sycophancy runtime protocol",
    "chain-of-thought faithfulness deterministic checker inferred verified LLM",
    "LLM sycophancy per-claim verification user opinion agent protocol",
    "language model agent goal drift commitment drift binding drift",
    "specification gaming reward hacking written rubric LLM agents",
    "LLM agent self-correction state rollback wrong logic across runs",
    "AI control trusted untrusted models measured conformance runtime",
    "scalable oversight irreversible actions human deferral LLM agents",
    "LLM-as-a-judge process supervision deterministic verification runtime",
    "Constitutional AI OpenAI Model Spec AGENTS.md runtime check",
]
UA = {"User-Agent": "ilang-research-measure/1.0 (+https://ilang.ai/research/)"}


def get(url, headers=None, data=None, timeout=40):
    req = urllib.request.Request(url, headers=dict(UA, **(headers or {})), data=data, method="POST" if data else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()
    except Exception as e:  # network
        return 0, {}, str(e).encode()


def report(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    return 0 if ok else 1


def check_markdown(base):
    fails = 0
    st, hd, body = get(base + PAGE + "index.md")
    text = body.decode("utf-8", "replace")
    fails += report(st == 200 and text.lstrip().startswith("# "), f"{PAGE}index.md status {st}, starts with heading: {text.lstrip()[:30]!r}")
    fails += report("noindex" in (hd.get("x-robots-tag") or hd.get("X-Robots-Tag") or "").lower(), "index.md carries X-Robots-Tag noindex")
    fails += report(text.count("10.5281/zenodo.") >= 6, f"index.md names the canon DOIs ({text.count('10.5281/zenodo.')} occurrences)")
    st2, hd2, body2 = get(base + PAGE, headers={"Accept": "text/markdown"})
    ct = (hd2.get("Content-Type") or hd2.get("content-type") or "")
    t2 = body2.decode("utf-8", "replace")
    fails += report(st2 == 200 and ct.startswith("text/markdown") and "# Field Vocabulary Map" in t2, f"Accept: text/markdown on {PAGE} -> {st2} {ct}")
    st3, hd3, body3 = get(base + PAGE, headers={"Accept": "text/html"})
    fails += report(st3 == 200 and (hd3.get("Content-Type") or hd3.get("content-type") or "").startswith("text/html"), "Accept: text/html still returns HTML")
    return fails


def check_lookup(base, mcp):
    fails = 0
    for t in TERMS:
        st, _, body = get(base + "/api/agent/lookup?q=" + urllib.parse.quote(t))
        try:
            j = json.loads(body)
        except Exception:
            j = {}
        hit = (not j.get("not_found", True)) and any("field-map" in (m.get("source_url") or "") for m in j.get("matches", []))
        fails += report(hit, f"REST lookup {t!r}: not_found={j.get('not_found')} field-map hit={hit}")
    if mcp:
        for t in ["sycophancy", "commitment drift", "goal drift"]:
            payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "ilang_lookup", "arguments": {"q": t}}}).encode()
            st, _, body = get(mcp, headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}, data=payload)
            raw = body.decode("utf-8", "replace")
            m = re.search(r"data: (\{.*\})", raw)
            try:
                j = json.loads(m.group(1) if m else raw)
                sc = j["result"].get("structuredContent") or json.loads(j["result"]["content"][0]["text"])
                hit = (not sc.get("not_found")) and any("field-map" in (x.get("source_url") or "") for x in sc.get("matches", []))
            except Exception:
                hit = False
            fails += report(hit, f"MCP ilang_lookup {t!r}: field-map hit={hit}")
    return fails


def check_schema_and_pdf(base):
    fails = 0
    st, _, body = get(base + PAGE)
    h = body.decode("utf-8", "replace")
    blocks = re.findall(r'<script type=["\']?application/ld\+json["\']?>(.*?)</script>', h, re.S)
    types = {}
    for b in blocks:
        try:
            j = json.loads(b)
        except Exception as e:
            fails += report(False, f"JSON-LD block does not parse: {e}")
            continue
        types[j.get("@type")] = j
    fails += report("DefinedTermSet" in types and types["DefinedTermSet"].get("@id", "").endswith("#term-set"), "DefinedTermSet present with #term-set @id")
    fails += report("TechArticle" in types and types["TechArticle"].get("about", {}).get("@id", "").endswith("#term-set"), "TechArticle about -> #term-set")
    ids = [j.get("@id") for j in types.values() if j.get("@id")]
    fails += report(len(ids) == len(set(ids)), f"no @id collision among {ids}")
    if "DefinedTermSet" in types:
        d = types["DefinedTermSet"]["hasDefinedTerm"]
        fails += report(all(x.get("alternateName") and x.get("subjectOf") for x in d), f"every DefinedTerm has alternateName and subjectOf ({len(d)} terms)")
    cites = [c.get("identifier", "") for c in types.get("TechArticle", {}).get("citation", [])]
    fails += report(sum(1 for c in cites if "zenodo" in c) >= 6, f"TechArticle cites {sum(1 for c in cites if 'zenodo' in c)} canon DOIs")
    pdf_url = re.search(r'name=["\']?citation_pdf_url["\']? content=["\']?([^"\'\s>]+)', h)
    fails += report(bool(pdf_url) and pdf_url.group(1) == base + PAGE + "field-map.pdf" and "citation_title" in h, f"Highwire citation tags present, citation_pdf_url {pdf_url.group(1) if pdf_url else None}")
    img = re.search(r'property=["\']?og:image["\']? content=["\']?([^"\'\s>]+)', h)
    fails += report(bool(img) and img.group(1).endswith("field-map-1200x630.png"), f"og:image {img.group(1) if img else None}")
    st2, hd2, body2 = get(base + PAGE + "field-map.pdf")
    fails += report(st2 == 200 and body2[:5] == b"%PDF-", f"field-map.pdf status {st2}, {len(body2)} bytes")
    for p in ["protocol/agent-input/", "datasets/judgment-layer-audit/", "papers/ai-hallucination/"]:
        st3, _, b3 = get(base + "/research/" + p)
        fails += report(st3 == 200 and "field-map/#" in b3.decode("utf-8", "replace"), f"backlink from /research/{p}")
    return fails


def check_hygiene(paths):
    """Em and en dashes, a spaced double hyphen used as a dash, HTML entity leaks, the old brand spelling and the China
    mirror, in the files this work wrote. Front matter rules, table rules, HTML comments and CSS custom properties are not dashes."""
    fails = 0
    bad = re.compile("[\u2014\u2013]| -- |&rsquo;|&lsquo;|&ldquo;|&rdquo;|I-Lang|ilang\\.cn")
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, _, fs in os.walk(p):
                files += [os.path.join(root, f) for f in fs if f.endswith((".md", ".html", ".txt", ".json", ".yml"))]
        else:
            files.append(p)
    for f in files:
        try:
            t = open(f, encoding="utf-8").read()
        except Exception:
            continue
        for i, line in enumerate(t.splitlines(), 1):
            m = bad.search(line)
            if not m:
                continue
            if m.group(0) == "I-Lang" and ("Conformance Results" in line or "Machine Layer" in line or "amazon.com" in line or "ref-0" in line):
                continue  # published titles that carry the old spelling as their name
            fails += 1
            print(f"FAIL {f}:{i}: {m.group(0)!r} in {line.strip()[:100]}")
    print(("ok   " if not fails else "FAIL ") + f"hygiene over {len(files)} files: {fails} findings")
    return 1 if fails else 0


def records(doi):
    out = {}
    st, _, b = get(f"https://zenodo.org/api/records/{doi.split('.')[-1]}")
    try:
        j = json.loads(b); out["zenodo"] = {"version": j["metadata"].get("version"), "stats": j.get("stats")}
    except Exception:
        out["zenodo"] = {"status": st}
    st, _, b = get(f"https://api.datacite.org/dois/{doi}")
    try:
        a = json.loads(b)["data"]["attributes"]
        out["datacite"] = {"type": a["types"]["resourceTypeGeneral"], "cites": sum(1 for r in a.get("relatedIdentifiers", []) if r.get("relationType") == "Cites"), "citationCount": a.get("citationCount"), "viewCount": a.get("viewCount")}
    except Exception:
        out["datacite"] = {"status": st}
    st, _, b = get(f"https://api.openalex.org/works/https://doi.org/{doi}")
    try:
        j = json.loads(b); out["openalex"] = {"id": j.get("id"), "type": j.get("type"), "referenced_works_count": j.get("referenced_works_count"), "cited_by_count": j.get("cited_by_count")}
    except Exception:
        out["openalex"] = {"status": st}
    print(json.dumps(out, indent=1))
    return out


def queries():
    for i, q in enumerate(QUERIES, 1):
        e = urllib.parse.quote(q)
        print(f"Q{i:02d} google  https://www.google.com/search?q={e}&hl=en&gl=us&pws=0&nfpr=1&num=20")
        print(f"Q{i:02d} bing    https://www.bing.com/search?q={e}&setlang=en-US&cc=US&count=20")


def tsv(day, base, mcp, doi):
    import datetime
    d = datetime.date.today().isoformat()
    rows = []
    st, hd, body = get(base + PAGE + "index.md")
    rows.append([d, day, "agent", "index.md", PAGE + "index.md", str(st), "", ""])
    for t in TERMS:
        st, _, b = get(base + "/api/agent/lookup?q=" + urllib.parse.quote(t))
        try:
            j = json.loads(b); hit = any("field-map" in (m.get("source_url") or "") for m in j.get("matches", []))
        except Exception:
            hit = False
        rows.append([d, day, "agent", "rest_lookup", t, "hit" if hit else "miss", "", ""])
    r = records(doi)
    z = r.get("zenodo", {}).get("stats") or {}
    rows.append([d, day, "citation", "zenodo", doi, f"views={z.get('views')} downloads={z.get('downloads')}", "", ""])
    rows.append([d, day, "citation", "openalex", doi, str(r.get("openalex", {}).get("id") or r.get("openalex", {}).get("status")), "", ""])
    print("date\tweek\tsurface\tengine_or_endpoint\tquery_or_target\trank_or_status\tcited_url_or_doi\tnote_and_trigger")
    for row in rows:
        print("\t".join(row))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="https://ilang.ai")
    ap.add_argument("--mcp", default="https://mcp.ilang.ai/mcp")
    ap.add_argument("--doi", default="10.5281/zenodo.25202311")
    ap.add_argument("--check-markdown", action="store_true")
    ap.add_argument("--check-lookup", action="store_true")
    ap.add_argument("--check-schema-and-pdf", action="store_true")
    ap.add_argument("--check-hygiene", nargs="*")
    ap.add_argument("--records", action="store_true")
    ap.add_argument("--queries", action="store_true")
    ap.add_argument("--tsv")
    a = ap.parse_args()
    fails = 0
    if a.check_markdown: fails += check_markdown(a.base_url)
    if a.check_lookup: fails += check_lookup(a.base_url, a.mcp)
    if a.check_schema_and_pdf: fails += check_schema_and_pdf(a.base_url)
    if a.check_hygiene is not None:
        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        fails += check_hygiene(a.check_hygiene or [os.path.join(here, "content", "protocol", "field-map.md"), os.path.join(here, "layouts", "partials", "defined_terms.html"), os.path.join(here, "layouts", "partials", "citation_meta.html"), os.path.join(here, "layouts", "_default", "single.markdown.md")])
    if a.records: records(a.doi)
    if a.queries: queries()
    if a.tsv: tsv(a.tsv, a.base_url, a.mcp, a.doi)
    sys.exit(1 if fails else 0)
