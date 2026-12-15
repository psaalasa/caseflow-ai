# NexaPay Customer Support Procedures

- **Document ID:** NXP-CSP
- **Version:** 1.0
- **Owner:** Customer Operations
- **Applies to:** Support Agents, Senior Agents, Team Leaders, and any automated case-assistance tool used on NexaPay cases
- **Notice:** NexaPay is a fictional company. This is a fictional internal policy. Nothing in it describes or replaces any real law or regulation.
- **Precedence:** Security rules in account_security_policy.md take priority over every step in this document (CSP-06.2).

---

## CSP-01 Key Terms Used in This Document

- **Case:** A single customer issue recorded under one Case ID, with all linked transactions.
- **Case Value:** The total amount being refunded or disputed in the case, including all linked transactions.
- **Approval Value:** The greater of the Case Value and the customer's total approved refunds in the rolling 30 calendar days, including the current one.
- **Verification Level 1 / Level 2:** Identity verification levels defined in account_security_policy.md (SEC-01).
- **Security Indicator (SI):** Any of SI-1 to SI-9 in account_security_policy.md (SEC-02).
- **Security Hold:** Precautionary Hold, Restricted or Frozen status (account_security_policy.md, SEC-05).
- **Evidence Tiers:** Tier A (NexaPay system records), Tier B (customer or merchant documents), Tier C (customer statement only).
- **Support Need Flag:** A marker showing a customer needs adjusted handling (customer_escalation_guidelines.md, ESC-06).
- **Business Day:** Monday to Friday, excluding public bank holidays in England. Business hours are 09:00–17:30 UK time.
- **Human Approval:** Sign-off by a named NexaPay employee at the required level. Automated tools cannot give it (customer_escalation_guidelines.md, ESC-07.4).

---

## CSP-02 Customer Identification

### CSP-02.1 Rule

No account information may be shared and no account action may be taken until the contact has passed the verification level the action requires.

### CSP-02.2 Steps

1. Ask the contact for the registered email address. Do not read out or confirm any account detail first.
2. Verify to **Level 1**: the registered email plus at least 2 of (a) the last 4 digits of a linked payment method, (b) the date of birth on the account, (c) the amount and merchant of the most recent transaction.
3. Verify to **Level 2** when the action requires it: Level 1 plus an in-app confirmation prompt or a one-time code entered into the secure NexaPay form. Never ask the customer to read a code aloud.
4. Record the verification level achieved, the time and the method in the case notes. Do not record answers, codes or document images.

### CSP-02.3 When verification fails

- After **3 failed attempts** in one contact or case, stop. The contact is locked out of verification for 24 hours. Record SI-8 and refer to the FST (account_security_policy.md, SEC-03).
- A caller who claims to be the account holder and cannot pass verification must not be given any account detail, including whether the account exists.
- Third parties (relatives, friends, representatives) must not be given information or actions unless the FST has recorded written authority from the account holder.

### CSP-02.4 Verification levels by action

| Action | Level required |
|---|---|
| Information, case status, subscription cancellation, Stop Future Payments Request, opening a Dispute Case | Level 1 |
| Refund up to and including £250 | Level 1 |
| Refund above £250; any Provisional Credit; any payout or wallet withdrawal | Level 2 |
| Password, email or phone change; adding, replacing or removing a payment method; change of refund destination; account closure | Level 2 |

---

## CSP-03 Case Classification

### CSP-03.1 Case categories

| Code | Category | Governing document | Default priority |
|---|---|---|---|
| SEC | Security: suspected compromise, Security Indicator found, suspicious activity | account_security_policy.md | P1 if ongoing, otherwise P2 |
| CBK | Chargeback Notice | payment_dispute_procedures.md | P2 |
| DSP-UNR | Unrecognised Transaction | payment_dispute_procedures.md | P3 (P2 if Case Value above £1,000) |
| DSP-DUP | Duplicate or Possible Duplicate Charge | payment_dispute_procedures.md and refund_policy.md | P3 |
| DSP-MER | Merchant Dispute | payment_dispute_procedures.md | P3 |
| REF | Refund request (Category A, B, C or E) | refund_policy.md | P3 |
| SUB | Subscription cancellation, renewal, failed payment | subscription_billing_policy.md | P3 |
| COMP | Formal complaint | customer_escalation_guidelines.md | P2 |
| GEN | General enquiry with no financial impact | This document | P4 |

