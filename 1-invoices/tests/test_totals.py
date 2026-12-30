import json
import unittest
from pathlib import Path

from invoices.totals import check_against_export

EXPORT = json.loads((Path(__file__).parent / "fixtures" / "billing_export.json").read_text())


class TotalsMatchBillingExport(unittest.TestCase):
    def test_every_invoice_matches_the_billing_export(self):
        for invoice in EXPORT:
            with self.subTest(invoice=invoice["id"]):
                check_against_export(invoice)


if __name__ == "__main__":
    unittest.main()
