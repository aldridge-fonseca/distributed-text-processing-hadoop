# Data

This directory is the volume mount point for the Docker cluster. The `docker-compose.yml` maps `./data` into the namenode container at `/data`, making files available to HDFS, Hive, and HBase.

## Text Corpus: bible+shakes.txt

The primary text corpus is a combined file of the King James Bible and the complete works of Shakespeare. It is approximately 9 MB in size and contains plain text with whitespace-separated words (no punctuation).

**This file is not included in the repository** due to its size. To use it:

1. Obtain the file from a source such as the [Gutenberg Project](https://www.gutenberg.org/) or a standard Hadoop examples distribution.
2. Place it in this directory as `bible+shakes.txt`.
3. The file should be plain text, one line per sentence or paragraph, with words separated by whitespace.

### Expected format

```
holy bible authorized king james version textfile
and god said let the waters under the heaven be gathered together unto one place
and let the dry land appear and it was so
...
```

Each line becomes one row in the HBase `words` table when loaded via `hbase/load_hbase.py`.

## MovieLens Dataset

The Hive queries use the MovieLens 100K dataset, which consists of three files:

- `u.data` -- 100,000 ratings (userid, movieid, rating, timestamp), tab-delimited.
- `u.item` -- 1,682 movies (movieid, title, release date, genres), pipe-delimited.
- `u.user` -- 943 users (userid, age, gender, occupation, zip code), pipe-delimited.

**These files are not included in the repository.** Download them from the [MovieLens 100K dataset page](https://grouplens.org/datasets/movielens/100k/) and place them in this directory.

## Usage with Docker

Once the data files are placed here, they are accessible inside the containers at `/data`. For example, to load data into Hive:

```sql
LOAD DATA LOCAL INPATH '/data/u.item' OVERWRITE INTO TABLE movies;
LOAD DATA LOCAL INPATH '/data/u.data' OVERWRITE INTO TABLE ratings;
LOAD DATA LOCAL INPATH '/data/u.user' OVERWRITE INTO TABLE users;
```

And to load the text corpus into HBase:

```bash
cat /data/bible+shakes.txt | python /data/hbase/load_hbase.py
```
