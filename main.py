#!/usr/bin/env python3
"""Make.fun One Line, 2027 - deterministic one-sentence prediction."""

import os

sentence = "In 2027, gold requests a firmware update while five nations adopt Bitcoin as legal tender."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)