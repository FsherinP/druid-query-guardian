SELECT user_id, COUNT(DISTINCT session_id)
FROM events
GROUP BY user_id
