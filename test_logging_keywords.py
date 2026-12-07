"""صيغة / تاريخ_صيغة كلمات وسائط مسمّاة، مش دوال.

بتتترجم جوه أساسي(صيغة="%(message)s") بس، ومابتتحولش لنداء logging.fmt
اللي مش موجود في بايثون.

Usage:  python test_logging_keywords.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import logging_funcs as lib  # noqa: E402

fails = []


def check(condition, what):
    if not condition:
        fails.append(what)


check("صيغة" not in lib.LOGGING_FUNCS, "صيغة is not a function word")
check("تاريخ_صيغة" not in lib.LOGGING_FUNCS, "تاريخ_صيغة is not a function word")
check(lib.LOGGING_KWARGS.get("صيغة") == "fmt", "صيغة maps to fmt as a keyword")
check(lib.LOGGING_KWARGS.get("تاريخ_صيغة") == "datefmt", "تاريخ_صيغة maps to datefmt as a keyword")
check(not set(lib.LOGGING_KWARGS) & set(lib.LOGGING_FUNCS), "no word is both a function and a keyword")

call_pattern = re.compile(lib.LOGGING_PATTERN)
check(not call_pattern.search("صيغة()"), "صيغة( does not match the call pattern")
check(not call_pattern.search("تاريخ_صيغة()"), "تاريخ_صيغة( does not match the call pattern")
check(bool(call_pattern.search("مسجل(")), "a real function word still matches")
check(lib.LOGGING_FUNCS.get("مسجل") == "logging.getLogger", "real functions keep their targets")

for line in fails:
    print("FAIL  " + line)
if not fails:
    print("PASS  صيغة and تاريخ_صيغة are keyword arguments, not functions")
sys.exit(1 if fails else 0)