### CSP-03.2 Classification rules

1. If more than one category applies, the case takes the category that is **highest in this order**: SEC, CBK, DSP-UNR, DSP-DUP, DSP-MER, REF, SUB, GEN. The other categories are recorded as secondary categories. COMP is a flag and is not part of this order (see rule 2).
2. A COMP flag is **added** to any case where the customer makes a formal complaint (customer_escalation_guidelines.md, ESC-02). It does not replace the underlying category.
3. Priority is set using customer_escalation_guidelines.md, ESC-01. Use the highest applicable priority. Only a Team Leader may lower a priority.
4. Reclassify the case if new facts appear (for example a Security Indicator is found during a refund request).
5. If the issue fits no category, classify as GEN, record why, and consult a Senior Agent before taking any financial action.

---

## CSP-04 Investigation Workflow

Follow these steps in order. Do not skip a step. Do not take a later step if an earlier step requires a stop or escalation.

### Step 1: Identify the customer
Verify to the required level (CSP-02). If verification fails, stop and follow CSP-02.3.

### Step 2: Screen for security and vulnerability
- Check Security Indicators SI-1 to SI-9. If any is present, apply account_security_policy.md, SEC-03 and stop ordinary processing.
- Check for any sign that the customer needs adjusted handling. If present, apply customer_escalation_guidelines.md, ESC-06. If the customer states a risk of harm, ESC-06.2 overrides every other step.

### Step 3: Classify and prioritise
Assign the category code and priority (CSP-03). Open or link the Case ID.

### Step 4: Check history
Look for open cases, earlier refunds, Dispute Holds, chargebacks and previous contacts for the same transaction. Do not issue a second refund for the same transaction.

### Step 5: Gather system evidence
Retrieve the Tier A records relevant to the category (CSP-05). Do not ask the customer for information NexaPay already holds.

### Step 6: Look up the policy
Identify the governing policy sections (CSP-06). Check each condition in the policy against the facts and write down which conditions are met, not met, or unknown.

### Step 7: Request missing evidence
For any unknown condition, request the specific evidence with a deadline of 10 business days (20 business days for a customer with a Support Need Flag) and a reminder at 5 business days. Do not decide until the evidence is received or the evidence period ends.

### Step 8: Decide or escalate
Apply CSP-07. Choose exactly one of: **Approve** (within authority), **Decline** (only where permitted), **Request further evidence**, or **Escalate** (with the escalation package, customer_escalation_guidelines.md, ESC-08). If the facts do not clearly satisfy the policy conditions, do not guess: request evidence or escalate.

### Step 9: Communicate
Tell the customer the outcome or next step, the reason, the timeline, and how to request a review. Follow CSP-04.1.

### Step 10: Document and close
Complete the case notes and close with the correct closure code (CSP-08).

### CSP-04.1 Customer communication standards

- Use plain language. Explain what has been checked and what happens next.
- Give the next update date. Update the customer every 5 business days while a case is open (every business day for P1).
- Do not promise outcomes, refunds or timescales that the policy does not guarantee.
- Do not speculate about fraud, blame the customer, or reveal internal detection rules.
- When a refund is approved, state the expected arrival times: NexaPay Wallet within 1 business day, bank account within 5 business days, debit or credit card within 10 business days.
- When a decision is declined, state the specific policy reason and how to request a review (customer_escalation_guidelines.md, ESC-04.2).
- Use the approved wording in account_security_policy.md, SEC-04.4 whenever a Security Hold or review is mentioned.

---

## CSP-05 Evidence Gathering

