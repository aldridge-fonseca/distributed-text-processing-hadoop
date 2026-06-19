# Distributed Text Processing with Hadoop

A distributed text processing pipeline that progresses from raw MapReduce jobs to a full Big Data stack (Hadoop, HBase, Hive, Presto) running in Docker.

## Overview

This project demonstrates four things:

1. **MapReduce word count** on a Bible + Shakespeare text corpus using Hadoop Streaming with Python.
2. **DNA k-mer counting** on E. coli and human genome sequences, including a memory-efficient streaming mapper.
3. **A Dockerized Big Data cluster** with HDFS, Hive, HBase, and Presto.
4. **HBase integration** -- loading text into HBase, running MapReduce over HBase tables, and querying by word frequency.

## Architecture

The diagram below shows how the client interacts with each service and how the
services share storage. The stack runs entirely through Docker Compose:

```
                         ┌─────────────────────────────────────────────┐
                         │              Client / User                  │
                         │   (beeline, hbase shell, presto CLI, MR)    │
                         └──────────────────────┬──────────────────────┘
                                                │
            ┌───────────────────┬───────────────┼───────────────┬───────────────────┐
            │                   │               │               │                   │
            ▼                   ▼               ▼               ▼                   ▼
   ┌─────────────────┐ ┌─────────────────┐ ┌─────────────┐ ┌─────────────┐ ┌───────────────┐
   │   Hive Server   │ │   Presto        │ │   HBase     │ │  MapReduce  │ │  HDFS Web UI  │
   │   (port 10000)  │ │   (port 8080)   │ │ (9090/16010)│ │  (Streaming)│ │  (port 50070) │
   │   HiveQL exec   │ │ Query federation│ │ NoSQL K/V   │ │  jobs       │ │               │
   └────────┬────────┘ └────────┬────────┘ └──────┬──────┘ └──────┬──────┘ └───────┬───────┘
            │                   │                 │               │               │
            │            ┌──────┴──────┐          │               │               │
            │            │  queries    │          │               │               │
            │            └──────┬──────┘          │               │               │
            ▼                   ▼                 ▼               ▼               ▼
   ┌─────────────────┐ ┌─────────────────────────────────────────────────────────────┐
   │  Hive Metastore │ │                        HDFS                                │
   │  (port 9083)    │ │   ┌──────────────┐        ┌──────────────┐                  │
   │  table metadata │ │   │   Namenode   │◀──────▶│   Datanode   │                  │
   └────────┬────────┘ │   │  (metadata)  │        │ (data blocks)│                  │
            │          │   └──────────────┘        └──────────────┘                  │
            ▼          └─────────────────────────────────────────────────────────────┘
   ┌─────────────────┐                          ▲              ▲              ▲
   │   PostgreSQL    │──────────────────────────┘              │              │
   │  (metastore DB) │  Hive/Presto read from HDFS             │              │
   └─────────────────┘                          │              │              │
                                                 │              │              │
                              HBase stores data in HDFS ───────┘              │
                              MapReduce reads/writes HDFS ────────────────────┘
```

- **HDFS** (Namenode + Datanode) is the shared storage layer for every service.
- **Hive** (Server + Metastore + PostgreSQL) translates HiveQL into MapReduce
  jobs over HDFS; the Metastore keeps table metadata in PostgreSQL.
- **HBase** provides fast key-value lookups and stores its data on HDFS.
- **Presto** federates queries across Hive and HBase for low-latency analytics.
- **MapReduce** jobs run against data stored in HDFS (and HBase tables).

| Service | Image | Port | Purpose |
|---------|-------|------|---------|
| Namenode | bde2020/hadoop-namenode | 50070 | HDFS metadata |
| Datanode | bde2020/hadoop-datanode | 50075 | HDFS data blocks |
| Hive Server | bde2020/hive | 10000 | HiveQL query execution |
| Hive Metastore | bde2020/hive | 9083 | Table metadata (backed by PostgreSQL) |
| HBase | dajobe/hbase | 9090, 16010 | NoSQL store (Thrift + web UI) |
| Presto | shawnzhu/prestodb | 8080 | Low-latency SQL engine |

## MapReduce word count example

The diagram below shows a concrete word-count example with actual data at each stage, so the transformation at each step is visible:

![MapReduce word count example](figures/mapreduce_flow.png)

## Project Structure

