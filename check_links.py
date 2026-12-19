#!/usr/bin/env python3
"""Check HTTP(S) links in the site's HTML files using only the Python standard library."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener
import argparse
import socket
import sys


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href", "")
            if href.startswith(("http://", "https://")):
                self.links.append(href)


def check_url(url, timeout):
    opener = build_opener(HTTPRedirectHandler())
    for method in ("HEAD", "GET"):
        request = Request(
            url,
            method=method,
            headers={"User-Agent": "resource-hub-link-checker/1.0", "Range": "bytes=0-0"},
        )
        try:
            with opener.open(request, timeout=timeout) as response:
                return url, response.status, response.geturl(), ""
        except HTTPError as error:
            if method == "HEAD" and error.code in (403, 405, 501):
                continue
            return url, error.code, error.geturl(), ""
        except (URLError, TimeoutError, socket.timeout, OSError) as error:
            return url, None, "", str(error)
    return url, None, "", "GET request was not attempted"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", default=["resources.html", "index.html"])
    parser.add_argument("--timeout", type=float, default=15, help="seconds per request (default: 15)")
    parser.add_argument("--workers", type=int, default=8, help="parallel requests (default: 8)")
    args = parser.parse_args()

    urls = []
    for filename in args.files:
        try:
            with open(filename, encoding="utf-8") as html:
                links = LinkParser()
                links.feed(html.read())
        except OSError as error:
            print(f"ERROR {filename}: {error}", file=sys.stderr)
            return 2
        urls.extend(links.links)

    urls = list(dict.fromkeys(urls))
    if not urls:
        print("No HTTP(S) links found.")
        return 0

    failures = 0
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        pending = [executor.submit(check_url, url, args.timeout) for url in urls]
        for future in as_completed(pending):
            url, status, final_url, error = future.result()
            if status is None or status >= 400:
                failures += 1
            if status is None:
                print(f"ERROR {url} — {error}")
            elif final_url != url:
                print(f"{status} {url} -> {final_url}")
            else:
                print(f"{status} {url}")

    print(f"\nChecked {len(urls)} unique URLs; {failures} failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