### CSP-05.1 Tier A checklist by category

| Category | Tier A records to retrieve |
|---|---|
| REF (duplicate or incorrect) | Ledger entries, transaction IDs and times, checkout session IDs, checkout authorisation record, existing refunds |
| REF (failed transaction) | Ledger status, debit entry, any reversal entry, days since debit |
| SUB | Subscription record and mandate, renewal and notice log, cancellation and Stop Future Payments log, usage log (NexaPay Plans), payment attempt history |
| DSP-UNR | Transaction record, account activity log for 72 hours before, linked payment methods, previous use of merchant, Security Indicator screen |
| DSP-DUP / DSP-MER | Transaction records, merchant details, Merchant Response Request history |
| SEC | Login and device log, recent changes to email, phone, password or payment methods |

### CSP-05.2 Rules

1. Record every source checked, including sources that showed nothing.
2. Classify each item as Tier A, B or C (refund_policy.md, RFD-08.1). Tier C alone never supports an approval or a decline.
3. If Tier A and Tier B conflict, a Senior Agent decides which is relied on. The agent must not choose.
4. If a document looks altered or inconsistent, do not accuse the customer. Record the inconsistency and refer to the FST (customer_escalation_guidelines.md, ESC-03).
5. Do not request or accept sensitive items that agents must not handle (full passwords, full card numbers, CVV, codes, identity documents). Do not store them in case notes (account_security_policy.md, SEC-08).
6. Evidence requests give the customer a specific list, in plain language, with the deadline and what happens if no reply is received.

---

## CSP-06 Policy Lookup

### CSP-06.1 Which document governs

| Question | Look in |
|---|---|
| Is the customer who they say they are? What can I do for them at this level? | account_security_policy.md (SEC-01) |
| Is there a risk to the account? | account_security_policy.md (SEC-02 to SEC-05) |
| Is the customer entitled to a refund? | refund_policy.md |
| Is it a recurring charge, cancellation, or failed renewal? | subscription_billing_policy.md |
| Is it an unrecognised, duplicate-payment, merchant or chargeback dispute? | payment_dispute_procedures.md |
| Is the case high-priority, a complaint, vulnerable-customer or evidence-gap case, or above my authority? | customer_escalation_guidelines.md |
| How do I run, document and close the case? | This document |

### CSP-06.2 Precedence when documents appear to conflict

1. **account_security_policy.md** prevails over everything else.
2. **customer_escalation_guidelines.md** prevails over refund, subscription, dispute and procedure documents on priorities, human approval and vulnerable-customer handling.
3. **payment_dispute_procedures.md**, **refund_policy.md** and **subscription_billing_policy.md** prevail over this document on their own subject matter.
4. Where two documents at the same level appear to differ, apply the **more restrictive** rule, pause the financial action, and ask a Senior Agent to report the conflict to the policy owner.

### CSP-06.3 If no policy covers the situation

Do not infer or invent a rule. Record what was searched, and escalate to a Senior Agent. If the Senior Agent also finds no coverage, escalate to a Team Leader.

### CSP-06.4 Policy lookup record

In the case notes, cite the policy IDs relied on (for example RFD-04.2, SUB-04.3, DSP-02.5, SEC-03) and state which conditions were met.

---

## CSP-07 Decision-Making Authority

### CSP-07.1 Money authority

| Role | Maximum approval value |
|---|---|
| Support Agent | Up to and including £50 |
| Senior Agent | Up to and including £250 |
| Team Leader | Up to and including £1,000 |
| Customer Care Manager, with Finance Operations co-approval | Above £1,000 |

Approval Value is calculated as in CSP-01. Splitting a case to stay below a level is not permitted.

### CSP-07.2 What a Support Agent may decide alone

