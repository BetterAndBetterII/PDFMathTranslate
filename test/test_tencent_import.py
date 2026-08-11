"""Regression test for https://github.com/PDFMathTranslate/PDFMathTranslate/issues/1167

Importing ``pdf2zh.translator`` must not require an importable Tencent Cloud SDK.
The Tencent SDK is only needed when ``TencentTranslator`` is instantiated, so an
incompatible or missing SDK must not break unrelated translation engines.
"""

import builtins
import importlib
import sys
import unittest
from unittest import mock


class TestTencentImport(unittest.TestCase):
    def test_translator_imports_without_tencentcloud(self):
        """pdf2zh.translator imports even when tencentcloud is unavailable."""
        real_import = builtins.__import__

        def fake_import(name, *args, **kwargs):
            if name == "tencentcloud" or name.startswith("tencentcloud."):
                raise ImportError(f"No module named '{name}'")
            return real_import(name, *args, **kwargs)

        # Drop cached tencentcloud modules so the simulated failure is exercised,
        # and drop the already-imported translator so it is re-executed.
        for mod in list(sys.modules):
            if mod == "tencentcloud" or mod.startswith("tencentcloud."):
                del sys.modules[mod]
        sys.modules.pop("pdf2zh.translator", None)

        with mock.patch("builtins.__import__", side_effect=fake_import):
            translator = importlib.import_module("pdf2zh.translator")

        self.assertTrue(hasattr(translator, "TencentTranslator"))


if __name__ == "__main__":
    unittest.main()
