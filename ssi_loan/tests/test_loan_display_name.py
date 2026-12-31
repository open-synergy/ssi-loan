# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestLoanDisplayName(YamlTransactionCase):
    """Cover the display name and search of the schedule models."""

    def test_name_get_and_name_search(self):
        """Display and search schedule lines and their items.

        Pure Python — trigger P1 (L-01: ``name_get`` and
        ``name_search`` results are return values).
        """
        currency = self.env.ref("base.USD")
        loan_type = self.env["loan.type"].create(
            {
                "name": "Test Display Loan Type",
                "code": "/",
                "direction": "out",
                "interest_method": "flat",
                "currency_id": currency.id,
                "maximum_loan_amount": 6000.0,
            }
        )
        partner = self.env["res.partner"].create({"name": "Test Display Partner"})
        loan = self.env["loan.out"].create(
            {
                "name": "LOANDISPLAY0001",
                "date": "2024-01-01",
                "partner_id": partner.id,
                "type_id": loan_type.id,
                "currency_id": currency.id,
                "loan_amount": 1200.0,
                "interest": 0.0,
                "manual_loan_period": 2,
                "first_payment_date": "2024-02-01",
            }
        )
        loan.action_compute_payment()
        line = loan.payment_schedule_ids.sorted("schedule_date")[0]
        item = self.env["loan.additional_item"].create(
            {"name": "Test Display Fee", "code": "/"}
        )
        account = self.env["account.account"].create(
            {
                "code": "LODISPLAY",
                "name": "Test Display Account",
                "user_type_id": self.env.ref("account.data_account_type_revenue").id,
            }
        )
        journal = self.env["account.journal"].create(
            {"name": "Test Display Journal", "code": "TDJ", "type": "general"}
        )
        extra = self.env["loan.payment_schedule_out_additional_item"].create(
            {
                "schedule_id": line.id,
                "additional_item_id": item.id,
                "amount": 10.0,
                "journal_id": journal.id,
                "reconcilliation_account_id": account.id,
                "contra_reconcilliation_account_id": account.id,
            }
        )

        line_name = "LOANDISPLAY0001 - 2024-02-01"
        self.assertEqual(line.name_get(), [(line.id, line_name)])
        self.assertEqual(
            extra.name_get(), [(extra.id, "%s - Test Display Fee" % line_name)]
        )

        line_model = self.env["loan.payment_schedule_out"]
        extra_model = self.env["loan.payment_schedule_out_additional_item"]
        self.assertIn(
            line.id, [row[0] for row in line_model.name_search("LOANDISPLAY0001")]
        )
        self.assertIn(
            extra.id, [row[0] for row in extra_model.name_search("LOANDISPLAY0001")]
        )
        self.assertFalse(line_model.name_search("nomatch-zzz-123"))
        self.assertFalse(extra_model.name_search("nomatch-zzz-123"))