- Verify, classify, prioritise and document a case.
- Apply a Precautionary Hold where an SI is present and Level 1 is passed, then refer to the FST.
- Apply a Dispute Hold and send a Merchant Response Request.
- Approve a refund up to £50 for a NexaPay Error (Category A), or a subscription refund under SUB-04.2 to SUB-04.4, when every policy condition is met, no Security Indicator is present, and the Approval Value is £50 or less.
- Decline only where a policy exclusion is confirmed by Tier A evidence.
- Cancel subscriptions and process Stop Future Payments Requests at Level 1.
- Request evidence and close as *Awaiting Evidence – Closed*, unless the customer has a Support Need Flag or the case has a Security Indicator or Security Hold (then a Team Leader must review first).

### CSP-07.3 What requires Human Approval above Support Agent level

- Any refund above £50, or any approval where the Approval Value is above £50 (Senior Agent, Team Leader or Customer Care Manager per CSP-07.1).
- Any decline for insufficient or conflicting evidence (Senior Agent or above).
- *Unable to Substantiate* outcomes (Team Leader).
- Exceptions to exclusions or windows (Team Leader).
- Refund to a different method or account (Senior Agent with Finance Operations).
- Goodwill (Team Leader up to £100; Customer Care Manager above £100).
- Provisional Credit (Senior Agent up to £250 with no SI; Disputes Team Lead up to £1,000; Customer Care Manager above £1,000; FST or Security Lead if an SI exists).
- Outcomes of Unrecognised Transaction disputes, contested Merchant Disputes and Chargeback responses (Disputes Team).
- Any decision to lift a Security Hold, apply Restricted or Frozen status, or state that fraud or compromise is confirmed (FST or Security Lead).
- Closing a P1 case (Team Leader). Closing a P2 case (Senior Agent or above).
- Closing a case for a customer with a Support Need Flag for non-response (Team Leader).
- Account closure when a Security Indicator, hold or open dispute exists: not permitted until the FST clears.
- Lowering a priority (Team Leader).

### CSP-07.4 Automated tools

An automated case-assistance tool may gather records, find policy sections, draft case notes and recommend a decision. It must not approve, decline, issue payments, apply or lift restrictions, or tell a customer an outcome without Human Approval from a named employee (customer_escalation_guidelines.md, ESC-07.4).

### CSP-07.5 Where the facts are uncertain

If a required fact is unknown, conflicting or unverifiable, the case is not approved or declined by assumption. The agent requests evidence (CSP-04, Step 7) or escalates (customer_escalation_guidelines.md, ESC-05).

---

## CSP-08 Case Documentation and Closure

### CSP-08.1 Required case notes

Every case must contain, in this order:

1. **Case ID, category code(s), priority, date and time opened.**
2. **Verification:** level achieved and method (no answers or codes).
3. **Security and vulnerability screen:** indicators checked and the result; Support Need Flag if applied.
4. **Customer's report:** neutral summary.
5. **Evidence reviewed:** each item with its tier and source, plus items requested and the deadline.
6. **Policy IDs applied** and which conditions were met, not met, or unknown.
7. **Decision and decision-maker:** outcome, approver's name and level, Approval Value.
8. **Actions taken:** refunds, holds, referrals, with times.
9. **Customer communication:** what was told, when, and the next update date.
10. **Escalations:** to whom, when, and the response.

### CSP-08.2 Documentation rules

- Write facts, not opinions. Do not describe the customer's character.
- Do not record full card numbers, passwords, codes, CVV, security answers or identity-document images. Use the last 4 digits of a card only.
- Record Security Indicator findings in the security section only; do not discuss internal detection rules in the customer-facing communication.

### CSP-08.3 Closure codes

| Code | Use when | Who may close |
|---|---|---|
| Resolved – Refund Issued | Approved refund issued and arrival times communicated | Approver level or any agent after approval |
| Resolved – Information Provided | Enquiry answered or benign cause confirmed and accepted | Support Agent |
| Declined – Policy Exclusion | Exclusion confirmed with Tier A evidence | Support Agent |
| Declined – Evidence | Declined for insufficient or conflicting evidence | Senior Agent or above |
| Unable to Substantiate | Evidence insufficient after ESC-05 steps | Team Leader (Customer Care Manager above £1,000) |
| Awaiting Evidence – Closed | No customer response by the evidence deadline (administrative) | Support Agent; Team Leader review first if Support Need Flag, Security Indicator or Security Hold |
| Escalated – Transferred | Passed to FST, Disputes Team or another team and owned there | Receiving team |
| Cancelled by Customer | Customer withdraws the request in writing | Support Agent |
| Duplicate Case | Same issue already recorded under another Case ID | Support Agent |

