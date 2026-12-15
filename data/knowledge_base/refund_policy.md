# NexaPay Refund Policy

- **Document ID:** NXP-RFD
- **Version:** 1.0
- **Owner:** Customer Operations
- **Applies to:** Support Agents, Senior Agents, Team Leaders, Disputes Team, Finance Operations, and any automated case-assistance tool used on NexaPay cases
- **Notice:** NexaPay is a fictional company. This is a fictional internal policy. Nothing in it describes or replaces any real law or regulation.

---

## RFD-01 Key Terms Used in This Policy

- **Transaction Date:** The date the transaction status became *Completed* in the NexaPay ledger. All refund windows run from this date.
- **Standard Refund Window:** 30 calendar days from the Transaction Date.
- **Error and Fraud Reporting Window:** 120 calendar days from the Transaction Date. It applies to NexaPay Errors (RFD-04, RFD-05) and to unrecognised transactions (see payment_dispute_procedures.md, DSP-02).
- **NexaPay Error:** A duplicate charge, incorrect charge, or failed-transaction debit caused by NexaPay systems or staff and confirmed by Tier A evidence.
- **Merchant Issue:** A purchase where the merchant did not deliver the goods or service, or delivered something materially different from what was described at checkout. NexaPay does not decide Merchant Issues alone (see RFD-02.3).
- **Original Payment Method:** The card, bank account or NexaPay Wallet that was debited for the transaction.
- **Case Value:** The total amount being refunded or disputed in one case, including all linked transactions.
- **Business Day:** Monday to Friday, excluding public bank holidays in England. Business hours are 09:00–17:30 UK time.
- **Security Indicator (SI):** Any of the account-risk signals SI-1 to SI-9 defined in account_security_policy.md (SEC-02).
- **Security Hold:** Any restriction placed on an account by an agent or the Fraud & Security Team (FST).
- **Evidence Tiers:** Tier A (NexaPay system records), Tier B (documents from the customer or merchant), Tier C (customer statement only). Defined in RFD-08.
- **Support Agent / Senior Agent / Team Leader / Customer Care Manager:** The four support approval levels. Their refund authority is defined in RFD-09.
- **Finance Operations (FinOps):** The team that executes payouts and reconciles the ledger.

---

## RFD-02 Refund Eligibility

### RFD-02.1 Conditions that must ALL be met before any refund is approved

1. The customer is verified to the required level: Level 1 for a Case Value up to and including £250; Level 2 for a Case Value above £250 (see account_security_policy.md, SEC-01).
2. No Security Indicator is present on the account and no Security Hold is applied. If either is present, the refund is deferred and the case is referred under SEC-06. A deferred refund is not a declined refund.
3. The transaction exists in the ledger with status *Completed*, or with status *Failed* where a debit was still taken (see RFD-05).
4. No exclusion in RFD-03 applies.
5. The evidence required in RFD-08 for the refund category is complete.
6. The transaction has not already been refunded, reversed or charged back (check the ledger before every refund).

If any condition is not met, the agent must not approve the refund. The agent either requests the missing item, defers, or escalates under customer_escalation_guidelines.md.

### RFD-02.2 Refund categories

| Category | Applies when | Reporting window | Minimum evidence | Who decides |
|---|---|---|---|---|
| A. NexaPay Error | Duplicate charge, incorrect charge, or failed-transaction debit | 120 calendar days | Tier A | Agent within authority (RFD-09) |
| B. Merchant Issue | Goods or services not delivered, or materially not as described | 30 calendar days (Standard Refund Window) | Tier A + Tier B | Merchant first; then Disputes Team (RFD-02.3) |
| C. NexaPay plan charge | Charge for a NexaPay-owned plan (for example NexaPay Plus) | Per subscription_billing_policy.md, SUB-04 | Tier A | Agent within authority |
| D. Unrecognised transaction | Customer does not recognise the transaction | 120 calendar days | Per payment_dispute_procedures.md, DSP-05 | Dispute process only; not a standard refund |
| E. Goodwill | No policy entitlement exists but a payment is considered | Not applicable | Case notes | Team Leader or above (RFD-09.4) |

