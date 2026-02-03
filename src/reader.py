import csv
from pathlib import Path
from typing import List
from .models import EconomicRecord


def read_csv_files(files: list[str]) -> List[EconomicRecord]:
    records: List[EconomicRecord] = []

    for file_path in files:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        with path.open(newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                record = EconomicRecord(
                    country=row["country"],
                    year=int(row["year"]),
                    gdp=float(row["gdp"]),
                    gdp_growth=float(row["gdp_growth"]),
                    inflation=float(row["inflation"]),
                    unemployment=float(row["unemployment"]),
                    population=int(row["population"]),
                    continent=row["continent"],
                )
                records.append(record)
    return records
