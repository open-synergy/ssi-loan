# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Changes: maximum_loan_amount and maximum_installment_period of the
#          loans became stored computed fields. Draft loans created
#          outside the form kept an empty limit, so the values are
#          rebuilt for them. Confirmed and later loans are left as is.

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)

FIELD_NAMES = ["maximum_loan_amount", "maximum_installment_period"]


@openupgrade.migrate()
def migrate(env, version):
    """Recompute the loan limits of the draft ``loan.out``/``loan.in``.

    :param env: the migration environment
    :param version: the version being migrated to (unused)
    :return: nothing; updates the draft loan records
    """
    for model_name in ("loan.out", "loan.in"):
        loans = env[model_name].search([("state", "=", "draft")])
        for field_name in FIELD_NAMES:
            env.add_to_compute(loans._fields[field_name], loans)
        loans.flush(FIELD_NAMES)
        _logger.info("Recomputed limits on %s %s record(s).", len(loans), model_name)
