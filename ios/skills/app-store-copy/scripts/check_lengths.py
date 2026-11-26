#!/usr/bin/env python3
"""Check an App Store listing markdown file against Apple's field limits.

Layout expected: `## <LOCALE> — <name>` sections, `### <Field>` headings, and each field's text in the
first fenced code block under its heading. Exits 1 if any field is over its limit or contains banned words.
"""

import argparse
import re
import sys
import unicodedata

LIMITS = {
    "promotional text": 170,
    "description": 4000,
    "what's new": 4000,
}

MARKUP = re.compile(r"<[a-zA-Z/][^>]*>|\*\*|__|^#+\s|\[[^\]]+\]\([^)]+\)", re.MULTILINE)


def char_count(text: str) -> int:
    # App Store Connect counts user-perceived characters; NFC keeps "é" as one, close enough for emoji-light copy.
    return len(unicodedata.normalize("NFC", text))


def parse(path: str):
    locale, field, in_block, buffer = None, None, False, []
    fields = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            stripped = line.rstrip("\n")
            if in_block:
                if stripped.startswith("```"):
                    fields.append((locale, field, "\n".join(buffer)))
                    in_block, field, buffer = False, None, []
                else:
                    buffer.append(stripped)
            elif stripped.startswith("## "):
                locale, field = stripped[3:].strip(), None
            elif stripped.startswith("### "):
                name = stripped[4:].strip().lower().replace("’", "'")
                field = name if name in LIMITS else None
            elif stripped.startswith("```") and field and locale:
                in_block = True
    return fields


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("listing")
    parser.add_argument("--banned", default="", help="comma-separated words to flag (case-insensitive)")
    args = parser.parse_args()
    banned = [word.strip().lower() for word in args.banned.split(",") if word.strip()]

    fields = parse(args.listing)
    if not fields:
        print("No fields found. Expected '## LOCALE', '### Description', then a fenced block.")
        return 1

    failed = False
    for locale, field, text in fields:
        count, limit = char_count(text), LIMITS[field]
        problems = []
        if count > limit:
            problems.append(f"over by {count - limit}")
        if MARKUP.search(text):
            problems.append("markup that will show raw")
        hits = [word for word in banned if re.search(rf"\b{re.escape(word)}\b", text, re.IGNORECASE)]
        if hits:
            problems.append("banned: " + ", ".join(hits))
        failed = failed or bool(problems)
        status = "FAIL " + "; ".join(problems) if problems else "ok"
        print(f"{locale[:28]:<28} {field:<17} {count:>5}/{limit:<5} {status}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
