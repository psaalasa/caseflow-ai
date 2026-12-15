# NexaPay Customer Escalation Guidelines

- **Document ID:** NXP-ESC
- **Version:** 1.0
- **Owner:** Customer Operations
- **Applies to:** Support Agents, Senior Agents, Team Leaders, Disputes Team, Fraud & Security Team, Finance Operations, and any automated case-assistance tool used on NexaPay cases
- **Notice:** NexaPay is a fictional company. This is a fictional internal policy. Nothing in it describes or replaces any real law or regulation.
- **Precedence:** Security rules in account_security_policy.md take priority over this document (SEC-06).

---

## ESC-00 Key Terms Used in These Guidelines

- **Escalation:** Passing a case to a person or team with more authority, or different expertise, together with an escalation package (ESC-08).
- **Human Approval:** A decision or sign-off made by a named NexaPay employee at the required level. Automated case-assistance tools, including AI-based tools, may summarise evidence and recommend an action but must never give Human Approval, make a final decision, issue a payment, or apply or lift an account restriction.
- **Support Agent / Senior Agent / Team Leader / Customer Care Manager:** The four support levels, in ascending order of authority.
- **Fraud & Security Team (FST) / Security Lead:** The team that handles suspected fraud and account compromise, and its head.
- **Disputes Team / Disputes Team Lead:** The team that decides dispute outcomes, and its lead.
- **Finance Operations (FinOps):** The team that executes payouts and reconciles the ledger.
- **Support Need Flag:** A marker on an account showing the customer needs adjusted handling (ESC-06).
- **Business Day:** Monday to Friday, excluding public bank holidays in England. Business hours are 09:00–17:30 UK time.
- **Security Indicator (SI):** Any of SI-1 to SI-9 in account_security_policy.md (SEC-02).

---

## ESC-01 Case Priority Levels

### ESC-01.1 Priority definitions and response targets

| Priority | Applies when | First human response and escalation acknowledgement |
|---|---|---|
| **P1 – Critical** | Ongoing unauthorised transactions or active account takeover; customer states a risk to their safety or of self-harm; funds still at immediate risk | Within 1 hour, 24 hours a day, 7 days a week |
| **P2 – High** | Formal complaint; suspected fraud that is not ongoing; vulnerable or distressed customer without immediate risk; Security Hold applied; Chargeback Notice; dispute unresolved after 15 business days; Case Value above £1,000 | Within 4 business hours |
| **P3 – Standard** | Ordinary refund, subscription, dispute or account case with no P1 or P2 trigger | Within 1 business day |
| **P4 – Low** | General enquiry or information request with no financial impact | Within 2 business days |

### ESC-01.2 Priority rules

1. If more than one level applies, use the highest.
2. Any agent may raise a priority. Only a Team Leader may lower a priority, and must record the reason.
3. Customer updates on open cases are made every 5 business days. P1 cases are updated every business day.

---

## ESC-02 High-Priority Complaints

### ESC-02.1 What counts as a formal complaint

A contact is a **formal complaint** if the customer says any of the following, or equivalent words:

- they want to make a complaint about NexaPay, its staff or a decision;
- they are dissatisfied with a decision after a review (ESC-04);
- they intend to contact a regulator, ombudsman, solicitor, the press or social media about NexaPay.

### ESC-02.2 Required actions

1. Log the complaint in the case record on the day it is received and mark the case P2 or higher.
2. Pass the case to a Team Leader the same business day. The Team Leader acknowledges the complaint to the customer within 4 business hours.
3. A Support Agent or Senior Agent must **not**: offer compensation, admit or deny fault or legal liability, comment on regulators or legal rights, or argue with the customer.
4. The Team Leader reviews the full case, decides whether the original decision was correct, and approves any goodwill (up to £100). Goodwill above £100 and any complaint with a Case Value above £1,000 require the Customer Care Manager.
5. If the complaint involves suspected fraud, a security matter, or a vulnerable customer, ESC-03 or ESC-06 also applies and the security rules take priority.

---

## ESC-03 Suspected Fraud

### ESC-03.1 What counts as suspected fraud

Suspected fraud exists when any of the following is true:

- Any Security Indicator (SI-1 to SI-9) is present on a dispute, refund or account-change request.
- The customer reports someone else made transactions or accessed the account.
- Evidence supplied appears altered or inconsistent with NexaPay records (for example a receipt amount that does not match the ledger).
- Several linked accounts show the same pattern of disputes or refunds.
- The customer or a caller attempts to obtain information or changes without passing verification.

### ESC-03.2 Required actions

1. Follow account_security_policy.md, SEC-03 immediately (stop refunds and account changes; apply Precautionary Hold if allowed).
2. Refer to the FST with the escalation package (ESC-08). Priority: P1 if ongoing, otherwise P2.
3. Do not accuse the customer or any person of fraud. Do not tell the customer what the FST is looking for.
4. Do not decide, record or say that fraud is "confirmed". Only the FST determines this.
5. Continue to update the customer every 5 business days (every business day for P1) using the approved wording in SEC-04.4.
6. If a NexaPay employee or contractor may be involved, follow SEC-07.3: report directly to the Security Lead and do not discuss it with the customer.

