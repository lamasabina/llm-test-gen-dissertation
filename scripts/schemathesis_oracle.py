"""
schemathesis_oracle.py — per-run Schemathesis JUnit XML oracle.

Reads a single Schemathesis JUnit XML file and returns:
  - strict_pct:    strict verified % (only JUnit-passed testcases)
  - scoped_pct:    scoped verified % (passed + non-5xx failures)
  - attempted:     number of operations attempted
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


def _load_oas(oas_path):
    return json.loads(Path(oas_path).read_text())


def _parse_name(name):
    parts = (name or "").strip().split(" ", 1)
    if len(parts) == 2:
        return parts[0].upper(), parts[1]
    return None, None


def _extract_received(text):
    if not text:
        return None
    # Pattern 1: "Received: 500"
    m = re.search(r"Received:\s*(\d{3})", text)
    if m:
        return int(m.group(1))
    # Pattern 2: "[404] Not Found" or "[502] Bad Gateway"
    m = re.search(r"\[(\d{3})\]", text)
    if m:
        return int(m.group(1))
    # Pattern 3: "assert 404 ==" (pytest style, for LLM runs)
    m = re.search(r"assert (\d{3}) ==", text)
    if m:
        return int(m.group(1))
    return None

def _extract_documented(text):
    m = re.search(r"Documented:\s*([\d,\s]+)", text or "")
    if m:
        return [int(x.strip()) for x in m.group(1).split(",") if x.strip().isdigit()]
    return []


def verify_schemathesis_junit(junit_path, oas_path):
    spec = _load_oas(oas_path)
    all_ops = set()
    for p, methods in spec.get("paths", {}).items():
        for verb in methods:
            if verb.lower() in ("get","post","put","delete","patch","head","options"):
                all_ops.add((verb.upper(), p))

    tree = ET.parse(junit_path)
    attempted = set()
    strict_verified = set()
    scoped_verified = set()

    for tc in tree.iter("testcase"):
        name = tc.get("name", "")
        method, path = _parse_name(name)
        if not method or not path:
            continue

        attempted.add((method, path))
        failure = tc.find("failure")
        error = tc.find("error")

        if failure is None and error is None:
            # Strict: JUnit passed
            strict_verified.add((method, path))
            scoped_verified.add((method, path))
        else:
            text = ""
            if failure is not None:
                text = (failure.text or "") + " " + (failure.get("message", "") or "")
            elif error is not None:
                text = (error.text or "") + " " + (error.get("message", "") or "")

            received = _extract_received(text)
            documented = _extract_documented(text)

            # Scoped: JUnit failed but API returned non-5xx
            if received is not None and received < 500:
                scoped_verified.add((method, path))

    total = len(all_ops) if all_ops else 1
    return {
        "strict_pct": round(len(strict_verified) / total * 100, 2),
        "scoped_pct": round(len(scoped_verified) / total * 100, 2),
        "attempted": len(attempted),
        "strict_ops": len(strict_verified),
        "scoped_ops": len(scoped_verified),
        "total_ops": len(all_ops),
    }
