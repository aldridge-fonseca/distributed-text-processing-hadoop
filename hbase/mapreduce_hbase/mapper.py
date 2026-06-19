"""
MapReduce mapper that reads text lines from HBase and emits word counts.

Scans every row in the HBase `words` table, extracts the line stored in
the `data:line` column, splits it into words, and emits "<word>\t1"
for each word. This output is consumed by the reducer.

Requires the HBase Thrift server to be running on localhost:9090.
"""
import sys
import happybase

connection = happybase.Connection('localhost', port=9090)
table = connection.table('words')

for row_key, row_data in table.scan():
    line = row_data[b'data:line'].decode('utf-8')
    words = line.split()
    for word in words:
        print(f"{word}\t1")

connection.close()