### RFD-02.3 Merchant Issue handling

- A Support Agent must not refund a Merchant Issue from NexaPay funds.
- The agent sends a Merchant Response Request through the case tool. The merchant has 10 business days to respond.
- If the merchant agrees to refund, the agent confirms the merchant refund appears in the ledger and closes the case.
- If the merchant refuses, does not respond within 10 business days, or disputes the facts, the agent opens a Dispute Case under payment_dispute_procedures.md (DSP-04).
- Change of mind is not a Merchant Issue (see RFD-03.1, item 6).

---

## RFD-03 Refund Exclusions and Exceptions

### RFD-03.1 Exclusions (refund must not be approved by an agent)

1. **Outside the window.** The report is made after the Standard Refund Window (Category B) or after the Error and Fraud Reporting Window (Category A and D).
2. **Consumed digital goods.** Digital goods or credits were delivered, redeemed or used (for example a redeemed gift code), unless the case is a Merchant Issue where the item was materially not as described.
3. **Already resolved.** The transaction was already refunded, reversed, or charged back. A second refund for the same transaction must never be issued.
4. **Active chargeback.** A chargeback or bank dispute is open for the same transaction (Dispute Hold applies; see payment_dispute_procedures.md, DSP-04.4).
5. **Spent wallet top-ups.** A NexaPay Wallet top-up whose funds have been spent. Unspent top-up funds may be returned to the Original Payment Method.
6. **Change of mind.** The customer received the goods or service as described but no longer wants them. NexaPay does not refund these; the customer is advised to contact the merchant.
7. **Currency movement.** The only difference is exchange-rate movement or a card-issuer conversion charge. This is not an Incorrect Charge.
8. **Security Hold or Security Indicator.** The transaction is under an active Security Hold or open FST investigation. This is a *deferral*, not an exclusion on the merits (see RFD-02.1, condition 2).

### RFD-03.2 Exceptions

- A Team Leader may approve a Category A refund reported after 120 calendar days only if Tier A evidence confirms a NexaPay Error.
- A Team Leader may approve a Category B refund reported after 30 calendar days only if the delay was caused by NexaPay (for example a NexaPay outage that prevented the customer from reporting).
- No agent below Team Leader may approve any exception to RFD-03.1.
- Exclusion 8 is lifted only when the Fraud & Security Team (FST) clears the account in writing in the case record.

---

## RFD-04 Duplicate and Incorrect Charges

### RFD-04.1 Definition of a Duplicate Charge

A Duplicate Charge exists only if ALL of the following are true:

1. Two or more *Completed* debits exist.
2. They are on the same NexaPay account, to the same merchant, for the same amount and currency, from the same payment method.
3. They occurred within 10 minutes of each other.
4. Tier A evidence or a merchant order record shows a single order, or a single item or service delivered.

### RFD-04.2 Decision criteria for a Duplicate Charge

- If conditions 1 to 4 are met, the report is within 120 calendar days, and RFD-02.1 is satisfied: approve a refund of every charge after the first. A Support Agent may approve this within their authority (RFD-09).
- If conditions 1 to 3 are met but condition 4 cannot be confirmed from NexaPay records: do not refund. Request the merchant order record and follow payment_dispute_procedures.md, DSP-03.
- If the debits are more than 10 minutes apart: treat as a **Possible Duplicate**, not a Duplicate Charge. Do not refund. Follow payment_dispute_procedures.md, DSP-03.

### RFD-04.3 Incorrect Charge

An Incorrect Charge exists when either of the following is true:

- The amount debited differs from the amount the customer authorised at checkout, as shown in the checkout authorisation record (Tier A).
- A charge was taken after a cancellation or Stop Future Payments request that was logged before the cut-off in subscription_billing_policy.md, SUB-03.

Rules:

