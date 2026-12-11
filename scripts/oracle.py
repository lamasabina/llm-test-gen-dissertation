"""
oracle.py — Independent verification against the OpenAPI Specification.

Verifies an HTTP response against the OAS's documented status codes.
This is the SHARED verification rule for all three methods
(LLM zero-shot, LLM few-shot, Schemathesis).

If the OAS does not document any responses for an operation, we fall back
to "non-5xx = verified" and log it as a fallback.
"""
import json
import requests
from pathlib import Path
from typing import Optional


class OASOracle:
    def __init__(self, oas_path: str, base_url: str = "http://localhost:80"):
        self.spec = json.loads(Path(oas_path).read_text())
        self.base_url = base_url.rstrip("/")

    def _resolve_path(self, template: str, test_url: str) -> Optional[str]:
        """
        Map a concrete request path (e.g. /catalogue/123) to the OAS template
        (e.g. /catalogue/{id}) using regex matching.
        """
        import re
        candidates = [
            p for p in self.spec["paths"].keys()
            if p == template or (
                "{" in p
                and re.fullmatch(
                    re.escape(p).replace(r"\{[^}]+\}", r"[^/]+"),
                    template,
                )
            )
        ]
        return candidates[0] if candidates else None

    def verify(
        self, endpoint_template: str, method: str
    ) -> tuple[bool, int, str]:
        """
        Send a request to the endpoint and verify the response against OAS.
        Returns: (is_verified, status_code, reason)
        """
        try:
            url = self.base_url + endpoint_template
            resp = requests.request(method.upper(), url, timeout=10)

            # Look up the OAS spec for this path + method
            path_spec = self.spec.get("paths", {}).get(endpoint_template, {})
            method_spec = path_spec.get(method.lower(), {})
            responses = method_spec.get("responses", {})

            expected_codes = [
                int(code) for code in responses.keys() if code.isdigit()
            ]

            if expected_codes:
                if resp.status_code in expected_codes:
                    return True, resp.status_code, f"status {resp.status_code} documented"
                else:
                    return (
                        False,
                        resp.status_code,
                        f"status {resp.status_code} not in {expected_codes}",
                    )
            else:
                # Fallback: no documented codes → non-5xx = verified
                if resp.status_code < 500:
                    return (
                        True,
                        resp.status_code,
                        f"no documented codes; status {resp.status_code} < 500",
                    )
                else:
                    return (
                        False,
                        resp.status_code,
                        f"no documented codes; status {resp.status_code} >= 500",
                    )
        except requests.RequestException as e:
            return False, 0, f"request error: {type(e).__name__}"
