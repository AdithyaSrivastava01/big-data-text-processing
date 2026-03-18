#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys, re

WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")  # words like can't, it's

for line in sys.stdin:
    for w in WORD_RE.findall(line):
        print(f"{w.lower()}\t1")
