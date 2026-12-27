import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from evidence_check import check, main, read_text, MAX_BYTES

class EvidenceCheckTests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(check("Maintained Jira boards", [{"requirement":"Jira", "quote":"Maintained Jira boards"}])[0]["status"], "quote_found")
    def test_case_space(self):
        self.assertEqual(check("weekly\n Excel  reports", [{"requirement":"Reporting", "quote":"WEEKLY Excel reports"}])[0]["status"], "quote_found")
    def test_fabrication(self):
        self.assertEqual(check("Excel", [{"requirement":"SAP", "quote":"Implemented SAP"}])[0]["status"], "quote_not_found")
    def test_no_quote(self):
        self.assertEqual(check("Excel", [{"requirement":"SAP", "quote":"  "}])[0]["status"], "no_quote")
    def test_token_boundary(self):
        self.assertEqual(check("JavaScript", [{"requirement":"Java", "quote":"Java"}])[0]["status"], "quote_not_found")
    def test_regex_literal(self):
        self.assertEqual(check("used C++ (basic)", [{"requirement":"C++", "quote":"C++ (basic)"}])[0]["status"], "quote_found")
    def test_validation(self):
        for bad in ({}, [], [None], [{"requirement":"", "quote":"a"}], [{"requirement":"x", "quote":1}], [{"requirement":"x", "quote":"x","extra":1}], [{"requirement":"x", "quote":"x"}]*101):
            with self.subTest(bad=type(bad)):
                with self.assertRaises(ValueError): check("x", bad)
    def test_size_limit(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"large.txt"; path.write_bytes(b"x"*(MAX_BYTES+1))
            with self.assertRaises(ValueError): read_text(path)
    def test_cli_exit_status_and_privacy(self):
        with tempfile.TemporaryDirectory() as d:
            cv=Path(d)/"cv.txt"; claims=Path(d)/"claims.json"
            cv.write_text("private name\nExcel reporting")
            claims.write_text(json.dumps([{"requirement":"Excel", "quote":"Excel reporting"}]))
            capture=io.StringIO()
            with contextlib.redirect_stdout(capture):
                self.assertEqual(main(["--cv",str(cv),"--claims",str(claims)]),0)
            self.assertNotIn("private name",capture.getvalue())
            self.assertNotIn("Excel reporting",capture.getvalue())
            claims.write_text(json.dumps([{"requirement":"Power BI","quote":"Missing"}]))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(["--cv",str(cv),"--claims",str(claims)]),1)
            claims.write_text("not JSON")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(["--cv",str(cv),"--claims",str(claims)]),2)
if __name__ == "__main__": unittest.main()
