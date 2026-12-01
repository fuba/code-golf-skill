#!/usr/bin/env python3
# SPDX-License-Identifier: MIT

import argparse
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys


def load_cases(path):
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, list) or not records:
        raise ValueError("cases must be a non-empty JSON array")
    cases = []
    for index, record in enumerate(records, 1):
        if not isinstance(record, dict) or not all(
            isinstance(record.get(key), str) for key in ("input", "output")
        ):
            raise ValueError(f"case {index} needs string input and output fields")
        name = record.get("name", f"case {index}")
        if not isinstance(name, str):
            raise ValueError(f"case {index} name must be a string")
        cases.append((name, record["input"].encode(), record["output"].encode()))
    return cases


def stdout_difference(expected, actual):
    offset = next(
        (index for index, (left, right) in enumerate(zip(expected, actual)) if left != right),
        min(len(expected), len(actual)),
    )
    return (
        f"stdout differs at byte {offset} (zero-based)\n"
        f"    expected {expected[offset:offset + 60]!r} (total {len(expected)} B)\n"
        f"    actual   {actual[offset:offset + 60]!r} (total {len(actual)} B)"
    )


def check_command(command, cases, timeout, env):
    for name, stdin, expected in cases:
        try:
            result = subprocess.run(
                command, input=stdin, capture_output=True, timeout=timeout, env=env
            )
        except subprocess.TimeoutExpired:
            return name, f"timeout after {timeout:g}s"
        except OSError as error:
            return name, str(error)

        if result.returncode:
            stderr = result.stderr[:400].decode("utf-8", errors="backslashreplace").strip()
            return name, f"exit {result.returncode}\n    {stderr}"
        if result.stdout != expected:
            return name, stdout_difference(expected, result.stdout)
    return None


def main():
    parser = argparse.ArgumentParser(description="Run Perl golf candidates against exact stdout.")
    parser.add_argument("cases", type=Path, help="UTF-8 JSON test cases")
    parser.add_argument("candidates", nargs="+", type=Path, help="Perl source files")
    parser.add_argument("--perl", default="perl", help="Perl executable or compatible wrapper")
    parser.add_argument("--timeout", type=float, default=3.0, help="seconds per case (default 3)")
    args = parser.parse_args()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")

    perl = shutil.which(args.perl)
    if perl is None:
        parser.error(f"Perl executable not found: {args.perl}")
    try:
        cases = load_cases(args.cases)
        candidates = [(path.stat().st_size, path) for path in args.candidates]
    except (OSError, ValueError) as error:
        parser.error(str(error))

    # Match ordinary file execution and avoid inherited Perl startup switches.
    env = os.environ.copy()
    for key in ("PERL5OPT", "PERL5LIB", "PERLLIB", "PERL_UNICODE", "PERLIO"):
        env.pop(key, None)
    env.update(LANG="C", LC_ALL="C")

    failed = False
    for size, path in sorted(candidates):
        failure = check_command([perl, str(path.absolute())], cases, args.timeout, env)
        if failure is None:
            print(f"PASS {size} B {path} ({len(cases)}/{len(cases)})", flush=True)
        else:
            name, reason = failure
            print(f"FAIL {size} B {path} [{name}] {reason}", flush=True)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
