#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys

current_word = None
current_count = 0

for line in sys.stdin:
    line = line.rstrip("\n")
    if not line:
        continue
    word, cnt = line.split("\t", 1)
    try:
        cnt = int(cnt)
    except:
        continue

    if current_word == word:
        current_count += cnt
    else:
        if current_word is not None:
            print(f"{current_word}\t{current_count}")
        current_word = word
        current_count = cnt

# flush
if current_word is not None:
    print(f"{current_word}\t{current_count}")
