-- Query 1: Count of 5-star ratings grouped by occupation.
INSERT OVERWRITE LOCAL DIRECTORY '/data/query1'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
SELECT u.occupation, COUNT(*) AS count
FROM users u
JOIN ratings r ON u.userid = r.userid
WHERE r.rating = 5
GROUP BY u.occupation;
