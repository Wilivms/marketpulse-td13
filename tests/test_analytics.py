import pytest

from src.analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def row(date, close):
    return {"date": date, "ticker": "AAPL", "close": close}


def test_calculate_relative_performance_nominal():
    assert calculate_relative_performance(6.0, 2.0) == 4.0


def test_calculate_period_return_known_value():
    prices = [row("2026-09-01", 100.0), row("2026-09-30", 106.48)]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_base_100_single_observation():
    result = calculate_base_100([row("2026-09-01", 250.0)])
    assert result[0]["value"] == 100.0


def test_calculate_period_return_empty_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])


def test_align_series_keeps_only_common_dates():
    instrument = [row("2026-09-01", 1.0), row("2026-09-02", 2.0)]
    benchmark = [row("2026-09-02", 3.0), row("2026-09-03", 4.0)]
    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)
    assert [r["date"] for r in aligned_instrument] == ["2026-09-02"]
    assert [r["date"] for r in aligned_benchmark] == ["2026-09-02"]


def test_calculate_average_close_known_value():
    prices = [row("2026-09-01", 100.0), row("2026-09-02", 110.0)]
    assert calculate_average_close(prices) == pytest.approx(105.0)


def test_align_series_duplicate_date_raises():
    instrument = [row("2026-09-01", 1.0), row("2026-09-01", 2.0)]
    with pytest.raises(ValueError):
        align_series(instrument, [row("2026-09-01", 3.0)])
