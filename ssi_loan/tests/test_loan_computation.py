# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged

FIRST_PAYMENT_DATE = "2024-02-01"


@tagged("post_install", "-at_install")
class TestLoanComputation(YamlTransactionCase):
    """Cover principal rounding and the zero-interest schedules."""

    def test_flat_principal_lines_absorb_the_remainder(self):
        """Put the rounding remainder on the last schedule line.

        Pure Python — trigger P3 (L-06: YAML cannot assert the order
        and values of specific one2many lines).
        """
        loan_type = self.env["loan.type"].create(
            {
                "name": "Test Rounding Loan Type",
                "code": "/",
                "direction": "out",
                "interest_method": "flat",
                "currency_id": self.env.ref("base.USD").id,
                "maximum_loan_amount": 6000.0,
            }
        )
        partner = self.env["res.partner"].create({"name": "Test Rounding Partner"})
        loan = self.env["loan.out"].create(
            {
                "date": "2024-01-01",
                "partner_id": partner.id,
                "type_id": loan_type.id,
                "currency_id": self.env.ref("base.USD").id,
                "loan_amount": 1000.0,
                "interest": 3.0,
                "manual_loan_period": 3,
                "first_payment_date": FIRST_PAYMENT_DATE,
            }
        )
        loan.action_compute_payment()

        lines = loan.payment_schedule_ids.sorted("schedule_date")
        self.assertEqual(len(lines), 3)
        for line, expected in zip(lines, [333.33, 333.33, 333.34]):
            self.assertAlmostEqual(line.principle_amount, expected, places=2)

    def test_anuity_without_interest_matches_flat(self):
        """Delegate a zero-interest annuity schedule to the flat one.

        Pure Python — triggers P1 (L-01: the schedule is the return
        value of the method) and P2 (L-04: float comparison).
        """
        loan_type = self.env["loan.type"]
        anuity = loan_type._compute_anuity(2400.0, 0.0, 6, FIRST_PAYMENT_DATE)
        flat = loan_type._compute_flat(2400.0, 0.0, 6, FIRST_PAYMENT_DATE)

        self.assertEqual(anuity, flat)
        self.assertEqual(len(anuity), 6)
        for row in anuity:
            self.assertAlmostEqual(row["principle_amount"], 400.0, places=2)
            self.assertAlmostEqual(row["interest_amount"], 0.0, places=2)

    def test_effective_without_interest(self):
        """Keep the effective schedule working with zero interest.

        Pure Python — triggers P1 (L-01: the schedule is the return
        value of the method) and P2 (L-04: float comparison).
        """
        result = self.env["loan.type"]._compute_effective(
            2400.0, 0.0, 6, FIRST_PAYMENT_DATE
        )

        self.assertEqual(len(result), 6)
        for row in result:
            self.assertAlmostEqual(row["principle_amount"], 400.0, places=2)
            self.assertAlmostEqual(row["interest_amount"], 0.0, places=2)
