#!/usr/bin/env python3
"""Measure HTTP download speed.

Downloads a URL several times in a row and prints the average request time,
the total amount of downloaded data and the download speed.
"""

import argparse
import http.client
import sys
import time
import urllib.parse
import urllib.request


def format_size(size: float) -> str:
    """Format a size in bytes, e.g. 1536 -> '1.50 KB'."""
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"


def download(url: str, timeout: float) -> int:
    """Download the whole response body and return its size in bytes."""
    request = urllib.request.Request(url, headers={"User-Agent": "download-speed/1.0"})
    size = 0
    with urllib.request.urlopen(request, timeout=timeout) as response:
        while chunk := response.read(64 * 1024):
            size += len(chunk)
    return size


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Measure HTTP download speed.")
    parser.add_argument("url", help="URL to download (http:// or https://)")
    parser.add_argument("-n", "--count", type=int, default=10, help="number of requests (default: 10)")
    parser.add_argument("-t", "--timeout", type=float, default=60, help="timeout per request in seconds (default: 60)")
    args = parser.parse_args()

    url = urllib.parse.urlsplit(args.url)
    if url.scheme not in ("http", "https") or not url.netloc:
        parser.error(f"invalid URL: {args.url} (expected http://... or https://...)")
    if args.count < 1:
        parser.error("number of requests must be at least 1")
    return args


def main() -> None:
    args = parse_args()
    print(f"Downloading {args.url} {args.count} times\n", flush=True)

    total_size = 0
    total_time = 0.0
    for i in range(1, args.count + 1):
        start = time.perf_counter()
        try:
            size = download(args.url, args.timeout)
        except (OSError, http.client.HTTPException) as e:
            sys.exit(f"Request {i} failed: {e}")
        elapsed = time.perf_counter() - start

        total_size += size
        total_time += elapsed
        print(f"Request {i:>2}: {format_size(size):>10} in {elapsed:.3f} s", flush=True)

    print()
    print(f"Average request time: {total_time / args.count:.3f} s")
    print(f"Total downloaded:     {format_size(total_size)}")
    print(f"Download speed:       {format_size(total_size / total_time)}/s")


if __name__ == "__main__":
    main()
