-- Create the movies table.
-- Source data is pipe-delimited (u.item).
CREATE TABLE movies (
    movieid INT,
    title STRING,
    release_date STRING,
    video_release_date STRING,
    imdb_url STRING,
    genres ARRAY<INT>
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
COLLECTION ITEMS TERMINATED BY '|'
STORED AS TEXTFILE;

-- Create the ratings table.
-- Source data is tab-delimited (u.data).
CREATE TABLE ratings (
    userid INT,
    movieid INT,
    rating INT,
    timestamp BIGINT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '\t'
STORED AS TEXTFILE;

-- Create the users table.
-- Source data is pipe-delimited (u.user).
CREATE TABLE users (
    userid INT,
    age INT,
    gender STRING,
    occupation STRING,
    zipcode STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE;
