"""Invoice totals shown to customers. They must match the billing system's nightly export to the cent."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


class TotalMismatch(Exception):
    """Our total disagrees with the billing export (error code INV-E2210)."""


def invoice_total(lines: list) -> Decimal:
    total = Decimal("0")
    for line in lines:
        net = line["qty"] * Decimal(line["unit_price"])
        total += net + net * Decimal(line["tax_rate"])
    return total.quantize(CENT, rounding=ROUND_HALF_UP)


def check_against_export(invoice: dict) -> Decimal:
    ours = invoice_total(invoice["lines"])
    theirs = Decimal(invoice["total"])
    if ours != theirs:
        raise TotalMismatch(f"INV-E2210 invoice {invoice['id']}: we show {ours}, billing export says {theirs}")
    return ours
