import pytest
from src.reader import read_csv_files
from src.models import EconomicRecord   


def test_read_example_files(example_csv_files):
    records = read_csv_files([str(f) for f in example_csv_files])
    assert len(records) > 0

    record = records[0]
    assert isinstance(record, EconomicRecord)
    assert hasattr(record, "country")
    assert hasattr(record, "gdp")
    assert hasattr(record, "year")


def test_file_not_found():
    from pathlib import Path
    nonexist_file = Path("examples/nonexistent.csv")
    with pytest.raises(FileNotFoundError):
        read_csv_files([str(nonexist_file)])
