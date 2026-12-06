#!/usr/bin/env python3
"""Collect public 3GPP sources and locate passages for an evidence review."""

import argparse
import json
from pathlib import Path
import re
from urllib.error import URLError
from urllib.parse import urlsplit
from zipfile import BadZipFile

from collect_sources import collect, find_sources

FORMATS = {".zip", ".pdf", ".docx", ".doc"}
SOURCE_ERRORS = (OSError, URLError, ValueError, BadZipFile, RuntimeError)


def locate(text_file, terms, limit):
    text = text_file.read_text(encoding="utf-8", errors="replace")
    pages = text.split("\f") if text_file.name.lower().endswith(".pdf.txt") else [text]
    matches = []
    line_base = 0
    for page_number, page in enumerate(pages, 1):
        lines = page.split("\n")
        for index, line in enumerate(lines):
            excerpt = " ".join(lines[index:index + 2])
            normalized = " ".join(excerpt.casefold().split())
            matched = [term for term in terms if term.casefold() in normalized]
            if matched:
                matches.append({
                    "line": line_base + index + 1,
                    "pdf_page": page_number if len(pages) > 1 else None,
                    "terms": matched,
                    "excerpt": " ".join(excerpt.split())[:600],
                })
        line_base += page.count("\n")
    return matches[:limit]


def run(args):
    root = args.output.resolve()
    repo = Path(__file__).resolve().parents[1]
    if root.is_relative_to(repo):
        raise ValueError("Choose an output directory outside the repository")
    root.mkdir(parents=True, exist_ok=False)

    problems = []
    urls = dict.fromkeys(args.source)
    for directory, term in args.directory:
        try:
            matches = [
                url for url in find_sources(directory, [term], fixture=False)
                if Path(urlsplit(url).path).suffix.lower() in FORMATS
            ]
            if not matches:
                problems.append({"url": directory, "error": f"No files found for {term}"})
            elif len(matches) > args.max_files:
                problems.append({"url": directory, "error": f"{len(matches)} files match. Narrow the filename filter."})
            else:
                urls.update(dict.fromkeys(matches))
        except SOURCE_ERRORS as error:
            problems.append({"url": directory, "error": str(error)})

    results = []
    if len(urls) > args.max_files:
        problems.append({"error": f"{len(urls)} sources exceed the specified file limit"})
        urls.clear()
    for number, url in enumerate(urls, 1):
        destination = root / f"source-{number:02d}"
        try:
            exit_code = collect(url, destination, fixture=False)
            receipt = destination / "receipt.json"
            result = json.loads(receipt.read_text(encoding="utf-8"))
            result["receipt"] = str(receipt.relative_to(root))
            result["status"] = "no_text" if exit_code else "no_match"
            for document in result["documents"]:
                if document["text"]:
                    document["matches"] = locate(destination / document["text"], args.term, args.max_matches)
                    if document["matches"]:
                        result["status"] = "passages_found"
                else:
                    problems.append({"url": url, "file": document["file"], "error": document["status"]})
            results.append(result)
        except SOURCE_ERRORS as error:
            problems.append({"url": url, "error": str(error)})

    report = {
        "question": args.question,
        "terms": args.term,
        "review_status": "pending_manual_review",
        "sources": results,
        "problems": problems,
    }
    output = root / "evidence.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(output)
    return int(bool(problems) or not any(source["status"] == "passages_found" for source in results))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--question", required=True)
    parser.add_argument("--term", action="append", required=True)
    parser.add_argument("--directory", nargs=2, action="append", default=[], metavar=("URL", "FILENAME_FILTER"))
    parser.add_argument("--source", action="append", default=[], metavar="URL")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-files", type=int, default=10)
    parser.add_argument("--max-matches", type=int, default=20)
    args = parser.parse_args()
    if not args.directory and not args.source:
        parser.error("Provide at least one --directory or --source")
    if args.max_files < 1 or args.max_matches < 1 or not all(term.strip() for term in args.term):
        parser.error("Limits must be positive and search terms must be nonempty")
    args.term = [" ".join(term.split()) for term in args.term]
    try:
        return run(args)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
