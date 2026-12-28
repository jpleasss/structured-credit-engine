import pytest

from sce.rates import (
    annual_to_monthly,
    cdr_to_mdr,
    cpr_to_smm,
    mdr_to_cdr,
    monthly_to_annual,
    smm_to_cpr,
)


def test_annual_of_0_gives_monthly_of_0():
    assert annual_to_monthly(0) == 0

def test_monthly_of_0_gives_annual_of_0():
    assert monthly_to_annual(0) == 0 

def test_known_values_annual_to_monthly():
    assert annual_to_monthly(0.20) == pytest.approx(0.018423, abs=1e-6)

def test_known_values_monthly_to_annual():
    assert monthly_to_annual(0.018423) == pytest.approx(0.20, abs=1e-5)

def test_inverse_monthly_annual():
    monthly = annual_to_monthly(0.20)
    assert monthly_to_annual(monthly) == pytest.approx(0.20)

def test_negative_value_annual_to_monthly():
    with pytest.raises(ValueError):
        annual_to_monthly(-0.20)

def test_negative_value_monthly_to_annual():
    with pytest.raises(ValueError):
        monthly_to_annual(-0.20)

def test_annual_rate_above_1_to_monthly():
    with pytest.raises(ValueError):
        annual_to_monthly(20)

def test_monthly_rate_above_1_to_annual():
    with pytest.raises(ValueError):
        monthly_to_annual(20)

def test_annual_to_monthly_equals_cpr_to_smm():
    assert annual_to_monthly(0.20) == cpr_to_smm(0.20)

def test_annual_to_monthly_equals_cdr_to_mdr():
    assert annual_to_monthly(0.20) == cdr_to_mdr(0.20)

def test_monthly_to_annual_equals_smm_to_cpr():
    assert monthly_to_annual(0.20) == smm_to_cpr(0.20)

def test_monthly_to_annual_equals_mdr_to_cdr():
    assert monthly_to_annual(0.20) == mdr_to_cdr(0.20)
    