"""
oracle_schem.py — Oracle for Schemathesis JUnit XML.

Schemathesis testcase names are already 'METHOD /path'.
Failure text contains:
  - 'Unsupported method X returned 404'
  - 'Received: 500 / Documented: 200, 401'
  - 'Server error'
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


class SchemathesisOracle:
    def __init__(self, oas_path):
        self.spec = json.loads(Path(oas_path).read_text())

    def _parse_name(self, name):
        """Name is already 'METHOD /path'."""
        parts = name.strip().split(" ", 1)
        if len(parts) == 2:
            return parts[0].upper(), parts[1]
        return None, None

    def _extract_received_status(self, text):
        """Find 'Received: 500' in failure text."""
        if not text:
            return None
        m = re.search(r"Received:\s*(\d{3})", text)
        if m:
            return int(m.group(1))
        return None

    def _extract_documented_statuses(self, text):
        """Find 'Documented: 200, 401' in failure text."""
        if not text:
            return []
        m = re.search(r"Documented:\s*([\d,\s]+)", text)
        if m:
            return [int(x.strip()) for x in m.group(1).split(",") if x.strip().isdigit()]
        return []

    def verify_junit(self, junit_path):
        tree = ET.parse(junit_path)
        attempted = set()
        verified = set()
        per_test = []

        for tc in tree.iter("testcase"):
            name = tc.get("name", "")
            method, path = self._parse_name(name)
            if not method or not path:
                continue

            attempted.add((method, path))
            failure = tc.find("failure")
            error = tc.find("error")

            if failure is None and error is None:
                # Testcase passed → verified
                verified.add((method, path))
                per_test.append({
                    "test": name, "method": method, "path": path,
                    "status": "PASSED", "verified": True,
                })
            else:
                # Testcase failed → check if it's a "true" failure
                text = ""
                if failure is not None:
                    text = (failure.text or "") + " " + (failure.get("message", "") or "")
                elif error is not None:
                    text = (error.text or "") + " " + (error.get("message", "") or "")

                received = self._extract_received_status(text)
                documented = self._extract_documented_statuses(text)

                # A failure is "not verified" if:
                # - Schemathesis tried an unsupported method (TRACE/QUERY)
                # - The API returned an undocumented status code
                # - The API returned 500
                is_verified = False
                reason = "failure"
                if received and documented and received in documented:
                    is_verified = True
                    reason = f"received {received} is documented"
                elif received and received < 500 and not documented:
                    is_verified = True
                    reason = f"received {received} < 500 (no doc)"

                if is_verified:
                    verified.add((method, path))

                per_test.append({
                    "test": name, "method": method, "path": path,
                    "status": "FAILED",
                    "received": received,
                    "documented": documented,
                    "verified": is_verified,
                    "reason": reason,
                })

        # Total OAS operations
        all_ops = set()
        for p, methods in self.spec.get("paths", {}).items():
            for verb in methods:
                if verb.lower() in ("get","post","put","delete","patch","head","options"):
                    all_ops.add((verb.upper(), p))

        attempted_pct = round(len(attempted) / len(all_ops) * 100, 2) if all_ops else 0.0
        verified_pct = round(len(verified) / len(all_ops) * 100, 2) if all_ops else 0.0

        return {
            "attempted_ops": len(attempted),
            "verified_ops": len(verified),
            "total_ops": len(all_ops),
            "attempted_pct": attempted_pct,
            "verified_pct": verified_pct,
            "per_test": per_test,
        }
