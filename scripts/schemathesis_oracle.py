"""
schemathesis_oracle.py - per-run Schemathesis oracle (strict and scoped).

Schemathesis 4.x writes one JUnit <testcase> per operation, named "<METHOD> <path>".
A testcase can hold several <failure> elements; each section ends with
"Reproduce with: curl -X <METHOD> <url>" (the method that caused the finding).

  strict_pct : verified only if the testcase has no failure at all.
  scoped_pct : verified if NO finding was caused by the operation's own method.
               Probes with methods not in the spec (TRACE, QUERY) are ignored.
ALL failure elements and sections are read.
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

VERBS = ("get", "post", "put", "delete", "patch", "head", "options")
CURL_RE = re.compile(r"curl\s+-X\s+([A-Za-z]+)")
SECTION_RE = re.compile(r"(?m)^\s*\d+\.\s+Test Case ID:")


def _load_oas(oas_path):
    return json.loads(Path(oas_path).read_text())


def _parse_name(name):
    parts = (name or "").strip().split(" ", 1)
    if len(parts) == 2:
        return parts[0].upper(), parts[1].strip()
    return None, None


def _own_method_finding(text, own_method):
    sections = SECTION_RE.split(text or "")[1:] or [text or ""]
    for sec in sections:
        m = CURL_RE.search(sec)
        if (m.group(1).upper() if m else own_method) == own_method:
            return True
    return False


def verify_schemathesis_junit(junit_path, oas_path):
    spec = _load_oas(oas_path)
    all_ops = {(v.upper(), p) for p, item in spec.get("paths", {}).items()
               for v in item if v.lower() in VERBS}
    attempted, strict_ok, scoped_ok = set(), set(), set()
    for tc in ET.parse(junit_path).iter("testcase"):
        method, path = _parse_name(tc.get("name"))
        if (method, path) not in all_ops:
            continue
        key = (method, path)
        attempted.add(key)
        nodes = tc.findall("failure") + tc.findall("error")
        skipped = tc.find("skipped") is not None
        if not nodes and not skipped:
            strict_ok.add(key)
        own_failed = any(_own_method_finding((n.text or "") + "\n" + (n.get("message") or ""), method)
                         for n in nodes)
        if not own_failed and not skipped:
            scoped_ok.add(key)
    total = len(all_ops) or 1
    return {
        "strict_pct": round(len(strict_ok) / total * 100, 2),
        "scoped_pct": round(len(scoped_ok) / total * 100, 2),
        "attempted": len(attempted),
        "strict_ops": len(strict_ok),
        "scoped_ops": len(scoped_ok),
        "total_ops": len(all_ops),
    }


if __name__ == "__main__":
    import sys
    print(verify_schemathesis_junit(sys.argv[1], sys.argv[2]))
