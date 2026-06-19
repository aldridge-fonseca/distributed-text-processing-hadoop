-- Load source data files into the Hive tables.
-- Adjust the INPATH to match where the files are mounted inside the container.
LOAD DATA LOCAL INPATH '/data/u.item' OVERWRITE INTO TABLE movies;
LOAD DATA LOCAL INPATH '/data/u.data' OVERWRITE INTO TABLE ratings;
LOAD DATA LOCAL INPATH '/data/u.user' OVERWRITE INTO TABLE users;
