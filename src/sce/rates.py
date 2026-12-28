def annual_to_monthly(annual: float) -> float:
    if not (0<=annual<= 1):
        raise ValueError(f"Annual rate must be between 0 and 1, got {annual}")
    monthly = 1-((1-annual)**(1/12))
    return monthly

def monthly_to_annual(monthly: float) -> float:
    if not (0<= monthly<= 1):
        raise ValueError(f"Monthly rate must be between 0 and 1, got {monthly}")
    annual = 1-((1-monthly)**12)
    return annual                  

def smm_to_cpr(smm: float) -> float:
    """Converts single monthly mortality rate to conditional prepayment rate"""
    return monthly_to_annual(smm)


def cpr_to_smm(cpr: float) -> float:
    """Converts conditional prepayment rate to single monthly mortality rate"""
    return annual_to_monthly(cpr)

def mdr_to_cdr(mdr: float) -> float:
    """Converts monthly default rate to conditional default rate"""
    return monthly_to_annual(mdr)

def cdr_to_mdr(cdr: float) -> float:
    """Converts conditional default rate to monthly default rate"""
    return annual_to_monthly(cdr)
