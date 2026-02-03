import sys
from src.cli import main


def test_cli_with_temp_csv(temp_csv_file, monkeypatch, capsys):
    monkeypatch.setattr(
        sys, "argv", ["cli.py", "--files", temp_csv_file, "--report", "average-gdp"]
    )
    main()
    captured = capsys.readouterr()
    assert "country" in captured.out
    assert "gdp" in captured.out
    assert "United States" in captured.out
    assert "China" in captured.out
    assert "21,000.00" in captured.out or "21000.00" in captured.out
    assert "15,500.00" in captured.out or "15500.00" in captured.out


def test_cli_unknown_report(temp_csv_file, monkeypatch, capsys):
    monkeypatch.setattr(
        sys,
        "argv",
        ["cli.py", "--files", temp_csv_file, "--report", "nonexistent-report"],
    )
    main()
    captured = capsys.readouterr()
    assert "Error: Report 'nonexistent-report' is not registered." in captured.out


def test_cli_missing_file(monkeypatch, capsys):
    monkeypatch.setattr(
        sys, "argv", ["cli.py", "--files", "nonexistent.csv", "--report", "average-gdp"]
    )
    main()
    captured = capsys.readouterr()
    assert "Error: File not found: nonexistent.csv" in captured.out
