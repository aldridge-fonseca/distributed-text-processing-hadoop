"""
Load text lines into an HBase table.

Reads lines from STDIN and inserts each non-empty line into the HBase
`words` table. Each line gets a monotonically increasing integer row
key, with the line text stored in the `data:line` column.

Usage (inside the HBase container or with Thrift reachable):
    cat corpus.txt | python load_hbase.py

Prerequisites:
    - HBase Thrift server running and reachable on the configured host/port.
    - A table named `words` with column family `data` must already exist:
        create 'words', 'data'
"""
import sys
import happybase


def connect_to_hbase(host='localhost', port=9090):
    """Connect to HBase via the Thrift interface using HappyBase."""
    connection = happybase.Connection(host, port=port)
    connection.open()
    return connection


hbase_connection = connect_to_hbase()
table_name = 'words'
table = hbase_connection.table(table_name)

# Assign a unique row key for each line.
row_id = 0
for line in sys.stdin:
    line = line.strip()
    if line:
        row_id += 1
        row_key = row_id
        table.put(row_key, {'data:line': line})
        print(f"Inserted row {row_key}: {line}")

hbase_connection.close()
