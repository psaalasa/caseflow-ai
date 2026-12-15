# NexaPay Payment Dispute Procedures

- **Document ID:** NXP-DSP
- **Version:** 1.0
- **Owner:** Disputes Team
- **Applies to:** Support Agents, Senior Agents, Team Leaders, Disputes Team, Fraud & Security Team, Finance Operations, and any automated case-assistance tool used on NexaPay cases
- **Notice:** NexaPay is a fictional company. This is a fictional internal policy. Nothing in it describes or replaces any real law or regulation.

---

## DSP-01 Key Terms and Intake

### DSP-01.1 Key terms

- **Unrecognised Transaction:** A *Completed* transaction the account holder says they did not make and do not recognise.
- **Duplicate Charge:** As defined in refund_policy.md, RFD-04.1 (same account, merchant, amount, currency and payment method; within 10 minutes; single order).
- **Possible Duplicate:** Same merchant and amount charged more than 10 minutes apart, or a Duplicate Charge whose single-order condition cannot be confirmed.
- **Merchant Dispute:** The customer disputes a transaction because of a Merchant Issue (goods or services not delivered or materially not as described).
- **Chargeback:** A reversal that the customer's bank or card issuer starts, rather than a refund NexaPay issues. NexaPay is notified by a Chargeback Notice, which has a response deadline.
- **Dispute Hold:** A ledger marker that blocks any refund on a transaction while a dispute or chargeback is open, to prevent the customer being paid twice.
- **Provisional Credit:** A temporary credit given to the customer while an Unrecognised Transaction is investigated. It may be reversed if the dispute is not upheld.
- **Dispute Case:** A case opened under this document with a unique Dispute Case ID.
- **Dispute Reporting Window:** 120 calendar days from the Transaction Date.
- **Merchant Response Window:** 10 business days from the date the Merchant Response Request is sent.
- **Disputes Team:** The team of Disputes Analysts and the Disputes Team Lead who decide dispute outcomes.
- **Fraud & Security Team (FST):** The team that investigates suspected fraud and account compromise (account_security_policy.md).
- **Security Indicator (SI):** Any of SI-1 to SI-9 in account_security_policy.md (SEC-02).
- **Business Day:** Monday to Friday, excluding public bank holidays in England.

### DSP-01.2 Intake rules (apply to every dispute)

1. Verify the customer. Level 1 is required to open a Dispute Case. Level 2 is required before any Provisional Credit (account_security_policy.md, SEC-01).
2. Check the ledger for the transaction. Confirm its status, amount, merchant descriptor and Transaction Date.
3. Check for an existing refund, reversal, Dispute Hold or chargeback on the same transaction. If one exists, do not issue another refund.
4. Screen the account for Security Indicators SI-1 to SI-9 **before** any other investigation step. If any is present, follow DSP-02.2.
5. Classify the dispute (Unrecognised, Duplicate, Merchant Dispute, Chargeback) and assign a priority under customer_escalation_guidelines.md, ESC-01.
6. Acknowledge the Dispute Case to the customer within 1 business day of opening it.
7. Apply a Dispute Hold to the transaction. (A straightforward Duplicate Charge refunded directly under refund_policy.md, RFD-04.2 without opening a Dispute Case does not need a hold.)

---

## DSP-02 Unrecognised Transactions

### DSP-02.1 Eligibility to open the investigation

- The customer must report within the 120-day Dispute Reporting Window. If a report is made later, a Team Leader decides whether to open a case, and only where Tier A evidence suggests a NexaPay Error or confirmed compromise.
- An Unrecognised Transaction is never handled as an ordinary refund. Support Agents must not promise a refund or tell the customer the outcome.

### DSP-02.2 Security screening comes first

1. If any Security Indicator is present, or the customer says they think someone else accessed their account, the case is **Security-led**: apply a Precautionary Hold (account_security_policy.md, SEC-05), refer the case to the FST as P1 if transactions are ongoing or P2 otherwise, and follow SEC-04.
2. In a Security-led case the FST decides the account-compromise question. The Disputes Team decides the dispute outcome using the FST findings.
3. Do not continue ordinary dispute steps that would change the account (for example payment method changes) until the FST clears the account.

