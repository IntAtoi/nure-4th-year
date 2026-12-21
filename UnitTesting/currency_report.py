"""Analysis of NBU currency rates used in the network programming exercises."""

from statistics import mean


class CurrencyReport:
    def __init__(self, records):
        self.records = list(records)

    def rates_for(self, currency):
        """Return rates for a currency in the input order."""
        return [
            float(record["rate"])
            for record in self.records
            if record["cc"].upper() == currency.upper()
        ]

    def average_rate(self, currency):
        rates = self.rates_for(currency)
        if not rates:
            raise ValueError("No rates for this currency")
        return mean(rates)

    def rate_range(self, currency):
        rates = self.rates_for(currency)
        if not rates:
            raise ValueError("No rates for this currency")
        return min(rates), max(rates)

    def percent_change(self, currency):
        """Calculate change from the first to the last input rate."""
        rates = self.rates_for(currency)
        if len(rates) < 2 or rates[0] == 0:
            raise ValueError("Two rates and a nonzero initial rate are required")
        return (rates[-1] - rates[0]) / rates[0] * 100


if __name__ == "__main__":
    report = CurrencyReport([
        {"cc": "USD", "rate": 40.0},
        {"cc": "USD", "rate": 41.0},
    ])
    print("Average USD rate:", report.average_rate("USD"))
    print("USD range:", report.rate_range("USD"))
    print("USD change (%):", report.percent_change("USD"))
