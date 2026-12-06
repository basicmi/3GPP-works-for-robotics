#!/usr/bin/env python3
"""Search a public directory or collect one public 3GPP source."""
import argparse
import hashlib
import io
import json
import re
import shutil
import subprocess
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urljoin, urlsplit
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from xml.etree import ElementTree
from zipfile import ZipFile

OFFICIAL = {"www.3gpp.org", "ftp.3gpp.org", "portal.3gpp.org", "www.etsi.org"}
MAX_DOWNLOAD = 64 * 1024**2
MAX_EXPANDED = 128 * 1024**2
WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def check_url(url, fixture):
    parsed = urlsplit(url)
    if fixture and parsed.scheme == "http" and parsed.hostname == "127.0.0.1":
        return
    if parsed.scheme != "https" or parsed.netloc not in OFFICIAL:
        raise ValueError(f"Unsupported source URL: {url}")


def fetch(url, fixture):
    check_url(url, fixture)

    class OfficialRedirects(HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            check_url(newurl, fixture)
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    request = Request(url, headers={"User-Agent": "3GPP-Research-Collector/1.0"})
    with build_opener(OfficialRedirects()).open(request, timeout=30) as response:
        data = response.read(MAX_DOWNLOAD + 1)
        if len(data) > MAX_DOWNLOAD:
            raise ValueError("Download exceeds size limit")
        return response.url, data


class DirectoryLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)


def find_sources(url, terms, fixture):
    final_url, body = fetch(url, fixture)
    parser = DirectoryLinks()
    parser.feed(body.decode("utf-8", errors="replace"))
    terms = [term.casefold() for term in terms]
    for url in sorted({urljoin(final_url, href) for href in parser.links}):
        path = unquote(urlsplit(url).path)
        if not all(term in path.casefold() for term in terms):
            continue
        try:
            check_url(url, fixture)
        except ValueError:
            continue
        yield url


def validate_archive(archive):
    entries = archive.infolist()
    if len(entries) > 300 or sum(entry.file_size for entry in entries) > MAX_EXPANDED:
        raise ValueError("ZIP exceeds file count or expanded size limit")
    names = set()
    for entry in entries:
        name = entry.filename
        path = PurePosixPath(name)
        if (not path.parts or path.is_absolute() or ".." in path.parts
                or "\\" in name or ":" in name
                or (entry.external_attr >> 16) & 0o170000 == 0o120000
                or path in names):
            raise ValueError(f"Unsafe or duplicate ZIP entry: {name}")
        names.add(path)
    damaged = archive.testzip()
    if damaged:
        raise ValueError(f"ZIP CRC failed: {damaged}")
    return entries


def docx_text(data):
    with ZipFile(io.BytesIO(data)) as archive:
        validate_archive(archive)
        root = ElementTree.fromstring(archive.read("word/document.xml"))
    return "\n".join(
        "".join(node.text or "" for node in paragraph.iter(WORD_NS + "t"))
        for paragraph in root.iter(WORD_NS + "p")
    )


def extract_document(source, output):
    suffix = source.suffix.lower()
    if suffix == ".docx":
        output.write_text(docx_text(source.read_bytes()), encoding="utf-8")
    elif suffix == ".pdf":
        subprocess.run(["pdftotext", "-layout", str(source), str(output)],
                       check=True, timeout=60)
    elif suffix == ".doc":
        if not shutil.which("antiword"):
            return "needs antiword"
        with output.open("wb") as destination:
            subprocess.run(["antiword", str(source)], stdout=destination,
                           check=True, timeout=60)
    else:
        return "unsupported format"
    return "extracted" if output.read_text(errors="replace").strip() else "no text extracted"


def collect(url, destination, fixture):
    final_url, data = fetch(url, fixture)
    source_name = PurePosixPath(unquote(urlsplit(final_url).path)).name
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", source_name):
        raise ValueError("Unsupported source filename")
    archive_entries = []
    if Path(source_name).suffix.lower() == ".zip":
        with ZipFile(io.BytesIO(data)) as archive:
            archive_entries = validate_archive(archive)
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=False)
    source = destination / source_name
    source.write_bytes(data)
    documents = [source]
    if archive_entries:
        documents = []
        with ZipFile(io.BytesIO(data)) as archive:
            for entry in archive_entries:
                if entry.is_dir():
                    continue
                document = destination / "files" / entry.filename
                document.parent.mkdir(parents=True, exist_ok=True)
                document.write_bytes(archive.read(entry))
                documents.append(document)
    results = []
    for document in documents:
        relative = document.relative_to(destination)
        output = destination / "text" / relative.parent / (relative.name + ".txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        try:
            status = extract_document(document, output)
        except (OSError, ValueError, KeyError, ElementTree.ParseError, subprocess.SubprocessError) as error:
            status = f"extraction failed: {error}"
        results.append({"file": str(relative), "status": status,
                        "text": str(output.relative_to(destination)) if status == "extracted" else None})
    receipt = {
        "requested_url": url, "resolved_url": final_url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
        "documents": results,
    }
    (destination / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(destination / "receipt.json")
    return int(not any(document["status"] == "extracted" for document in results))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", action="store_true", help="allow a loopback test fixture")
    commands = parser.add_subparsers(dest="command", required=True)
    lookup = commands.add_parser("search")
    lookup.add_argument("url")
    lookup.add_argument("terms", nargs="*")
    ingest = commands.add_parser("collect")
    ingest.add_argument("url")
    ingest.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "search":
            for url in find_sources(args.url, args.terms, args.fixture):
                print(url)
            return 0
        return collect(args.url, args.destination, args.fixture)
    except URLError as error:
        parser.exit(1, f"Request failed for {args.url}: {error.reason}\n")


if __name__ == "__main__":
    raise SystemExit(main())
