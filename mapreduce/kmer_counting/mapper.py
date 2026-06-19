#!/usr/bin/env python
"""
DNA k-mer counting mapper for Hadoop Streaming.

Extracts overlapping k-mers (default k=9) from a DNA sequence read
line-by-line from STDIN. A sliding buffer carries the last (k-1)
characters from the previous line so that k-mers spanning line
boundaries are not missed.

Emits "<kmer>\t1" for each overlapping k-mer.
"""
import sys

mer = 9  # k-mer size
previous_line_buffer = ""  # Carries the last (k-1) chars across lines

for line in sys.stdin:
    current_line = line.strip()

    # Prepend the tail of the previous line so k-mers that cross
    # line boundaries are captured.
    combined_line = previous_line_buffer + current_line

    # Slide a window of length `mer` across the combined string.
    for m in range(len(combined_line) - mer + 1):
        print("{}\t{}".format(combined_line[m:m + mer], 1))

    # Keep the last (mer-1) characters for the next iteration.
    previous_line_buffer = current_line[-(mer - 1):]
