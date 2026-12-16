"""
schemathesis_oracle.py — Corrected per-run Schemathesis oracle.

Scoped verified rule: a testcase is verified if:
  - the testcase PASSED (strict), OR
  - the testcase FAILED but the failure was NOT caused by
    the operation's own method (e.g., a TRACE/QUERY probe
    returned 404/502, but the operation's own method works).
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


def _load_oas(oas_path):
    return json.loads(Path(oas_path).read_text())


def _parse_name(name):
    """Name is 'METHOD /path'. Returns (method, path)."""
    parts = (name or "").strip().split(" ", 1)
    if len(parts) == 2:
        return parts[0].upper(), parts[1]
    return None, None


def _extract_received(text):
    """Extract the received status code from failure text."""
    if not text:
        return None
    m = re.search(r"Received:\s*(\d{3})", text)
    if m:
        return int(m.group(1))
    m = re.search(r"\[(\d{3})\]", text)
    if m:
        return int(m.group(1))
    return None


def _is_own_method_failure(text, expected_method):
    """
    Check if the failure was caused by the operation's OWN method,
    not a probe (TRACE/QUERY).
    """
    if not text:
        return True  # assume own method
    t = text.lower()
    # If the failure mentions TRACE or QUERY, it's a probe
    if "unsupported method trace" in t or "unsupported method query" in t:
        return False
    if "unsupported method" in t:
        return False
    # "Received: 500" or "Server error" on the own method is a real failure
    return True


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
            strict_verified.add((method, path))
            scoped_verified.add((method, path))
        else:
            text = ""
            if failure is not None:
                text = (failure.text or "") + " " + (failure.get("message", "") or "")
            elif error is not None:
                text = (error.text or "") + " " + (error.get("message", "") or "")

            received = _extract_received(text)
            own_failure = _is_own_method_failure(text, method)

            # Scoped: verified if the failure is a probe, not the own method
            if not own_failure:
                scoped_verified.add((method, path))
            # If the own method failed but returned a non-5xx (e.g. 404),
            # still NOT scoped verified — it's a real failure.
            # This is the strict rule.

    total = len(all_ops) if all_ops else 1
    return {
        "strict_pct": round(len(strict_verified) / total * 100, 2),
        "scoped_pct": round(len(scoped_verified) / total * 100, 2),
        "attempted": len(attempted),
        "strict_ops": len(strict_verified),
        "scoped_ops": len(scoped_verified),
        "total_ops": len(all_ops),
    }
