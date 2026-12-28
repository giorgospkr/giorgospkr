-- Count each session once. Events may arrive out of order.
WITH searches AS (
  SELECT session, MIN(tick) AS start FROM events WHERE stage='search' GROUP BY session
), clicks AS (
  SELECT session, MIN(tick) AS clicked FROM searches JOIN events USING(session)
  WHERE stage='click' AND tick > start GROUP BY session
), purchases AS (
  SELECT DISTINCT session FROM clicks JOIN events USING(session)
  WHERE stage='purchase' AND tick > clicked
)
SELECT COUNT(*), COUNT(clicks.session), COUNT(purchases.session)
FROM searches LEFT JOIN clicks USING(session) LEFT JOIN purchases USING(session);
