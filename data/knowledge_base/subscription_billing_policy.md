# NexaPay Subscription Billing Policy

- **Document ID:** NXP-SUB
- **Version:** 1.0
- **Owner:** Billing Operations
- **Applies to:** Support Agents, Senior Agents, Team Leaders, Finance Operations, and any automated case-assistance tool used on NexaPay cases
- **Notice:** NexaPay is a fictional company. This is a fictional internal policy. Nothing in it describes or replaces any real law or regulation.

---

## SUB-01 Key Terms Used in This Policy

- **Subscription:** A recurring payment arrangement where the customer authorises NexaPay to charge a payment method repeatedly on a schedule.
- **NexaPay Plan:** A subscription owned and sold by NexaPay itself. Current NexaPay Plans are NexaPay Plus Monthly (£4.99 per month) and NexaPay Plus Annual (£49.99 per year). NexaPay decides refunds and cancellations for NexaPay Plans.
- **Merchant Subscription:** A subscription set up by a third-party merchant and processed through NexaPay. The merchant controls the service and its terms. NexaPay controls only the payment (see SUB-03.4 and SUB-04.6).
- **Renewal Date:** The date a recurring charge is first attempted for the next billing cycle.
- **Renewal Notice:** A notification sent to the customer before a renewal or trial conversion (see SUB-02.3). Whether it was sent is shown in the NexaPay notification log (Tier A).
- **Cancellation Request:** A request to end a NexaPay Plan. **Stop Future Payments Request:** A request to withdraw NexaPay's authority to charge a Merchant Subscription.
- **Usage:** Any logged use of a paid feature of a NexaPay Plan after the date of the charge in question, as shown in the NexaPay usage log (Tier A).
- **Subscription Refund Window:** 7 calendar days from the charge date.
- **Standard Refund Window:** 30 calendar days from the Transaction Date.
- **Error and Fraud Reporting Window:** 120 calendar days from the Transaction Date.
- **Grace Period:** The 7 calendar days after a failed renewal during which service continues (see SUB-05).
- **Business Day:** Monday to Friday, excluding public bank holidays in England.
- **Security Indicator (SI) / Security Hold:** Defined in account_security_policy.md (SEC-02 and SEC-05).
- **Evidence Tiers:** Tier A (NexaPay system records), Tier B (customer or merchant documents), Tier C (customer statement only). Defined in refund_policy.md (RFD-08).

---

## SUB-02 Recurring Payments and Renewals

### SUB-02.1 Authorisation

- A subscription may only be charged where a valid recurring payment authorisation (mandate) exists in the subscription record. If no mandate is found for a charge that the customer disputes, treat it as an Incorrect Charge and follow refund_policy.md, RFD-04.3.
- The authorisation record shows the amount, billing cycle, start date and payment method that the customer approved.

### SUB-02.2 Renewal charging

- NexaPay attempts the renewal charge on the Renewal Date using the payment method on the subscription.
- Monthly NexaPay Plans renew every month on the same day number. If that day does not exist in a month, the renewal occurs on the last day of that month.
- Annual NexaPay Plans renew once per year on the anniversary of the start date.

### SUB-02.3 Renewal Notices (NexaPay Plans)

| Situation | Notice required | Timing |
|---|---|---|
| Annual renewal | Yes | At least 14 calendar days before the Renewal Date |
| Free trial converting to a paid plan | Yes | At least 3 calendar days before conversion |
| Price change on any plan | Yes | At least 30 calendar days before the first charge at the new price |
| Monthly renewal at an unchanged price | No | Not applicable |

An agent must confirm in the notification log whether a required notice was sent. If the log does not show a required notice, treat it as not sent. The agent must not assume it was sent.

### SUB-02.4 Price changes

If the amount charged is higher than the amount in the authorisation record and no price-change notice is logged at least 30 calendar days before the charge, the difference is an Incorrect Charge. Refund the difference under refund_policy.md, RFD-04.3.

---

## SUB-03 Subscription Cancellations

### SUB-03.1 How cancellation works for NexaPay Plans

- A customer may cancel at any time in the app, on the website, or through a Support Agent.
- Cancellation takes effect at the end of the current paid billing period. The customer keeps access until then.
- No refund of the current paid period is given on cancellation alone (see SUB-06).

### SUB-03.2 Cancellation cut-off

