from analyzer.metadata_store import *
from config import *

def calculate_risk(parsed_query):
    score = 0
    reasons = []

    if parsed_query["has_distinct"]:
        score += DISTINCT_SCORE
        reasons.append("DISTINCT is expensive in Druid")

    if parsed_query["has_join"]:
        score += JOIN_SCORE
        reasons.append("JOIN detected")

    if not parsed_query["has_time_filter"]:
        score += NO_TIME_FILTER_SCORE
        reasons.append("No time filter detected")

    for col in parsed_query["group_by_columns"]:
        if COLUMN_CARDINALITY.get(col) == "HIGH":
            score += HIGH_CARDINALITY_SCORE
            reasons.append(f"High-cardinality group by: {col}")

    if score >= HIGH_RISK_THRESHOLD:
        level = "HIGH"
    elif score >= MEDIUM_RISK_THRESHOLD:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "risk_score": score,
        "risk_level": level,
        "reasons": reasons
    }
