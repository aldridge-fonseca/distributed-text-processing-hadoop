#!/usr/bin/env python
"""
DNA k-mer counting reducer for Hadoop Streaming.

Reads "<kmer>\t<count>" pairs from STDIN, aggregates the total count
per k-mer, and prints all k-mers sorted by count in descending order.
"""
from operator import itemgetter
import sys

mers = {}

for line in sys.stdin:
    line = line.strip()

    mer, count = line.split('\t', 1)

    if mer in mers:
        mers[mer] += int(count)
    else:
        mers[mer] = int(count)

# Sort by count descending and output.
sorted_mers = sorted(mers.items(), key=itemgetter(1), reverse=True)

for mer, value in sorted_mers:
    print("{}\t{}".format(mer, value))
