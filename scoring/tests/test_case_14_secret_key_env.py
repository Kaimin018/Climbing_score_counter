"""SECRET_KEY 不得寫死在公開 repo 的回歸測試。"""
import re
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase


class SecretKeyEnvTestCase(SimpleTestCase):
    def test_secret_key_fallback_is_dev_only(self):
        source = (
            Path(settings.BASE_DIR) / "climbing_system" / "settings.py"
        ).read_text(encoding="utf-8")
        self.assertNotIn("django-insecure-", source)
        match = re.search(r"SECRET_KEY = os\.environ\.get\('SECRET_KEY', '([^']*)'\)", source)
        self.assertIsNotNone(match)
        self.assertIn("dev-only", match.group(1))

    def test_debug_defaults_off_in_production_env(self):
        source = (
            Path(settings.BASE_DIR) / "climbing_system" / "settings.py"
        ).read_text(encoding="utf-8")
        self.assertIn("VERCEL", source)
        self.assertNotIn("os.environ.get('DEBUG', 'True')", source)
