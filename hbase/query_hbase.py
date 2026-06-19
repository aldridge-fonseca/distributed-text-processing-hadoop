"""
Query the HBase word_count_by_value table by word count.

Given a word count as a command-line argument, fetches the corresponding
row from HBase and prints all words that occur exactly that many times
in the corpus.

Usage:
    python query_hbase.py <word_count>

Example:
    python query_hbase.py 19
    # Fetching row for word count = 19...
    # Words with count 19: admired, aedile, amon, apply, apprehend, ...

Prerequisites:
    - HBase Thrift server running on localhost:9090.
    - The `word_count_by_value` table must be populated (see the
      MapReduce reducer in hbase/mapreduce_hbase/).
"""
import sys
import happybase


def main():
    if len(sys.argv) != 2:
        print("Usage: python query_hbase.py <word_count>")
        sys.exit(1)

    count = sys.argv[1]

    connection = happybase.Connection('localhost')
    table = connection.table('word_count_by_value')
    print(f"Fetching row for word count = {count}...")
    row = table.row(count.encode('utf-8'))

    if not row:
        print(f"No data found for word count = {count}.")
        sys.exit(0)

    words = []
    for column, value in row.items():
        if column.startswith(b'data:'):
            word = column.split(b':', 1)[1].decode('utf-8')
            words.append(word)

    if words:
        print(f"Words with count {count}: {', '.join(words)}")
    else:
        print(f"No words found in 'data' column family for count {count}.")


if __name__ == "__main__":
    main()
