COLUMN_CARDINALITY = {
    "user_id": "HIGH",
    "session_id": "HIGH",
    "country": "LOW",
    "device_type": "LOW"
}

HIGH_CARDINALITY_SCORE = 20
DISTINCT_SCORE = 30
NO_TIME_FILTER_SCORE = 40
LARGE_TIME_RANGE_SCORE = 25
JOIN_SCORE = 15
