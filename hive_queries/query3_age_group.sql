-- Query 3: Count of 5-star ratings grouped by age.
INSERT OVERWRITE LOCAL DIRECTORY '/data/query3'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
SELECT u.age, COUNT(*) AS count
FROM users u
JOIN ratings r ON u.userid = r.userid
WHERE r.rating = 5
GROUP BY u.age;
