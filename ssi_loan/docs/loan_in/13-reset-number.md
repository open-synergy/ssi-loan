# Reset Document Number — Loan In

> **Module:** `ssi_loan`
>
> **Model:** `loan.in`
>
> **Menu:** Loan > Loans In
>
> **Actor:** user in group _Validator_ (`loan_in_validator_group`)
>
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Record is in **Draft** status.
- **Access:** User must belong to the **Validator** access group
  (`loan_in_validator_group`).

## Flow

1. Open the **Loan > Loans In** menu.
2. Open the record whose document number will be reset.
3. Click the **Reset Document Number** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Document number returns to **/**.
- The record will receive an automatic number when it transitions to the **Ready to
  Process** state, according to the sequence template configuration.
