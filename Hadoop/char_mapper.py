#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys

for line in sys.stdin:
    # Count everything except newline; keep spaces, tabs, punctuation, Unicode
    for ch in line.rstrip("\n"):
        print(f"{ch}\t1")
