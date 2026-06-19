from operator import itemgetter
import sys

# Word count reducer for Hadoop Streaming.
# Reads "<word>\t<count>" pairs from STDIN (sorted by key by Hadoop),
# aggregates counts per word, and writes "<word>\t<total>" to STDOUT.
current_word = None
current_count = 0
word = None

for line in sys.stdin:
    line = line.strip()

    # Parse the key-value pair produced by the mapper.
    word, count = line.split('\t', 1)

    try:
        count = int(count)
    except ValueError:
        # Skip lines where the count is not a number.
        continue

    # Because Hadoop sorts map output by key, all identical words
    # arrive consecutively. We accumulate until the key changes.
    if current_word == word:
        current_count += count
    else:
        if current_word:
            print(current_word, "\t", current_count)
        current_count = count
        current_word = word

# Output the last word.
if current_word == word:
    print(current_word, "\t", current_count)
