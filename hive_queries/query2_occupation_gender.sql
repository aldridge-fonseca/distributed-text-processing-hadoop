-- Query 2: Count of 5-star ratings grouped by occupation and gender.
INSERT OVERWRITE LOCAL DIRECTORY '/data/query2'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
SELECT u.occupation, u.gender, COUNT(*) AS count
FROM users u
JOIN ratings r ON u.userid = r.userid
WHERE r.rating = 5
GROUP BY u.occupation, u.gender;