- Refund only the difference (or the full charge for a charge after confirmed cancellation).
- Evidence required: the authorisation record compared with the ledger entry. If the authorisation record is unavailable, a Senior Agent must review; the agent must not estimate the authorised amount.
- Exchange-rate differences alone are not an Incorrect Charge (RFD-03.1, item 7).

---

## RFD-05 Failed Transactions and Pending Authorisations

### RFD-05.1 Definitions

- **Failed Transaction:** A transaction whose ledger status is *Failed*, *Declined* or *Timed Out*, where the customer reports that money was still taken.
- **Pending Authorisation:** A temporary hold on funds that has not been settled as a *Completed* transaction. A pending authorisation is not a charge and is not refundable.

### RFD-05.2 Decision criteria for a Failed Transaction

1. **Fewer than 5 business days since the debit:** Do not refund. Tell the customer that NexaPay reverses failed debits automatically within 5 business days of the transaction date. Record the expected reversal date in the case notes.
2. **5 business days or more since the debit:** Check the ledger.
   - Status *Failed* with a debit entry and no reversal entry: this is a NexaPay Error (Category A). Refund to the Original Payment Method within the agent's authority.
   - Status *Completed*: the transaction did not fail. Treat it as a normal transaction and follow RFD-02.
3. **Ledger shows no debit but the customer provides a bank statement showing a debit with a NexaPay descriptor:** Do not refund. Escalate to Finance Operations for reconciliation and record the statement as Tier B evidence.

### RFD-05.3 Pending Authorisations

- NexaPay releases a pending authorisation that does not complete within 2 business days.
- The customer's bank or card issuer may take up to 7 business days to show the released funds.
- After 7 business days, if the customer's statement still shows the hold, escalate to Finance Operations. Do not issue a refund.

---

## RFD-06 Refund Method, Destination and Currency

1. Refunds go to the Original Payment Method only.
2. Wallet payments are refunded to the NexaPay Wallet.
3. If the Original Payment Method is closed or expired, a Senior Agent may approve a refund to a bank account that has been verified at Level 2, with Finance Operations confirming the destination. The destination must be in the account holder's own name.
4. A refund must never be sent to a third party, in cash, or as a voucher.
5. Any request to change the refund destination requires Level 2 verification. If a Security Indicator is present, the request goes to the FST and the agent must not process it.
6. Refunds are issued in the currency and amount that NexaPay debited. NexaPay does not compensate for exchange-rate movement between purchase and refund.
7. Partial refunds are allowed only where the facts support a partial amount (for example an Incorrect Charge difference).

---

## RFD-07 Refund Decision and Processing Timelines

### RFD-07.1 Decision timelines

| Situation | Target |
|---|---|
| First response to the customer | By priority: P1 within 1 hour (24/7), P2 within 4 business hours, P3 within 1 business day, P4 within 2 business days |
| Category A with complete Tier A evidence | Decision within 1 business day of case opening |
| All other categories | Decision within 3 business days of the evidence being complete |

### RFD-07.2 Payout timelines

- Refund is issued within 2 business days of approval.
- The customer is told to expect funds by the following maximum times after issue: NexaPay Wallet within 1 business day; bank account within 5 business days; debit or credit card within 10 business days.
- If funds have not arrived 2 business days after the maximum time for that method, escalate to Finance Operations.

### RFD-07.3 Evidence request timelines

- When evidence is requested, the customer has 10 business days to respond. A reminder is sent at 5 business days.
- If there is no response after 10 business days, the case is closed with the code *Awaiting Evidence – Closed*. This is an administrative closure, not a decision on the merits.
- The customer may reopen the case within 30 calendar days of closure by supplying the evidence. After 30 calendar days, a new case is required.
- If the customer has a Support Need Flag (see customer_escalation_guidelines.md, ESC-06), the evidence deadline is 20 business days and a Team Leader must review before the case is closed for non-response.

---

## RFD-08 Evidence Requirements for Refunds

### RFD-08.1 Evidence Tiers

