"""
oracle.py — Method-appropriate verification via JUnit XML.

Instead of monkeypatching requests (which doesn't work across subprocesses),
we parse the JUnit XML report that pytest already produces. Each testcase
contains the test name and the failure message (which includes the actual
status code returned). We judge each testcase against the OAS.
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


class OASOracle:
    def __init__(self, oas_path):
        self.spec = json.loads(Path(oas_path).read_text())

    def _parse_test_name(self, name):
        """
        Test names look like:
          test_endpoints[/catalogue]
          test_endpoints[/carts/{id}]
          test_endpoints[/orders-GET-200]
          test_list_products
        Extract (path, method) if possible.
        """
        # Parametrized form: test_endpoints[/carts/{id}]
        m = re.search(r"\[([^\]]+)\]", name)
        if m:
            endpoint = m.group(1)
            # Split on hyphen: /carts/{id}-GET-200
            parts = endpoint.split("-")
            path = parts[0]
            method = "GET"  # default
            for p in parts[1:]:
                if p.upper() in ("GET", "POST", "PUT", "DELETE", "PATCH"):
                    method = p.upper()
            return path, method

        # Plain form: test_list_products → assume /catalogue
        lname = name.lower()
        if "catalogue" in lname and "id" not in lname:
            return "/catalogue", "GET"
        if "carts" in lname and "id" not in lname:
            return "/carts", "GET"
        if "orders" in lname:
            return "/orders", "GET"
        if "customers" in lname and "id" not in lname:
            return "/customers", "GET"
        return None, None

    def _extract_actual_status(self, failure_text):
        """
        Parse 'assert 404 == 200' → 404
        Or parse 'Response [404]' → 404
        """
        if not failure_text:
            return None
        m = re.search(r"assert (\d{3}) ==", failure_text)
        if m:
            return int(m.group(1))
        m = re.search(r"Response \[(\d{3})\]", failure_text)
        if m:
            return int(m.group(1))
        return None

    def verify_junit(self, junit_path):
        """
        Parse a JUnit XML file and return (verified_ops, attempted_ops, per_test).
        """
        tree = ET.parse(junit_path)
        per_test = []
        attempted = set()
        verified = set()

        for tc in tree.iter("testcase"):
            name = tc.get("name", "")
            path, method = self._parse_test_name(name)
            if not path:
                continue

            # Determine status
            failure = tc.find("failure")
            if failure is not None:
                actual = self._extract_actual_status(failure.text or failure.get("message", ""))
                status = "FAILED"
            else:
                actual = None
                status = "PASSED"

            # Judge against OAS
            method_spec = self.spec["paths"].get(path, {}).get(method.lower(), {})
            documented = [int(c) for c in method_spec.get("responses", {}).keys() if c.isdigit()]

            if status == "PASSED":
                # Test passed its own assertion; judge the documented code (assume 200)
                verified.add((path, method))
                attempted.add((path, method))
                per_test.append({"test": name, "path": path, "method": method,
                                 "status": "PASSED", "documented": documented, "verified": True})
            else:
                # Test failed; check if actual status is documented
                if actual and documented and actual in documented:
                    verified.add((path, method))
                    reason = f"actual {actual} in {documented}"
                    is_verified = True
                elif actual and not documented and actual < 500:
                    verified.add((path, method))
                    reason = f"actual {actual} < 500 (no doc)"
                    is_verified = True
                else:
                    reason = f"actual {actual} not documented" if actual else "no actual status"
                    is_verified = False
                attempted.add((path, method))
                per_test.append({"test": name, "path": path, "method": method,
                                 "status": "FAILED", "actual": actual,
                                 "documented": documented, "verified": is_verified,
                                 "reason": reason})

        return len(verified), len(attempted), per_test