```
.
├── docker-compose.yml          # Cluster definition
├── hadoop-hive.env             # Shared Hadoop/Hive environment variables
├── mapreduce/
│   ├── word_count/             # Classic Hadoop Streaming word count
│   └── kmer_counting/          # DNA 9-mer counting with streaming mapper
├── hbase/
│   ├── load_hbase.py           # Load text lines into HBase
│   ├── mapreduce_hbase/        # MapReduce job reading/writing HBase tables
│   └── query_hbase.py          # Query words by frequency from HBase
├── hive_queries/               # HiveQL scripts + result files
├── figures/                    # Architecture and result visualizations
├── data/                       # Data corpus documentation
├── powerbi/                    # Power BI dashboard documentation
└── report/
    └── report.pdf              # Full technical report
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.8+ (for running mapper/reducer scripts locally or inside containers)
- The `happybase` Python package (for HBase scripts)

### 1. Start the cluster

```bash
docker-compose up -d
```

Wait for all services to become healthy. Check the HDFS web UI at `http://localhost:50070` and HBase web UI at `http://localhost:16010`.

### 2. Run MapReduce word count

Upload a text file to HDFS, then run the Hadoop Streaming job:

```bash
# Inside the namenode container
hadoop fs -put /data/corpus.txt /input
hadoop jar hadoop-streaming-*.jar \
    -file /data/mapreduce/word_count/mapper.py \
    -mapper "python3 mapper.py" \
    -file /data/mapreduce/word_count/reducer.py \
    -reducer "python3 reducer.py" \
    -input /input \
    -output /output
hadoop fs -cat /output/part-* | head
```

### 3. Run DNA k-mer counting

Same pattern, using the k-mer mapper and reducer:

```bash
hadoop jar hadoop-streaming-*.jar \
    -file /data/mapreduce/kmer_counting/mapper.py \
    -mapper "python3 mapper.py" \
    -file /data/mapreduce/kmer_counting/reducer.py \
    -reducer "python3 reducer.py" \
    -input /genome_input \
    -output /kmer_output
```

### 4. Load data into HBase and run MapReduce

```bash
# Create the tables in the HBase shell
echo "create 'words', 'data'" | hbase shell
echo "create 'word_count_by_value', 'data'" | hbase shell

# Load the corpus
cat bible+shakes.txt | python hbase/load_hbase.py

# Run the MapReduce job (mapper reads from HBase, reducer writes to HBase)
hadoop jar hadoop-streaming-*.jar \
    -file hbase/mapreduce_hbase/mapper.py \
    -mapper "python3 mapper.py" \
    -file hbase/mapreduce_hbase/reducer.py \
    -reducer "python3 reducer.py" \
    -input /dummy_input \
    -output /hbase_output

# Query words by count
python hbase/query_hbase.py 19
```

### 5. Run Hive queries

```bash
docker-compose exec hive-server bash
/opt/hive/bin/beeline -u jdbc:hive2://localhost:10000
```

Then run the SQL files from `hive_queries/` in order: `create_tables.sql`, `load_data.sql`, then the query files.

## Results

### Word Count

Top 5 most frequent words in the Bible + Shakespeare corpus:

| Word | Count |
|------|-------|
| the | 93,739 |
| and | 79,182 |
| of | 53,121 |
| to | 33,929 |
| I | 30,240 |

![Top 10 words](figures/word_count_top10.png)

### DNA K-mer Counting

Most frequent 9-mer in E. coli: **CAGCGCCAG** (294 occurrences).

![E. coli 9-mers](figures/kmer_ecoli_top10.png)

### Hive Analytics

5-star ratings by occupation (MovieLens dataset):

![Ratings by occupation](figures/hive_query1_occupation.png)

5-star ratings by age group:

![Ratings by age](figures/hive_query3_age.png)

## Components

- **mapreduce/word_count/** -- Standard Hadoop Streaming word count. Mapper emits `<word, 1>`, reducer sums counts per word.
- **mapreduce/kmer_counting/** -- Overlapping 9-mer extraction from DNA sequences. The mapper uses a sliding buffer to handle k-mers that span line boundaries, keeping memory usage constant.
- **hbase/load_hbase.py** -- Reads text lines from STDIN and inserts them into the HBase `words` table with auto-incrementing row keys.
- **hbase/mapreduce_hbase/** -- A MapReduce job where the mapper scans the HBase `words` table via Thrift and the reducer writes aggregated results to the `word_count_by_value` table.
- **hbase/query_hbase.py** -- Looks up all words that occur at a given frequency by fetching a single row from HBase.
- **hive_queries/** -- HiveQL scripts for creating tables, loading data, and running analytical queries with result files.

## Report

The full technical report is at [report/report.pdf](report/report.pdf). It covers the architecture, implementation details, all results, and challenges encountered.

## License

MIT -- see [LICENSE](LICENSE).