- A Cancellation Request or Stop Future Payments Request that is **logged before 23:59 UK time on the day before the Renewal Date** prevents the next renewal charge.
- A request logged on the Renewal Date or later does not prevent that renewal charge. It prevents the following one. The charge for that renewal is handled under SUB-04.
- If a charge is taken after a request logged before the cut-off, this is an Incorrect Charge. The customer is entitled to a full refund of that charge (SUB-04.2).

### SUB-03.3 Agent authority and verification

- A Support Agent may process a cancellation after Level 1 verification (account_security_policy.md, SEC-01).
- Cancellation and Stop Future Payments Requests are permitted even when the account has a Security Hold, because they stop future charges. No refund, payment-method change or other account change may be processed during a Security Hold.
- The agent must log the request time, channel, and the confirmation sent to the customer.

### SUB-03.4 Merchant Subscriptions

- A Stop Future Payments Request withdraws NexaPay's authority to charge the merchant's future payments. It does **not** cancel the customer's contract or service with the merchant.
- The agent must tell the customer to also contact the merchant to cancel the service.
- Refunds for Merchant Subscriptions follow SUB-04.6.

---

## SUB-04 Unexpected Renewal Charges

An *unexpected renewal charge* is a recurring charge the customer says they did not expect. Apply the conditions below **in order** and stop at the first condition that applies.

### SUB-04.1 Pre-check (before any condition)

1. Verify the customer (Level 1; Level 2 if the refund is above £250).
2. Check for Security Indicators or a Security Hold. If present, defer the refund and follow account_security_policy.md, SEC-06.
3. If the customer says they did not create or do not recognise the subscription at all (not merely the renewal), do not use this section. Follow payment_dispute_procedures.md, DSP-02.
4. Confirm the subscription type (NexaPay Plan or Merchant Subscription), charge date, and whether a prior refund exists.

### SUB-04.2 Condition 1: charge after a confirmed cancellation

- **Applies when:** A Cancellation Request or Stop Future Payments Request was logged before the SUB-03.2 cut-off, and a charge was still taken.
- **Reporting window:** 120 calendar days.
- **Decision:** Full refund of that charge. This is a NexaPay Error (Category A). A Support Agent may approve within their authority.
- **Evidence:** Tier A request log and ledger.

### SUB-04.3 Condition 2: required Renewal Notice not sent

- **Applies when:** The renewal or trial conversion required a Renewal Notice under SUB-02.3 and the notification log does not show it was sent.
- **Reporting window:** 30 calendar days.
- **Decision:** Full refund of that charge, whether or not there has been Usage. A Support Agent may approve within their authority.
- **Evidence:** Tier A notification log.

### SUB-04.4 Condition 3: notice sent, reported within 7 calendar days, no Usage

- **Applies when:** A NexaPay Plan renewed, any required Renewal Notice was sent, the customer reports within the 7-day Subscription Refund Window, and the usage log shows no Usage since the charge.
- **Decision:** Full refund of that charge. A Support Agent may approve within their authority. The agent should also offer to cancel the plan.
- **Evidence:** Tier A charge date, notification log, usage log.

### SUB-04.5 Condition 4 and 5: not eligible

- **Condition 4:** Notice was sent and the customer reports 8 to 30 calendar days after the charge, or there has been Usage. Not eligible for a refund under policy. A Support Agent may decline, confirming the dates and usage with Tier A evidence. The agent may recommend goodwill to the Team Leader (refund_policy.md, RFD-09.4).
- **Condition 5:** The customer reports more than 30 calendar days after the charge and Conditions 1 and 2 do not apply. Not eligible. A Support Agent may decline with Tier A evidence.
- In both cases the agent should offer cancellation to prevent future charges, and explain how to request a review (customer_escalation_guidelines.md, ESC-04).

### SUB-04.6 Merchant Subscriptions

