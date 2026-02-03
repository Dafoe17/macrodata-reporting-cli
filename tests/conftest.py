import pytest
from pathlib import Path
from src.models import EconomicRecord
import os

SAMPLE_DATA = [
    {
        "country": "United States",
        "year": 2022,
        "gdp": 20000,
        "gdp_growth": 2,
        "inflation": 3,
        "unemployment": 4,
        "population": 330,
        "continent": "North America",
    },
    {
        "country": "United States",
        "year": 2023,
        "gdp": 22000,
        "gdp_growth": 1,
        "inflation": 2,
        "unemployment": 3,
        "population": 332,
        "continent": "North America",
    },
    {
        "country": "China",
        "year": 2022,
        "gdp": 15000,
        "gdp_growth": 5,
        "inflation": 2,
        "unemployment": 5,
        "population": 1400,
        "continent": "Asia",
    },
    {
        "country": "China",
        "year": 2023,
        "gdp": 16000,
        "gdp_growth": 4,
        "inflation": 2,
        "unemployment": 4,
        "population": 1410,
        "continent": "Asia",
    },
]


@pytest.fixture
def example_csv_files():
    base_path = Path(__file__).parent.parent / "examples"
    return list(base_path.glob("*.csv"))


@pytest.fixture
def sample_records():
    return [EconomicRecord(**row) for row in SAMPLE_DATA]


@pytest.fixture
def temp_csv_file(tmp_path, sample_records):
    file_path = tmp_path / "data.csv"
    headers = [
        "country",
        "year",
        "gdp",
        "gdp_growth",
        "inflation",
        "unemployment",
        "population",
        "continent",
    ]
    lines = [",".join(headers)]
    for rec in sample_records:
        line = f"{rec.country},{rec.year},{rec.gdp},{rec.gdp_growth},{rec.inflation},{rec.unemployment},{rec.population},{rec.continent}"
        lines.append(line)

    file_path.write_text("\n".join(lines))
    return str(file_path)


@pytest.fixture
def cli_cmd():
    src_path = os.path.abspath("src")
    env = os.environ.copy()
    env["PYTHONPATH"] = src_path
    return ["poetry", "run", "python", "-m", "cli"], env