### DSP-02.3 Common benign causes the agent must check before referring a non-security case

1. **Merchant descriptor mismatch:** The name on the statement differs from the merchant's trading name. Look up the descriptor and show the customer the merchant details.
2. **Subscription or mandate:** The transaction is a renewal under a subscription the customer previously authorised. Check the subscription record. If the customer does not recognise the subscription itself, treat it as unrecognised.
3. **Authorised family or business user:** Someone else with the customer's permission used the account or payment method.
4. **Pending authorisation:** A temporary hold that is not a Completed transaction (refund_policy.md, RFD-05.3). No dispute is needed.

If a benign cause is confirmed with Tier A evidence and the customer accepts it, record the finding and close the case as *Resolved – Information Provided*. If the customer still does not recognise it, continue.

### DSP-02.4 Investigation steps for a non-security Unrecognised Transaction

1. Collect the evidence in DSP-05.1.
2. Request a Merchant Response Request for transaction details (order reference, delivery address, device or account used) if the merchant is a NexaPay merchant.
3. Compare the transaction with the account activity log: device, login session, approved authentication prompt, and previous use of the same merchant.
4. Pass the completed evidence package to the Disputes Team. A Support Agent or Senior Agent must not decide an Unrecognised Transaction outcome.

### DSP-02.5 Provisional Credit

Provisional Credit may be given only if ALL of the following are true:

1. The report is within the 120-day Dispute Reporting Window.
2. The customer is verified at Level 2.
3. No Security Indicator is present (if one is present, see the FST rule below).
4. The customer has received no more than 2 Provisional Credits in the rolling 12 months. A third requires the Disputes Team Lead.
5. The credit is approved at the correct level:

| Approval Value | Approver (no Security Indicator) |
|---|---|
| Up to and including £250 | Senior Agent |
| Above £250 up to and including £1,000 | Disputes Team Lead |
| Above £1,000 | Customer Care Manager with Finance Operations co-approval |

- **If a Security Indicator is present:** Provisional Credit requires FST approval for any amount up to £1,000, and the Security Lead for any amount above £1,000. Support Agents and Senior Agents must not issue it.
- The Approval Value is calculated as in refund_policy.md, RFD-09.2.
- The customer must be told in writing that a Provisional Credit may be reversed if the dispute is not upheld.
- Provisional Credit is issued within 2 business days of approval.

### DSP-02.6 Possible outcomes (decided only by the Disputes Team)

- **Upheld:** Transaction was not authorised. Refund is made permanent and any Dispute Hold removed.
- **Not upheld:** Evidence indicates the customer or an authorised person made the transaction. Any Provisional Credit is reversed only after the customer receives written notice at least 5 business days in advance and a chance to supply further evidence.
- **Referred to Security:** An FST determination is needed first.
- **Withdrawn:** The customer withdraws the dispute in writing.

---

## DSP-03 Duplicate Payment Investigations

### DSP-03.1 When this applies

Use this section when a customer reports being charged twice, and either:

- the charges meet conditions 1 to 3 of refund_policy.md, RFD-04.1 but the single-order condition is not confirmed, or
- the charges are more than 10 minutes apart (Possible Duplicate).

If all four conditions of RFD-04.1 are met on NexaPay records, no investigation is needed. Refund under refund_policy.md, RFD-04.2.

### DSP-03.2 Investigation steps

1. Retrieve both transaction records (IDs, timestamps, amounts, merchant, payment method, checkout session ID).
2. Check whether the checkout session IDs are the same or different. Two different checkout sessions suggest two separate customer actions.
3. Send a Merchant Response Request asking for the order records for both charges.
4. Merchant records show one order and one item delivered: confirmed Duplicate Charge. Refund every charge after the first under refund_policy.md, RFD-04.2.
5. Merchant records show two separate orders, or the merchant does not respond: do not refund as a duplicate. Treat as a Merchant Dispute (DSP-04) if the customer says the second order was not wanted, or close with an explanation if the customer accepts two orders.
6. If the customer says they made only one purchase but merchant records show two orders: treat as an Unrecognised Transaction for the second charge (DSP-02).

