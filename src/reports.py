from abc import ABC, abstractmethod
from typing import List, Tuple
from .models import EconomicRecord
from collections import defaultdict
import statistics


class BaseReport(ABC):
    name: str

    @abstractmethod
    def generate(self, records: List[EconomicRecord]) -> List[Tuple]:
        pass

    @abstractmethod
    def headers(self) -> List[str]:
        pass


class AverageGDPReport(BaseReport):
    name = "average-gdp"

    def generate(self, records: List[EconomicRecord]) -> List[Tuple[str, float]]:
        gdp_by_country = defaultdict(list)
        for record in records:
            gdp_by_country[record.country].append(record.gdp)

        result = [
            (country, round(statistics.mean(gdps), 2))
            for country, gdps in gdp_by_country.items()
        ]

        result.sort(key=lambda x: x[1], reverse=True)
        return result

    def headers(self) -> List[str]:
        return ["country", "gdp"]


REPORTS = {
    AverageGDPReport.name: AverageGDPReport,
}
