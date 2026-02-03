import argparse
from tabulate import tabulate
from src.reader import read_csv_files
from src.reports import REPORTS
from src.logger import setup_logger

logger = setup_logger("cli")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--files", nargs="+", required=True, help="CSV file paths"
    )
    parser.add_argument(
        "--report", required=True, help="Report name"
    )
    args = parser.parse_args()

    report_class = REPORTS.get(args.report)
    if not report_class:
        logger.error("Report '%s' is not registered.", args.report)
        print(f"Error: Report '{args.report}' is not registered.")
        return

    try:
        records = read_csv_files(args.files)
        logger.info("Loaded %s records from %s file(s).", len(records), len(args.files))
    except FileNotFoundError as e:
        logger.error(str(e))
        print(f"Error: {e}")
        return

    report = report_class()
    table = report.generate(records)
    table = [(i+1, country, f"{float(gdp):,.2f}") for i, (country, gdp) in enumerate(table)]
    headers = [""] + report.headers()
    print(tabulate(table, headers=headers, tablefmt="grid"))


if __name__ == "__main__":
    main()
