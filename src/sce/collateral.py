from sce.rates import cdr_to_mdr, cpr_to_smm

MAX_COUPON = 0.30  # Catch percent vs decimal typos


def project_balances(balance, coupon, recovery_rate, lag, cdr, cpr, months):

    if lag < 0:
        raise ValueError(f"Lag must be non-negative, got {lag}")

    if balance < 0:
        raise ValueError(f"Balance must be non-negative, got {balance}")

    if not (0 <= coupon <= MAX_COUPON):
        raise ValueError(
            f"Coupon must be between 0 and {MAX_COUPON}, got {coupon}")

    if not (0 <= recovery_rate <= 1):
        raise ValueError(f"Recovery_rate must be between 0 and 1, got {recovery_rate}")

    if months < 1:
        raise ValueError(f"Months must be positive, got {months}")
    
    current = balance
    rows = []
    smm = cpr_to_smm(cpr)
    mdr = cdr_to_mdr(cdr)

    for month in range(1, months + 1):
        beginning_balance = current
        defaults = beginning_balance * mdr
        losses = defaults * (1 - recovery_rate)
        diff = month - lag - 1
        if lag == 0:
            recoveries = defaults * recovery_rate
        elif diff >= 0:
            recoveries = rows[diff]["defaults"] * recovery_rate
        else:
            recoveries = 0
        interest = (beginning_balance - defaults) * (coupon / 12)
        prepayments = (beginning_balance - defaults) * smm
        principal_cash = prepayments + recoveries
        total_cash = interest + principal_cash
        ending_balance = beginning_balance - (defaults + prepayments)
        current = ending_balance
        rows.append(
            {
                "month": month,
                "beginning_balance": beginning_balance,
                "defaults": defaults,
                "prepayments": prepayments,
                "interest": interest,
                "losses": losses,
                "recoveries": recoveries,
                "principal_cash": principal_cash,
                "total_cash": total_cash,
                "ending_balance": ending_balance,
            }
        )
    return rows
