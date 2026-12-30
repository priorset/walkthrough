# Billing export

Excerpt from the billing system's integration guide. The billing system is the source of truth for every
amount a customer pays.

## Nightly export

Every night the billing system writes `billing_export.json`: one entry per invoice issued that day.

| Field | Meaning |
| --- | --- |
| `id` | Invoice number, for example `INV-3101` |
| `lines` | The line items: `sku`, `qty`, `unit_price` and `tax_rate` |
| `total` | What the customer pays, in dollars, as a string |

## How totals are computed

1. For each line, the net amount is `qty × unit_price`.
2. The line's tax is `net × tax_rate`, rounded to the cent **half to even** (banker's rounding): 0.025 becomes
   0.02, 0.035 becomes 0.04. This is what the state tax rules require.
3. The invoice total is the sum of every line's net plus its rounded tax. The total isn't rounded again.

Systems that show or reconcile invoice amounts must compute them the same way, so they match the export to the
cent.
