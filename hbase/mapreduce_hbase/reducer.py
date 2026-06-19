"""
MapReduce reducer that aggregates word counts and writes results to HBase.

Reads "<word>\t<count>" pairs from STDIN, sums the counts per word, then
groups words by their total count. Each group is written as a single row
in the HBase `word_count_by_value` table, where the row key is the count
and every word at that count becomes a column under the `data` family.

Example row in HBase:
    Row key: 19
    Columns: data:admired, data:aedile, data:amon, ...  (all with value '0')

Requires the HBase Thrift server on localhost:9090 and a pre-created table:
    create 'word_count_by_value', 'data'
"""
import sys
import happybase
from collections import defaultdict

connection = happybase.Connection('localhost', port=9090)
table = connection.table('word_count_by_value')
word_count_dict = defaultdict(int)

# Aggregate word counts from mapper output.
for line in sys.stdin:
    word, count = line.strip().split("\t")
    count = int(count)
    word_count_dict[word] += count

# Group words by their total count.
count_word_dict = defaultdict(list)
for word, count in word_count_dict.items():
    count_word_dict[count].append(word)

# Write each group as one row keyed by the count.
for count, words in count_word_dict.items():
    row_key = str(count)
    columns = {f"data:{word}": '0' for word in words}
    table.put(row_key, columns)
    print(f"Inserted row for count {row_key}: {len(words)} words")

connection.close()