### DSP-03.3 Decision authority

- A Support Agent may decide a confirmed Duplicate Charge within £50.
- A Senior Agent may decide a confirmed Duplicate Charge up to £250.
- Above £250, follow the authority table in refund_policy.md, RFD-09.1.
- An agent must not refund a Possible Duplicate without merchant order evidence (Tier B or merchant-provided).

---

## DSP-04 Payment Disputes and Chargebacks

### DSP-04.1 Merchant Disputes

1. Confirm the customer contacted the merchant, or ask the customer to do so and supply the merchant's reply. The customer must provide the evidence in DSP-05.1 (Merchant Dispute).
2. Send a Merchant Response Request. The merchant has 10 business days to respond.
3. If the merchant agrees to refund: confirm the refund appears in the ledger and close the case.
4. If the merchant refuses with evidence, disputes the facts, or does not respond within 10 business days: pass the case to the Disputes Team with the full evidence package.
5. The Disputes Team decides the outcome. A Support Agent or Senior Agent must not decide a Merchant Dispute that the merchant has contested.

### DSP-04.2 Chargeback Notices

- A Chargeback Notice means the customer's bank or card issuer has started a reversal. The notice has a response deadline set by the issuer.
- The agent who receives or notices a Chargeback Notice must escalate it to the Disputes Team **within 1 business day** and mark the case P2.
- Only the Disputes Team may respond to or accept a Chargeback. Agents must not respond to the issuer.
- The Disputes Team Lead owns the response deadline.

### DSP-04.3 Customer says they will contact their bank

- Agents must not discourage a customer from contacting their bank or card issuer.
- Agents may tell the customer that if a Chargeback is started, NexaPay will not also refund the same transaction, because the customer cannot be paid twice.
- Agents must not give legal advice or say what the bank will decide.

### DSP-04.4 Dispute Hold and double-recovery prevention

- A Dispute Hold blocks any refund on the transaction while a dispute or chargeback is open.
- Before any refund, an agent must check for a Dispute Hold or chargeback marker. If one is present, do not refund. Escalate to the Disputes Team. The only exception is the refund that resolves the dispute itself: a confirmed Duplicate Charge under DSP-03.2 step 4 issued by the case owner who applied the hold, or a refund ordered by the Disputes Team.
- The Disputes Team removes a Dispute Hold only when the dispute is closed.

### DSP-04.5 Decision authority

| Decision | Who may decide |
|---|---|
| Open a Dispute Case; apply Dispute Hold; send Merchant Response Request | Support Agent |
| Confirmed Duplicate Charge refund within authority | Support Agent up to £50; Senior Agent up to £250 |
| Provisional Credit | See DSP-02.5 |
| Outcome of an Unrecognised Transaction dispute | Disputes Team only |
| Outcome of a contested Merchant Dispute | Disputes Team only |
| Chargeback response or acceptance | Disputes Team only |
| Reversal of a Provisional Credit | Disputes Team Lead |

---

## DSP-05 Required Investigation Evidence

### DSP-05.1 Evidence by dispute type

**Unrecognised Transaction (minimum evidence package)**
1. Transaction ID, date and time, amount, merchant descriptor (Tier A).
2. Security Indicator screen result, recorded as pass or the indicators found (Tier A).
3. Account activity log for the 72 hours before the transaction: logins, devices, regions, authentication prompts, changes to email, phone, password or payment methods (Tier A).
4. Payment methods linked to the account at the time of the transaction (Tier A).
5. Any previous transactions with the same merchant and any linked subscription record (Tier A).
6. The customer's statement answering: did they have their device and payment method at the time, does anyone else have access, did they share any code or link (Tier C).
7. Merchant order details where available (Tier B).

