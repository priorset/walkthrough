"""Invoice totals, reconciled against the billing system's export."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


class InvoiceTotalMismatch(Exception):
    """Our total disagrees with the billing export (error code LEDGER-E1042)."""


def line_amount(quantity: int, unit_price: str, tax_rate: str) -> Decimal:
    net = Decimal(quantity) * Decimal(unit_price)
    tax = net * Decimal(tax_rate)
    return net + tax


def invoice_total(lines: list) -> Decimal:
    total = sum((line_amount(*line) for line in lines), Decimal("0"))
    return total.quantize(CENT, rounding=ROUND_HALF_UP)


def reconcile(invoice: dict) -> Decimal:
    computed = invoice_total(invoice["lines"])
    expected = Decimal(invoice["billing_total"])
    if computed != expected:
        raise InvoiceTotalMismatch(
            f"LEDGER-E1042 invoice {invoice['id']}: computed {computed}, billing export says {expected}"
        )
    return computed
