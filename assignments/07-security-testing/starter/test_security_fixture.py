"""Check a synthetic HTTP response without making network requests."""

import json
import unittest
from pathlib import Path


class SecurityResponseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixture = Path(__file__).with_name("security_response.json")
        cls.response = json.loads(fixture.read_text(encoding="utf-8"))

    def test_sign_in_redirect(self):
        self.assertEqual(self.response["status"], 302)
        self.assertEqual(self.response["redirect_path"], "/login")

    def test_content_type_protection(self):
        value = self.response["headers"].get("X-Content-Type-Options")
        self.assertEqual(value, "nosniff", "Expected X-Content-Type-Options: nosniff")

    def test_referrer_policy(self):
        self.assertEqual(self.response["headers"].get("Referrer-Policy"), "no-referrer")

    def test_cookie_attributes(self):
        expected = {"Secure", "HttpOnly", "SameSite=Lax"}
        self.assertEqual(set(self.response["session_cookie_attributes"]), expected)
