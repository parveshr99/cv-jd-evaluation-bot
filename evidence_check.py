"""Offline, deterministic citation checker for your own CV. No ranking or inference."""
import argparse
import json
import re
import sys
from pathlib import Path

MAX_BYTES = 1_000_000
MAX_ITEMS = 100

def read_text(path):
    with Path(path).open("rb") as handle:
        raw = handle.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Input exceeds 1 MB.")
    return raw.decode("utf-8-sig")

def normalize(value):
    return " ".join(value.casefold().split())

def validate(data):
    if not isinstance(data, list) or not 1 <= len(data) <= MAX_ITEMS:
        raise ValueError("Expected a JSON list of 1–100 evidence entries.")
    result = []
    for item in data:
        if not isinstance(item, dict) or set(item) != {"requirement", "quote"}:
            raise ValueError("Each entry must contain only requirement and quote.")
        req, quote = item["requirement"], item["quote"]
        if not isinstance(req, str) or not req.strip() or len(req) > 500:
            raise ValueError("Provide a non-empty requirement (max 500 characters).")
        if not isinstance(quote, str) or len(quote) > 1000:
            raise ValueError("Quote must be text (max 1000 characters).")
        result.append((req.strip(), quote))
    return result

def check(cv_text, entries):
    normalized = normalize(cv_text)
    output = []
    for req, quote in validate(entries):
        needle = normalize(quote)
        if not needle:
            status = "no_quote"
        else:
            # Boundaries prevent a token like "Java" matching "JavaScript".
            left = r"(?<!\w)" if needle[0].isalnum() else ""
            right = r"(?!\w)" if needle[-1].isalnum() else ""
            status = "quote_found" if re.search(left + re.escape(needle) + right, normalized) else "quote_not_found"
        output.append({"requirement": req, "status": status})
    return output

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cv", required=True, help="UTF-8 text of your own CV (local file)")
    parser.add_argument("--claims", required=True, help="JSON list of requirements and proposed evidence quotes")
    args = parser.parse_args(argv)
    try:
        cv = read_text(args.cv)
        if not cv.strip():
            raise ValueError("CV is empty.")
        claims = json.loads(read_text(args.claims))
        result = check(cv, claims)
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        # Never print user-supplied source text or underlying paths.
        print("Invalid input: use readable UTF-8 files with the documented JSON format and limits.", file=sys.stderr)
        return 2
    report = {
        "scope": "Literal quote verification only; not factual validation, suitability, or a hiring decision.",
        "evidence": result
    }
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0 if all(x["status"] == "quote_found" for x in result) else 1

if __name__ == "__main__":
    sys.exit(main())
