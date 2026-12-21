import runpy

import pytest

from currency_report import CurrencyReport


@pytest.fixture
def report():
    return CurrencyReport([
        {"cc": "USD", "rate": 40.0},
        {"cc": "EUR", "rate": 44.0},
        {"cc": "USD", "rate": 42.0},
    ])


def test_rates_for_ignores_case(report):
    assert report.rates_for("usd") == [40.0, 42.0]


def test_rates_for_missing_currency(report):
    assert report.rates_for("GBP") == []


def test_average_rate(report):
    assert report.average_rate("USD") == 41.0


def test_average_rate_missing(report):
    with pytest.raises(ValueError):
        report.average_rate("GBP")


def test_rate_range(report):
    assert report.rate_range("USD") == (40.0, 42.0)


def test_rate_range_single_rate(report):
    assert report.rate_range("EUR") == (44.0, 44.0)


def test_rate_range_missing(report):
    with pytest.raises(ValueError):
        report.rate_range("GBP")


def test_percent_change(report):
    assert report.percent_change("USD") == pytest.approx(5.0)


def test_percent_change_single_rate(report):
    with pytest.raises(ValueError):
        report.percent_change("EUR")


def test_percent_change_zero_initial_rate():
    report = CurrencyReport([{"cc": "USD", "rate": 0}, {"cc": "USD", "rate": 1}])
    with pytest.raises(ValueError):
        report.percent_change("USD")


def test_program_output(capsys):
    runpy.run_module("currency_report", run_name="__main__")
    output = capsys.readouterr().out
    assert "Average USD rate: 40.5" in output
    assert "USD range: (40.0, 41.0)" in output
    assert "USD change (%): 2.5" in output