---

## ESC-04 Unresolved Disputes and Reviews of Decisions

### ESC-04.1 Time-based escalation

| Trigger | Escalate to | When |
|---|---|---|
| Dispute or refund case open for 15 business days without resolution | Team Leader | On day 15 |
| Dispute or refund case open for 35 business days | Customer Care Manager | On day 35 |
| Merchant has refused, disputed the facts, or not replied within 10 business days | Disputes Team | Within 1 business day |
| Chargeback Notice received | Disputes Team | Within 1 business day |
| FST investigation still open at 20 business days | Security Lead decides the outcome and informs the Customer Care Manager | On day 20 |

Time during which the case is *Awaiting Customer Evidence* is not counted towards the 15 and 35 business days (20 business days of waiting for a customer with a Support Need Flag).

### ESC-04.2 Review of a decision

A customer who disagrees with a decision may request a review. Review levels:

1. **First review:** A Senior Agent who was not involved in the original decision reviews within 3 business days.
2. **Second review:** If the customer still disagrees, a Team Leader reviews within 5 business days.
3. **Final internal review:** If the customer still disagrees, the Customer Care Manager reviews within 10 business days. This is NexaPay's final internal decision.

At each review the reviewer checks the policy IDs applied, the evidence relied on, and any new evidence. The customer receives a written outcome stating the reason and the next step. A customer who challenges a decision a second time is treated as a formal complaint (ESC-02).

---

## ESC-05 Insufficient Evidence

### ESC-05.1 Definition

**Insufficient Evidence** means the evidence required by the relevant policy (refund_policy.md RFD-08; payment_dispute_procedures.md DSP-05) is incomplete, conflicting, or unverifiable after the customer has been given the standard 10 business days to respond (20 business days for a customer with a Support Need Flag).

### ESC-05.2 Required steps (in order)

1. **Check NexaPay records first.** Do not ask the customer for what NexaPay already holds (Tier A).
2. **Request the missing items** in plain language, with a deadline of 10 business days and a reminder at 5 business days.
3. **If no response by the deadline:** close as *Awaiting Evidence – Closed*. This is an administrative closure and not a decision on the merits. The customer may reopen within 30 calendar days by supplying the evidence. For a customer with a Support Need Flag, a Team Leader must review before closure.
4. **If evidence is supplied but remains insufficient or conflicting:** a Senior Agent carries out further investigation within 5 business days (internal records, merchant contact, FinOps reconciliation).
5. **If still insufficient after step 4:** a Team Leader decides the outcome, recorded as *Unable to Substantiate*. For a Case Value above £1,000, the Customer Care Manager decides.
6. **Never** approve, decline or close a case on assumption, on how credible the customer seems, or on how quickly or emotionally they respond.

### ESC-05.3 Who may decline for lack of evidence

- A Support Agent must not decline a claim for lack of evidence. A Support Agent may only decline where a policy exclusion is confirmed by Tier A evidence (for example a transaction outside the reporting window).
- A decline for conflicting or missing evidence requires a Senior Agent or above.

---

## ESC-06 Vulnerable or Distressed Customers

### ESC-06.1 Recognising a customer who needs adjusted handling

A customer should be treated as needing adjusted handling if they say or show any of the following, even if they do not use the word "vulnerable":

- bereavement, serious illness, or major life disruption affecting their ability to deal with the case;
- financial hardship connected to the case amount (for example the disputed money covers rent or food);
- difficulty understanding the process or communicating (for example language, health or cognitive difficulty);
- strong distress, panic or confusion;
- coercion, abuse or control by another person, or signs the account is used under pressure;
- any statement about harming themselves or being in danger.

Agents must **not** ask for proof of a medical condition or personal circumstance.

### ESC-06.2 Immediate risk (P1)

If the customer says they may harm themselves or are in immediate danger:

1. Stop the ordinary case process. Do not continue with evidence requests or refund discussion.
2. Treat the contact as P1 and transfer to a Team Leader immediately (live handover if on a call or chat).
3. Tell the customer that if they are in immediate danger they should call 999. The agent may also mention Samaritans on 116 123 as a free support line. Do not give medical or counselling advice.
4. Record what the customer said and the actions taken in the case notes, using factual wording.

### ESC-06.3 Adjusted handling (no immediate risk)

1. Set a Support Need Flag on the account with a short factual reason, only with the customer's agreement or where the signs are clear.
2. Mark the case P2 or higher and refer it to a Team Leader the same business day.
3. Offer a phone call or the customer's preferred accessible channel. Do not require the customer to repeat their situation if it is already in the case notes.
4. Extend evidence deadlines to 20 business days. Do not apply reminders in a pressuring tone.
5. A Team Leader must review before any decline, any closure for non-response, or any collection step (for example a failed-payment step under subscription_billing_policy.md, SUB-05).
6. Use plain, calm language. Do not promise outcomes.

### ESC-06.4 Coercion or financial abuse