- **Tier A – NexaPay system records:** Ledger entry, transaction ID, transaction status, checkout authorisation record, subscription record, usage log held by NexaPay, notification log.
- **Tier B – Documents from the customer or merchant:** Order confirmation, receipt, bank statement extract, merchant correspondence, delivery proof, screenshots.
- **Tier C – Customer statement only:** Verbal or written account with no supporting record.

### RFD-08.2 Minimum evidence by category

| Category | Minimum evidence |
|---|---|
| A. Duplicate charge | Tier A for both debits; merchant order record if condition 4 of RFD-04.1 is not shown in NexaPay records |
| A. Incorrect charge | Tier A authorisation record and ledger entry |
| A. Failed transaction | Tier A ledger status and debit entry |
| B. Merchant Issue | Tier A transaction record plus Tier B proof of the issue and proof the customer contacted the merchant |
| C. NexaPay plan charge | Tier A subscription record and usage log |
| E. Goodwill | Case notes explaining why |

### RFD-08.3 Sufficiency rules

1. Tier C alone is never sufficient to approve any refund. The agent must request Tier A or Tier B evidence.
2. Do not ask the customer for something that NexaPay already holds. Check Tier A records first.
3. If Tier A and Tier B evidence conflict, a Senior Agent must review. The agent must not decide which is correct.
4. If a document appears altered or inconsistent (for example amounts or dates that do not match the ledger), do not accuse the customer. Record the inconsistency and escalate to the FST under customer_escalation_guidelines.md, ESC-03.
5. If evidence remains insufficient after the evidence request period, follow customer_escalation_guidelines.md, ESC-05. The agent must not approve by assumption.

---

## RFD-09 Refund Approval Authority

### RFD-09.1 Authority levels

| Role | Maximum approval value |
|---|---|
| Support Agent | Up to and including £50 |
| Senior Agent | Up to and including £250 |
| Team Leader | Up to and including £1,000 |
| Customer Care Manager, with Finance Operations co-approval | Above £1,000 |

### RFD-09.2 How the approval value is calculated

- The **Approval Value** is the greater of (a) the Case Value, and (b) the customer's total approved refunds in the rolling 30 calendar days, including the refund now being considered.
- Splitting a single issue across several cases or transactions to stay below an authority level is not permitted. Linked transactions are one Case Value.

### RFD-09.3 Declines

- A Support Agent may decline a refund only where an exclusion in RFD-03.1 is confirmed by Tier A evidence (for example the transaction is outside the window).
- Any decline based on insufficient evidence, conflicting evidence, or judgement requires a Senior Agent.
- The customer must be told the reason for a decline in plain language and told how to request a review (customer_escalation_guidelines.md, ESC-04).

### RFD-09.4 Goodwill payments

- Support Agents and Senior Agents must not promise or issue goodwill payments. They may recommend one in the case notes.
- A Team Leader may approve goodwill up to £100 per case. Above £100 requires the Customer Care Manager.

---

## RFD-10 Refund Decision Sequence (Summary)

1. Verify the customer to the required level (RFD-02.1). If verification fails, stop and follow account_security_policy.md.
2. Check for Security Indicators or a Security Hold. If present, defer and refer under SEC-06.
3. Identify the refund category (RFD-02.2) and the Transaction Date.
4. Check the window and exclusions (RFD-03). Confirm no prior refund, reversal or chargeback.
5. Check the evidence against RFD-08. If incomplete, request it with a 10 business day deadline.
6. Calculate the Approval Value and confirm the approver level (RFD-09).
7. If within authority and all conditions are met, approve and issue within 2 business days. Otherwise escalate.
8. Document the decision, policy IDs applied and evidence relied on (customer_support_procedures.md, CSP-08).

---

## RFD-11 Related Policies

- subscription_billing_policy.md (NexaPay plan renewals, cancellations, subscription refunds)
- payment_dispute_procedures.md (unrecognised transactions, duplicate investigations, chargebacks)
- account_security_policy.md (verification levels, Security Indicators, Security Holds)
- customer_escalation_guidelines.md (escalation routes, human approval, insufficient evidence)
- customer_support_procedures.md (workflow, documentation, master reference values)
