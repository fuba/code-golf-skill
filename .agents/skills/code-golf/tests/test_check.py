# SPDX-License-Identifier: MIT

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "check.py"


class CheckerTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.work = Path(temporary.name)
        self.cases = self.work / "cases.json"
        self.cases.write_text(
            json.dumps([
                {"name": "utf8-and-crlf", "input": "猫\r\n", "output": "猫\r\n"},
                {"name": "zero-no-newline", "input": "0", "output": "0"},
                {"name": "empty", "input": "", "output": ""},
            ]),
            encoding="utf-8",
        )

    def candidate(self, name, source):
        path = self.work / name
        path.write_bytes(source)
        return path

    def check(self, *args):
        return subprocess.run(
            [sys.executable, str(CHECKER), str(self.cases), *map(str, args)],
            cwd=self.work,
            env={**os.environ, "PERL5OPT": "-MNoSuchGolfTestModule"},
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_runs_exact_source_with_fresh_stdin_and_sorts_by_byte_count(self):
        short = self.candidate("short.pl", b"print for<>")
        long = self.candidate("long.pl", "# 猫\nprint for<>\n".encode())
        result = self.check(long, short)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PASS 11 B", result.stdout)
        self.assertIn(f"PASS {len(long.read_bytes())} B", result.stdout)
        self.assertLess(result.stdout.index("short.pl"), result.stdout.index("long.pl"))
        self.assertEqual(result.stdout.count("(3/3)"), 2)

    def test_reports_a_stdout_mismatch_on_an_appended_newline(self):
        program = self.candidate("lf.pl", b'print<>,"\\n"')
        result = self.check(program)
        self.assertEqual(result.returncode, 1)
        self.assertIn("utf8-and-crlf", result.stdout)
        self.assertIn("byte 5", result.stdout)
        self.assertIn(r"b'\n'", result.stdout)

    def test_shebang_switches_and_successful_stderr(self):
        program = self.candidate("shebang.pl", b'#!perl -p\nwarn "debug"')
        result = self.check(program)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("debug", result.stdout + result.stderr)

    def test_utf8_stdio_layers_in_file_execution(self):
        self.cases.write_text(
            json.dumps([{"input": "é猫\n", "output": "É猫\n"}]), encoding="utf-8"
        )
        program = self.candidate("unicode.pl", b"use open qw(:std :utf8);print uc for<>")
        result = self.check(program)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_runtime_failure_does_not_hide_other_candidates(self):
        bad = self.candidate("bad.pl", b'die "oops"')
        ok = self.candidate("ok.pl", b"print for<>")
        result = self.check(bad, ok)
        self.assertEqual(result.returncode, 1)
        self.assertIn("exit 255", result.stdout)
        self.assertIn("oops", result.stdout)
        self.assertIn("PASS 11 B", result.stdout)

    def test_timeout(self):
        program = self.candidate("loop.pl", b"1 while 1")
        result = self.check("--timeout", "0.15", program)
        self.assertEqual(result.returncode, 1)
        self.assertIn("timeout", result.stdout)

    def test_rejects_empty_suite(self):
        self.cases.write_text("[]", encoding="utf-8")
        result = self.check(self.candidate("ok.pl", b"print for<>"))
        self.assertEqual(result.returncode, 2)
        self.assertIn("non-empty JSON array", result.stderr)


if __name__ == "__main__":
    unittest.main()
