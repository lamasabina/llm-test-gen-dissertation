"""
Failure analysis on the final 20 LLM JUnit XML files.
Classifies each failure into axes and writes results/final/failure_analysis_final.csv.
"""
import glob
import xml.etree.ElementTree as ET
from pathlib import Path

files = sorted(glob.glob("results/final/junit_xml/llm_*.xml"))
print(f"Found {len(files)} final LLM JUnit XML files")

counts = {
    "wrong_status": 0,
    "wrong_response_shape": 0,
    "expected_field_missing": 0,
    "true_assertion_error": 0,
    "path_parameter": 0,
    "method_mismatch": 0,
    "invalid_id": 0,
    "auth_required": 0,
    "connection_error": 0,
}

def classify(text, name):
    t = (text or "").lower() + " " + (name or "").lower()
    if "connection refused" in t or "newconnectionerror" in t:
        return "connection_error"
    if "%7bid%7d" in t or "{id}" in t:
        return "path_parameter"
    if "invalid id" in t or "not found" in t:
        return "invalid_id"
    if "user not logged in" in t or "unauthorized" in t:
        return "auth_required"
    if "assert 200 ==" in t and ("404" in t or "405" in t) and any(x in t for x in ["/carts", "/orders", "/customers"]):
        return "method_mismatch"
    if "assert 200 ==" in t and ("201" in t or "401" in t):
        return "wrong_status"
    if "assert 'id' in" in t and ("list" in t or "[" in t):
        return "wrong_response_shape"
    if "assert 'id' in" in t and ("dict" in t or "{" in t):
        return "expected_field_missing"
    if "assertionerror" in t or "assert" in t:
        return "true_assertion_error"
    return "true_assertion_error"

total = 0
for f in files:
    try:
        tree = ET.parse(f)
    except ET.ParseError:
        continue
    for tc in tree.iter("testcase"):
        if tc.find("failure") is None and tc.find("error") is None:
            continue
        failure = tc.find("failure")
        if failure is None:
            failure = tc.find("error")
        if failure is None:
            continue
        text = (failure.text or "") + " " + (failure.get("message", "") or "")
        name = tc.get("name", "")
        counts[classify(text, name)] += 1
        total += 1

print(f"\nTotal failures: {total}")
for axis, count in sorted(counts.items(), key=lambda x: -x[1]):
    pct = count / total * 100 if total else 0
    print(f"  {axis:28s} {count:>4d} ({pct:>5.1f}%)")

# Write CSV
import csv
out = Path("results/final/failure_analysis_final.csv")
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["axis", "count", "percentage"])
    for axis, count in sorted(counts.items(), key=lambda x: -x[1]):
        w.writerow([axis, count, round(count / total * 100, 1) if total else 0])

print(f"\n✅ Wrote {out}")
