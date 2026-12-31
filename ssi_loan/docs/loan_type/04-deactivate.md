# Deactivate Loan Type

> **Module:** `ssi_loan`
>
> **Model:** `loan.type`
>
> **Menu:** Loan > Configuration > Loan Types
>
> **Actor:** user in group _Loan Type_ (`loan_type_group`)
>
> **Active:** `true` → `false`
>
> **Requires:** `01-create`

## Pre-Condition

- **Access:** User must belong to the **Loan Type** access group (`loan_type_group`).

## Flow

1. Open the **Loan > Configuration > Loan Types** menu.
2. Select one or more records to deactivate (check the checkbox).
3. Click **Action** > **Archive**.
4. Click **OK** to confirm.

## Post-Condition

- The records are archived and no longer appear in the default list view.
- Deactivated records cannot be selected in new **Loan In**/**Loan Out** transactions.
- Transactions that already use this record can still be viewed.
