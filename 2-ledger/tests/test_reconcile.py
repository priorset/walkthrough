import json
import unittest
from pathlib import Path

from ledger.totals import reconcile

EXPORT = json.loads((Path(__file__).parent / "fixtures" / "billing_export.json").read_text())


class ReconcileBillingExport(unittest.TestCase):
    def test_every_invoice_matches_the_billing_export(self):
        for invoice in EXPORT:
            with self.subTest(invoice=invoice["id"]):
                reconcile(invoice)


if __name__ == "__main__":
    unittest.main()
