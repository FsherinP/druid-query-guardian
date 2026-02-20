import sqlparse
import re

def parse_query(query):
    parsed = sqlparse.parse(query)[0]
    query_lower = query.lower()

    return {
        "has_distinct": "distinct" in query_lower,
        "has_join": "join" in query_lower,
        "group_by_columns": extract_group_by(query_lower),
        "has_time_filter": "__time" in query_lower or "date" in query_lower
    }

def extract_group_by(query):
    match = re.search(r"group by (.+)", query)
    if match:
        cols = match.group(1).split(",")
        return [c.strip() for c in cols]
    return []
