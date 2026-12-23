import pytest
from sce.rates import cpr_to_smm, smm_to_cpr


def test_cpr_of_0_gives_0_smm():
    assert cpr_to_smm(0) == 0

def test_smm_of_0_gives_0_cpr():
    assert smm_to_cpr(0) == 0 

def test_inverse_cpr_smm():
    smm = cpr_to_smm(.20)
    assert smm_to_cpr(smm) == pytest.approx(0.20)

def test_negative_value_smm_to_cpr():
    with pytest.raises(ValueError):
        smm_to_cpr(-20)

def test_negative_value_cpr_to_smm():
    with pytest.raises(ValueError):
        cpr_to_smm(-20)

def test_out_of_range_cpr_to_smm():
    with pytest.raises(ValueError):
        cpr_to_smm(20)

def test_out_of_range_smm_to_cpr():
    with pytest.raises(ValueError):
        smm_to_cpr(20)