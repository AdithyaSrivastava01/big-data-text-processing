#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys

min_word, min_cnt = None, None
max_word, max_cnt = None, None

for line in sys.stdin:
    line = line.rstrip("\n")
    if not line:
        continue
    try:
        word, cnt = line.split("\t", 1)
        cnt = int(cnt)
    except:
        continue

    if min_cnt is None or cnt < min_cnt or (cnt == min_cnt and word < min_word):
        min_word, min_cnt = word, cnt
    if max_cnt is None or cnt > max_cnt or (cnt == max_cnt and word < max_word):
        max_word, max_cnt = word, cnt

# Output as two lines
if min_word is not None:
    print(f"MIN\t{min_word}\t{min_cnt}")
if max_word is not None:
    print(f"MAX\t{max_word}\t{max_cnt}")
