#!/usr/bin/env python3
"""Print quick info about a PDF file before processing it.

Added by rqstudio. Uses only the Python standard library.
Usage: python3 pdf_quick_info.py file.pdf
"""
import os
import re
import sys

def main(path):
    data = open(path, "rb").read()
    print(f"File: {path}")
    print(f"Size: {len(data) / 1024:.1f} KB")
    pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
    print(f"Pages (estimate): {pages}")
    title = re.search(rb"/Title\s*\(([^)]*)\)", data)
    if title:
        print(f"Title: {title.group(1).decode('utf-8', 'replace')}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 pdf_quick_info.py file.pdf")
        raise SystemExit(1)
    main(sys.argv[1])