- NexaPay decides only NexaPay Errors on a Merchant Subscription: a charge taken after a confirmed Stop Future Payments Request (Condition 1, SUB-04.2), a charge that differs from the authorised amount, and duplicate charges (refund_policy.md, RFD-04). Conditions 2 to 5 do not apply to Merchant Subscriptions.
- For any other complaint (the customer did not want the renewal, did not use the service, or disputes the merchant's terms), NexaPay does not refund. The agent follows refund_policy.md, RFD-02.3 and sends a Merchant Response Request.
- NexaPay's usage log does not cover merchant services. The agent must not decide a Merchant Subscription refund based on the customer's statement about usage.

---

## SUB-05 Failed Subscription Payments

### SUB-05.1 Retry and status schedule

Day 0 is the Renewal Date, when the first payment attempt fails.

| Day | Event | Service status |
|---|---|---|
| 0 | First attempt fails; customer notified | Active (Grace Period) |
| 2 | Retry 1 | Active (Grace Period) |
| 4 | Retry 2 | Active (Grace Period) |
| 7 | Retry 3; Grace Period ends at 23:59 UK time | Active until end of day |
| 8 | Subscription suspended if unpaid | Suspended |
| 21 | Subscription terminated at 23:59 UK time if still unpaid | Terminated |

### SUB-05.2 Rules

1. During the Grace Period and while Suspended, the customer may pay manually or update the payment method and the subscription resumes immediately on successful payment.
2. Adding or replacing a payment method requires Level 2 verification (account_security_policy.md, SEC-01). Agents must never take card numbers, CVV or passwords by chat, email or phone. The customer adds the method through the secure app or website flow.
3. Agents must not waive the amount due for a failed cycle.
4. A Senior Agent may approve a single extension of the Grace Period by up to 7 calendar days once in any 12 months. Any further extension or any longer extension requires a Team Leader.
5. On Termination, the unpaid amount for that cycle is voided and the customer must start a new subscription to regain access.
6. If a payment is shown as *Failed* in the notification log but the customer's bank shows a debit, follow refund_policy.md, RFD-05.
7. If the customer reports bereavement, serious hardship, or other vulnerability as the reason for non-payment, apply customer_escalation_guidelines.md, ESC-06 before any further collection steps.

---

## SUB-06 Refunds Following Cancellation

### SUB-06.1 General rule

A cancellation, by itself, does not entitle the customer to a refund. Access continues to the end of the paid period and no pro-rata refund is given for unused time.

### SUB-06.2 When a refund after cancellation is allowed

| Situation | Refund | Decider |
|---|---|---|
| Charge taken after a request logged before the SUB-03.2 cut-off | Full refund of that charge (120-day window) | Agent within authority |
| Required Renewal Notice not sent (SUB-04.3) | Full refund of that charge (30-day window) | Agent within authority |
| Cancelled within the 7-day Subscription Refund Window and no Usage (SUB-04.4) | Full refund of that charge | Agent within authority |
| NexaPay discontinues a NexaPay Plan or removes paid features during a paid term | Pro-rata refund of the unused full months | Team Leader |
| Any other situation | No refund | Agent declines per SUB-04.5, or recommends goodwill |

### SUB-06.3 Account closure

- A customer closing their account with an active NexaPay Plan receives no refund for the remaining period.
- Account closure is not permitted while the account has a Security Indicator, a Security Hold or an open dispute. The agent refers the request under account_security_policy.md, SEC-06.

---

## SUB-07 Approval Authority for Subscription Cases

| Action | Support Agent | Senior Agent | Team Leader | Customer Care Manager |
|---|---|---|---|---|
| Cancel a plan or process a Stop Future Payments Request (Level 1) | Yes | Yes | Yes | Yes |
| Refund under SUB-04.2, SUB-04.3 or SUB-04.4 | Up to £50 | Up to £250 | Up to £1,000 | Above £1,000 (with Finance Operations) |
| Decline under SUB-04.5 where Tier A shows dates or Usage | Yes | Yes | Yes | Yes |
| Decline based on missing or conflicting evidence | No | Yes | Yes | Yes |
| Grace Period extension (first, up to 7 days, once per 12 months) | No | Yes | Yes | Yes |
| Any other Grace Period extension | No | No | Yes | Yes |
| Pro-rata refund after NexaPay discontinuation | No | No | Yes | Yes |
| Goodwill payment | No | No | Up to £100 | Above £100 |

The Approval Value calculation in refund_policy.md (RFD-09.2) applies to every refund in this table.

---

## SUB-08 Related Policies

- refund_policy.md (refund eligibility, evidence tiers, payout timelines)
- payment_dispute_procedures.md (unrecognised subscriptions, merchant disputes)
- account_security_policy.md (verification, Security Holds)
- customer_escalation_guidelines.md (reviews, vulnerable customers, human approval)
- customer_support_procedures.md (workflow and master reference values)
