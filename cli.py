import typer
from analyzer.sql_parser import parse_query
from analyzer.risk_scorer import calculate_risk
from report.result_formatter import format_result

app = typer.Typer()

@app.command()
def analyze(query_file: str):
    with open(query_file, "r") as f:
        query = f.read()

    parsed = parse_query(query)
    result = calculate_risk(parsed)
    report = format_result(result)

    print(report)

if __name__ == "__main__":
    app()
