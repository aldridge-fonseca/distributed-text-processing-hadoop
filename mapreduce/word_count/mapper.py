import sys

# Word count mapper for Hadoop Streaming.
# Reads text from STDIN, emits "<word>\t1" for each word encountered.
for line in sys.stdin:
    line = line.strip()
    words = line.split()
    for word in words:
        # Tab-delimited output; the count for each word is 1.
        # Hadoop sorts this output by key (the word) before it
        # reaches the reducer.
        print(word, "\t", 1)
