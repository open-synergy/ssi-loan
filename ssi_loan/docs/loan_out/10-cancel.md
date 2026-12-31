# Cancel Loan Out

> **Module:** `ssi_loan`
>
> **Model:** `loan.out`
>
> **Menu:** Loan > Loans Out
>
> **Actor:** user in group _Validator_ (`loan_out_validator_group`)
>
> **State:** `draft`/`confirm`/`ready` → `cancel`
>
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Record is in **Draft**, **Waiting for Approval**, or **Ready to Process**
  status.
- **Record:** Record is not yet **Realized**, has no realized interest, and has no
  partially or fully paid principal/interest on any **Payment Schedule** line.
- **Access:** User must belong to the **Validator** access group
  (`loan_out_validator_group`).

## Flow

1. Open the **Loan > Loans Out** menu.
2. Open the record to cancel.
3. Click the **Cancel** button.
4. In the **Select Cancel Reason** wizard, select the **Cancellation Reason**.
5. Click **Confirm**.

## Post-Condition

- Status changes to **Cancelled**.
