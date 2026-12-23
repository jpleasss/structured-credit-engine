def smm_to_cpr(smm: float) -> float:
    """Converts single monthly mortality rate to conditional prepayment rate"""
    if not (0 <= smm <= 1):
        raise ValueError(f"smm must be between 0 and 1, got {smm}")
    cpr = 1 - ((1-smm)**12)
    return cpr 

def cpr_to_smm(cpr: float) -> float:
    """Converts conditional prepayment rate to single monthly mortality rate"""
    if not (0 <= cpr <= 1):
        raise ValueError(f"cpr must be between 0 and 1, got {cpr}")
    smm = 1 - ((1-cpr)**(1/12))
    return smm 