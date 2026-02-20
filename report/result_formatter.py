def format_result(result):
    output = "\n=== Druid Query Risk Report ===\n"
    output += f"Risk Score: {result['risk_score']}\n"
    output += f"Risk Level: {result['risk_level']}\n\nReasons:\n"

    for reason in result["reasons"]:
        output += f"- {reason}\n"

    return output
