import pytest

from sce.collateral import project_balances

GOOD = {
    "balance": 100_000_000,
    "coupon": 0.08,
    "recovery_rate": 0.55,
    "lag": 2,
    "cdr": 0.02,
    "cpr": 0.20,
    "months": 12,
}

EXPECTED_MONTH_1 = {
    "beginning_balance": 100_000_000.00,
    "defaults": 168_214.26,
    "interest": 665_545.24,
    "prepayments": 1_839_247.92,
    "losses": 75_696.41,
    "recoveries": 0,
    "principal_cash": 1_839_247.92,
    "total_cash": 2_504_793.16,
    "ending_balance": 97_992_537.82,
}

EXPECTED_MONTH_3 = {
    "beginning_balance": 96_025_374.69,
    "defaults": 161_528.37,
    "interest": 639_092.31,
    "prepayments": 1_766_144.71,
    "losses": 72_687.77,
    "recoveries": 92_517.84,
    "principal_cash": 1_858_662.55,
    "total_cash": 2_497_754.86,
    "ending_balance": 94_097_701.61,
}


@pytest.fixture
def rows():
    return project_balances(**GOOD)


def test_balance_identity(rows: list):
    for row in rows:
        assert row["beginning_balance"] - row["ending_balance"] == pytest.approx(
            row["prepayments"] + row["defaults"]
        )


def test_continuity_end_month_to_beginning(rows: list):
    for i in range(len(rows) - 1):
        assert rows[i]["ending_balance"] == rows[i + 1]["beginning_balance"]


def test_default_splits(rows: list):
    for row in rows:
        assert row["defaults"] == pytest.approx(
            row["losses"] + (row["defaults"] * GOOD["recovery_rate"])
        )


def test_appropriate_row_count(rows: list):
    assert len(rows) == GOOD["months"]


def test_zero_rates():
    rows = project_balances(**{**GOOD, "cpr": 0, "cdr": 0})
    for row in rows:
        for col in ["defaults", "prepayments", "recoveries", "losses"]:
            assert row[col] == 0
        assert row["ending_balance"] == GOOD["balance"]
        assert row["interest"] == pytest.approx(GOOD["balance"] * GOOD["coupon"] / 12)


def test_recovery_timing(rows: list):
    for i in range(GOOD["lag"]):
        assert rows[i]["recoveries"] == 0
    for i in range(GOOD["lag"], len(rows)):
        assert rows[i]["recoveries"] == pytest.approx(
            rows[i - GOOD["lag"]]["defaults"] * GOOD["recovery_rate"]
        )


def test_lag_of_0():
    rows = project_balances(**{**GOOD, "lag": 0})
    for row in rows:
        assert row["recoveries"] == pytest.approx(
            row["defaults"] * GOOD["recovery_rate"]
        )


def test_expected_values_month_1(rows):
    for col, value in EXPECTED_MONTH_1.items():
        assert rows[0][col] == pytest.approx(value, abs=0.01)


def test_expected_values_month_3(rows):
    for col, value in EXPECTED_MONTH_3.items():
        assert rows[2][col] == pytest.approx(value, abs=0.01)


@pytest.mark.parametrize(
    "name, bad_value",
    [
        ("lag", -3),
        ("balance", -100_000_000),
        ("coupon", 0.50),
        ("coupon", -0.05),
        ("recovery_rate", 1.23),
        ("recovery_rate", -0.55),
        ("months", 0),
        ("cpr", 1.45),
        ("cdr", 1.45),
    ],
)
def test_bad_inputs_raise(name, bad_value):
    with pytest.raises(ValueError):
        project_balances(**{**GOOD, name: bad_value})
