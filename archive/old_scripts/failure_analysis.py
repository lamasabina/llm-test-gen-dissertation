"""
failure_analysis.py — Item #2

Parse every saved JUnit XML from LLM runs, classify each failure into one
of the four axes, and produce a count table for §5.6.
"""
import glob
import os
import re
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

# Find all LLM JUnit XML files (from today's runs only)
xml_dir = Path(tempfile.gettempdir())
xml_files = sorted(xml_dir.glob("pytest_llm_*.xml"))

print(f"Found {len(xml_files)} LLM JUnit XML files")
print()

# Classifier
def classify(failure_text, test_name):
    text = (failure_text or "") + " " + (test_name or "")
    text_lower = text.lower()

    # 1. Connection refused → API was down
    if "connection refused" in text_lower or "newconnectionerror" in text_lower:
        return "connection_error"

    # 2. Path parameter not substituted (literal {id} in URL)
    if "%7bid%7d" in text_lower or "{id}" in text_lower:
        return "path_parameter"

    # 3. Wrong HTTP method (404 for a GET on a POST-only endpoint)
    if "assert 404 == 200" in text_lower and any(
        ep in text_lower for ep in ["/carts", "/orders", "/customers"]
    ):
        return "method_mismatch"

    # 4. Invalid resource ID (API rejects the ID format)
    if "invalid id" in text_lower or "invalid id hex" in text_lower or "not found" in text_lower:
        return "invalid_id"

    # 5. Wrong expected status code (e.g., asserted 200 on a POST that returns 201)
    if "assert 500 == 200" in text_lower or "assert 201 == 200" in text_lower:
        return "wrong_status"

    # 6. Auth required
    if "user not logged in" in text_lower or "unauthorized" in text_lower:
        return "auth_required"

    # 7. Default: assertion error (test ran but assertion failed)
    if "assertionerror" in text_lower or "assert" in text_lower:
        return "assertion_error"

    return "unknown"


# Parse every XML
counts = {
    "path_parameter": 0,
    "method_mismatch": 0,
    "wrong_status": 0,
    "invalid_id": 0,
    "auth_required": 0,
    "connection_error": 0,
    "assertion_error": 0,
    "unknown": 0,
}
total_failed = 0
total_passed = 0
per_file = []

for xml_path in xml_files:
    try:
        tree = ET.parse(xml_path)
    except ET.ParseError:
        continue

    file_failed = 0
    file_passed = 0
    for tc in tree.iter("testcase"):
        name = tc.get("name", "")
        failure = tc.find("failure")
        error = tc.find("error")

        if failure is None and error is None:
            file_passed += 1
            continue

        file_failed += 1
        total_failed += 1
        # Get failure text
        if failure is not None:
            text = (failure.text or "") + " " + (failure.get("message", "") or "")
        else:
            text = (error.text or "") + " " + (error.get("message", "") or "")
        axis = classify(text, name)
        counts[axis] += 1

    total_passed += file_passed
    per_file.append({"file": xml_path.name, "failed": file_failed, "passed": file_passed})

# Print summary
print("=" * 60)
print("FAILURE ANALYSIS — ITEM #2")
print("=" * 60)
print(f"Total test cases: {total_failed + total_passed}")
print(f"Total passed:     {total_passed}")
print(f"Total failed:     {total_failed}")
print()

print("Failure breakdown by axis:")
print("-" * 60)
for axis, count in sorted(counts.items(), key=lambda x: -x[1]):
    pct = round(count / total_failed * 100, 1) if total_failed else 0
    bar = "█" * int(pct / 2)
    print(f"  {axis:20s} {count:>4d} ({pct:>5.1f}%)  {bar}")

# Save to CSV for the thesis
import csv
with open("results/raw/failure_analysis.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["axis", "count", "percentage"])
    w.writeheader()
    for axis, count in sorted(counts.items(), key=lambda x: -x[1]):
        w.writerow({
            "axis": axis,
            "count": count,
            "percentage": round(count / total_failed * 100, 1) if total_failed else 0,
        })

print()
print(f"✅ Saved: results/raw/failure_analysis.csv")