### CSP-08.4 Closure checklist

Before closing, confirm that:

1. Every policy condition relied on is recorded.
2. The customer has received the final outcome with the reason and how to request a review.
3. Any refund is issued and the expected arrival time communicated.
4. Any Dispute Hold has been removed only if the dispute is closed.
5. No Security Hold remains unreviewed.
6. P1 closure has Team Leader sign-off; P2 closure has Senior Agent or above sign-off.

### CSP-08.5 Reopening

A closed case may be reopened by the customer within **30 calendar days** of closure if new evidence or information is supplied. After 30 calendar days a new Case ID is opened and the earlier case is linked. A reopened case keeps its original priority unless a Team Leader changes it.

---

## CSP-09 Master Reference Values

These values are used consistently across all six NexaPay policy documents.

| Item | Value |
|---|---|
| Standard Refund Window | 30 calendar days from Transaction Date |
| Error and Fraud Reporting Window (NexaPay Errors and Unrecognised Transactions) | 120 calendar days |
| Subscription Refund Window | 7 calendar days from charge date |
| Duplicate Charge time limit | Same merchant, amount, currency and payment method within 10 minutes |
| Failed transaction automatic reversal | Within 5 business days |
| Pending authorisation release by NexaPay | After 2 business days; customer's bank may take up to 7 business days to show it |
| Decision timeline (Category A with complete Tier A evidence) | Within 1 business day of case opening |
| Decision timeline (other categories) | Within 3 business days of evidence being complete |
| Refund issued | Within 2 business days of approval |
| Refund arrival | Wallet within 1 business day; bank account within 5 business days; card within 10 business days |
| Evidence deadline | 10 business days; reminder at 5; 20 business days for Support Need Flag |
| Reopen window | 30 calendar days after closure |
| Merchant Response Window | 10 business days |
| Dispute acknowledgement | Within 1 business day of case opening |
| Dispute standard resolution target | 15 business days (escalate to Team Leader on day 15) |
| Dispute maximum | 35 business days (escalate to Customer Care Manager on day 35) |
| Customer update frequency | Every 5 business days (every business day for P1) |
| Chargeback Notice escalation | To Disputes Team within 1 business day |
| Priority response targets | P1 1 hour (24/7); P2 4 business hours; P3 1 business day; P4 2 business days |
| Verification failure lockout | 3 failed attempts, 24-hour lockout, refer to FST |
| FST Precautionary Hold review | Within 1 business day |
| FST investigation target | 10 business days (up to 20 with Security Lead approval) |
| Provisional Credit limits | Senior Agent up to £250; Disputes Team Lead up to £1,000; Customer Care Manager above £1,000; maximum 2 per rolling 12 months without Disputes Team Lead |
| Authority limits | Support Agent £50; Senior Agent £250; Team Leader £1,000; Customer Care Manager above £1,000 |
| Goodwill | Team Leader up to £100; Customer Care Manager above £100 |
| Subscription failed-payment schedule | Retries day 2, 4 and 7; Grace Period ends day 7; suspended day 8; terminated day 21 |
| Subscription renewal notices | Annual: 14 calendar days; trial conversion: 3 calendar days; price change: 30 calendar days |
| Subscription cancellation cut-off | Logged before 23:59 UK time on the day before the Renewal Date |

---

## CSP-10 Related Policies

- account_security_policy.md
- refund_policy.md
- subscription_billing_policy.md
- payment_dispute_procedures.md
- customer_escalation_guidelines.md