If signs suggest another person is controlling the account or pressuring the customer: do not discuss the concern on any channel the other person may see, refer to the FST (ESC-03) and a Team Leader, and let the Team Leader decide the safest contact method.

### ESC-06.5 Verification and security still apply

Distress does not remove verification (account_security_policy.md, SEC-01.3, item 6). If a distressed customer cannot pass verification, the Team Leader arranges an alternative route through the FST. Agents must not bypass it.

---

## ESC-07 Human Approval Requirements

### ESC-07.1 Approval authority table (money)

| Role | Maximum approval value |
|---|---|
| Support Agent | Up to and including £50 |
| Senior Agent | Up to and including £250 |
| Team Leader | Up to and including £1,000 |
| Customer Care Manager, with Finance Operations co-approval | Above £1,000 |

The Approval Value is the greater of the Case Value and the customer's total approved refunds in the rolling 30 calendar days, including the current refund. Splitting a case to stay under a level is not allowed.

### ESC-07.2 Actions that always require Human Approval above agent level

| Action | Minimum approver |
|---|---|
| Any refund or credit above the agent's own level | Next level per ESC-07.1 |
| Goodwill payment | Team Leader up to £100; Customer Care Manager above £100 |
| Provisional Credit up to £250 (no Security Indicator) | Senior Agent |
| Provisional Credit above £250 up to £1,000 (no Security Indicator) | Disputes Team Lead |
| Provisional Credit above £1,000 (no Security Indicator) | Customer Care Manager with Finance Operations |
| Provisional Credit on an account with a Security Indicator | FST up to £1,000; Security Lead above £1,000 |
| Outcome of an Unrecognised Transaction dispute or a contested Merchant Dispute | Disputes Team |
| Response to a Chargeback Notice | Disputes Team |
| Decline based on insufficient or conflicting evidence | Senior Agent or above |
| *Unable to Substantiate* outcome | Team Leader (Customer Care Manager above £1,000) |
| Exception to any refund exclusion or window | Team Leader |
| Refund to a different payment method or bank account | Senior Agent with Finance Operations confirmation |
| Lifting any Security Hold | FST (Security Lead for Frozen) |
| Applying Restricted or Frozen status | FST analyst for Restricted; Security Lead for Frozen |
| Closing an account that has a Security Indicator, hold or open dispute | Not permitted until FST clears |
| Statement that fraud or compromise is confirmed | FST only |
| Grace Period extension: first, up to 7 days, once per 12 months | Senior Agent |
| Any other Grace Period extension | Team Leader |
| Lowering a case priority | Team Leader |
| Closing a P1 case | Team Leader |
| Closing a P2 case | Senior Agent or above |

### ESC-07.3 What a Support Agent may decide alone

- Verify the customer and open, classify and prioritise a case.
- Apply a Precautionary Hold when a Security Indicator is present and Level 1 is passed (then refer to the FST).
- Apply a Dispute Hold and send a Merchant Response Request.
- Approve a refund of up to £50 when the case is Category A (NexaPay Error) or a subscription refund under SUB-04.2 to SUB-04.4, all conditions are met, no Security Indicator exists, and the Approval Value is £50 or less.
- Decline where a policy exclusion is confirmed by Tier A evidence.
- Cancel a subscription or process a Stop Future Payments Request at Level 1.
- Request evidence, send reminders, and close as *Awaiting Evidence – Closed* (except where the customer has a Support Need Flag or the case has a Security Indicator or Security Hold, which need Team Leader review first).

### ESC-07.4 Rules for automated case-assistance tools

1. An automated tool may retrieve policy, summarise evidence and propose a decision, but a named human must approve it.
2. The proposed decision must cite policy IDs and list the evidence relied on, and any evidence missing.
3. If the tool cannot find a policy that covers the situation, it must recommend escalation and not infer a rule.
4. The tool must not give customers a commitment about outcomes.

---

## ESC-08 Escalation Package (Required Content)

Every escalation must include all of the following, in the case record:

1. Case ID, customer verification level achieved, priority, and category code.
2. A summary of what the customer reports, in neutral language, with quotes of important statements.
3. The evidence collected (Tier A, B, C) and the evidence still missing.
4. Policy IDs applied or considered, and the specific reason the case exceeds agent authority.
5. Security Indicators found, any Security Hold applied, and any Support Need Flag.
6. The Approval Value and the approver level required.
7. Actions already taken and what the customer has been told.
8. The deadline or target date that applies (customer update date, Chargeback deadline, evidence deadline).

The receiving team must acknowledge the escalation within the response target for the case priority (ESC-01.1). The agent tells the customer the case has been passed to a specialist and when the next update is due, without promising an outcome.

---

## ESC-09 Related Policies

- refund_policy.md (refund authority, exclusions, evidence tiers)
- subscription_billing_policy.md (cancellations, renewals, Grace Period)
- payment_dispute_procedures.md (dispute timelines, Provisional Credit, chargebacks)
- account_security_policy.md (Security Indicators, holds, FST investigation)
- customer_support_procedures.md (workflow and master reference values)
