"""
oracle.py — Method-appropriate verification via JUnit XML.

The oracle parses the JUnit XML that pytest already produces. Each
testcase contains the test name and the failure message (which
includes the actual status code returned). We judge each testcase
against the OAS.
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


class OASOracle:
    def __init__(self, oas_path, base_url=None):
        self.spec = json.loads(Path(oas_path).read_text())
        self.base_url = base_url or "http://localhost:80"

    def _parse_test_name(self, name):
        m = re.search(r"\[([^\]]+)\]", name)
        if m:
            endpoint = m.group(1)
            parts = endpoint.split("-")
            path = parts[0]
            method = "GET"
            for p in parts[1:]:
                if p.upper() in ("GET", "POST", "PUT", "DELETE", "PATCH"):
                    method = p.upper()
            return path, method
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
        tree = ET.parse(junit_path)
        per_test = []
        attempted = set()
        verified = set()
        for tc in tree.iter("testcase"):
            name = tc.get("name", "")
            path, method = self._parse_test_name(name)
            if not path:
                continue
            failure = tc.find("failure")
            if failure is not None:
                actual = self._extract_actual_status(failure.text or failure.get("message", ""))
                status = "FAILED"
            else:
                actual = None
                status = "PASSED"
            method_spec = self.spec["paths"].get(path, {}).get(method.lower(), {})
            documented = [int(c) for c in method_spec.get("responses", {}).keys() if c.isdigit()]
            if status == "PASSED":
                verified.add((path, method))
                attempted.add((path, method))
                per_test.append({"test": name, "path": path, "method": method,
                                 "status": "PASSED", "verified": True})
            else:
                if actual and documented and actual in documented:
                    verified.add((path, method))
                    is_verified = True
                elif actual and not documented and actual < 500:
                    verified.add((path, method))
                    is_verified = True
                else:
                    is_verified = False
                attempted.add((path, method))
                per_test.append({"test": name, "path": path, "method": method,
                                 "status": "FAILED", "actual": actual,
                                 "documented": documented, "verified": is_verified})
        return len(verified), len(attempted), per_test

    def verify(self, path, method, status_code=None):
        """
        Legacy compatibility method for experiment_runner.py.
        Sends a plain HTTP request and checks the response against the OAS.
        Returns (is_verified, actual_status, reason).
        """
        import requests
        try:
            url = self.base_url.rstrip("/") + path
            resp = requests.request(method.upper(), url, timeout=10)
            method_spec = self.spec.get("paths", {}).get(path, {}).get(method.lower(), {})
            documented = [int(c) for c in method_spec.get("responses", {}).keys() if c.isdigit()]
            if documented:
                ok = resp.status_code in documented
                return ok, resp.status_code, f"status {resp.status_code} in {documented}"
            else:
                return resp.status_code < 500, resp.status_code, f"no documented codes"
        except Exception as e:
            return False, 0, str(e)