**Duplicate Charge or Possible Duplicate**
1. Both transaction IDs, timestamps, checkout session IDs, amounts and status (Tier A).
2. Merchant order record for both charges (Tier B or merchant-provided).

**Merchant Dispute**
1. Transaction record (Tier A).
2. Order confirmation or receipt (Tier B).
3. Description of what was not delivered or not as described, with the date it was noticed (Tier B or Tier C).
4. Proof the customer contacted the merchant and the merchant's reply, or a statement that there was no reply (Tier B).
5. The merchant's response from the Merchant Response Request (merchant-provided).

**Chargeback**
1. Chargeback Notice reference, reason as stated by the issuer, and response deadline (Tier A).
2. The full evidence package for the underlying dispute type.

### DSP-05.2 Evidence rules

- Evidence rules in refund_policy.md, RFD-08.3 apply. Tier C alone is not sufficient to decide any dispute.
- The customer has 10 business days to supply requested evidence, with a reminder at 5 business days. A customer with a Support Need Flag has 20 business days.
- If evidence is not supplied by the deadline, close with *Awaiting Evidence – Closed*. The customer may reopen within 30 calendar days. This is not a decision on the merits.
- If evidence is supplied but remains insufficient, follow customer_escalation_guidelines.md, ESC-05.
- The agent must not draw conclusions about the customer's honesty from tone, delay or emotion.

---

## DSP-06 Investigation Timelines and Escalation

### DSP-06.1 Timeline targets

| Stage | Target |
|---|---|
| Acknowledge the Dispute Case to the customer | Within 1 business day of case opening |
| Merchant Response Window | 10 business days from sending the Merchant Response Request |
| Standard resolution | Within 15 business days of case opening |
| Maximum investigation time | 35 business days of case opening |
| Customer updates | Every 5 business days while open (every business day for P1) |
| Escalate a Chargeback Notice to the Disputes Team | Within 1 business day |
| Notice before reversing a Provisional Credit | At least 5 business days |

- Time during which the case is *Awaiting Customer Evidence* (up to 10 business days, or 20 for a customer with a Support Need Flag) does not count towards the 15 and 35 business day targets.
- Time the case spends with the FST **does** count. The FST investigation target is 10 business days and may be extended to 20 business days by the Security Lead (account_security_policy.md, SEC-07). The customer still receives updates every 5 business days.

### DSP-06.2 Mandatory escalation triggers

| Trigger | Escalate to | When |
|---|---|---|
| Any Security Indicator found | FST | Immediately, before further investigation |
| Chargeback Notice received | Disputes Team | Within 1 business day |
| Merchant refuses, disputes the facts, or does not respond within 10 business days | Disputes Team | Within 1 business day of the trigger |
| Case not resolved after 15 business days | Team Leader | On day 15 |
| Case not resolved after 35 business days | Customer Care Manager | On day 35 |
| Customer disputes the outcome or says they will make a formal complaint | Senior Agent, then per customer_escalation_guidelines.md, ESC-02 and ESC-04 | Same business day |
| Evidence is insufficient after the evidence period | Per customer_escalation_guidelines.md, ESC-05 | On expiry |
| Customer shows vulnerability or distress | Team Leader | Same business day (immediately if risk of harm) |
| Case Value above £1,000 | Team Leader, then Customer Care Manager for approval above £1,000 | At case opening |

### DSP-06.3 Closing a Dispute Case

- The customer must receive a written outcome that states the decision, the reason, any Provisional Credit action, and how to request a review.
- Remove the Dispute Hold only when the outcome is recorded and, where applicable, any refund has been issued.
- Record the policy IDs applied, evidence relied on and the approver (customer_support_procedures.md, CSP-08).

---

## DSP-07 Related Policies

- refund_policy.md (duplicate and incorrect charges, evidence tiers, approval authority)
- subscription_billing_policy.md (unrecognised subscriptions, renewal disputes)
- account_security_policy.md (Security Indicators, Precautionary Hold, FST investigation)
- customer_escalation_guidelines.md (priorities, complaints, insufficient evidence, human approval)
- customer_support_procedures.md (workflow and master reference values)
