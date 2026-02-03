from src.reports import AverageGDPReport


def test_average_gdp_report(sample_records):
    report = AverageGDPReport()
    result = report.generate(sample_records)

    assert result[0][0] == "United States"
    assert result[0][1] == 21000.0
    assert result[1][0] == "China"
    assert result[1][1] == 15500.0


def test_headers():
    report = AverageGDPReport()
    headers = report.headers()
    assert headers == ["country", "gdp"]
