# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import importlib.util
import os

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestLoanMigration(YamlTransactionCase):
    """Cover the post-migration that rebuilds the draft loan limits."""

    def _load_migration(self):
        """Load the ``post-migration.py`` script as a module.

        :return: the loaded module
        """
        path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "migrations",
            "14.0.1.13.3",
            "post-migration.py",
        )
        spec = importlib.util.spec_from_file_location("ssi_loan_post_migration", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_recompute_draft_loans_only(self):
        """Rebuild the limits of draft loans and leave the others alone.

        Pure Python — trigger P10 (L-11: the migration script has to
        be imported from its file path).
        """
        currency = self.env.ref("base.USD")
        loan_type = self.env["loan.type"].create(
            {
                "name": "Test Migration Loan Type",
                "code": "/",
                "direction": "out",
                "currency_id": currency.id,
                "maximum_loan_amount": 6000.0,
                "maximum_installment_period": 12,
            }
        )
        partner = self.env["res.partner"].create({"name": "Test Migration Partner"})
        values = {
            "date": "2024-01-01",
            "partner_id": partner.id,
            "type_id": loan_type.id,
            "currency_id": currency.id,
            "loan_amount": 1000.0,
            "interest": 3.0,
            "manual_loan_period": 3,
            "first_payment_date": "2024-02-01",
        }
        draft = self.env["loan.out"].create(values)
        confirmed = self.env["loan.out"].create(values)
        loans = draft + confirmed
        loans.flush()
        self.env.cr.execute(
            "UPDATE loan_out SET maximum_loan_amount = 0, "
            "maximum_installment_period = 0 WHERE id IN %s",
            (tuple(loans.ids),),
        )
        self.env.cr.execute(
            "UPDATE loan_out SET state = 'confirm' WHERE id = %s", (confirmed.id,)
        )
        loans.invalidate_cache()

        self._load_migration().migrate(self.env.cr, "14.0.1.13.2")
        loans.invalidate_cache()

        self.assertEqual(draft.maximum_loan_amount, 6000.0)
        self.assertEqual(draft.maximum_installment_period, 12)
        self.assertEqual(confirmed.maximum_loan_amount, 0.0)
        self.assertEqual(confirmed.maximum_installment_period, 0)
