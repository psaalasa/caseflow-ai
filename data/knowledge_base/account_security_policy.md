# NexaPay Account Security Policy

- **Document ID:** NXP-SEC
- **Version:** 1.0
- **Owner:** Fraud & Security Team (FST)
- **Applies to:** Support Agents, Senior Agents, Team Leaders, Disputes Team, Fraud & Security Team, Finance Operations, and any automated case-assistance tool used on NexaPay cases
- **Notice:** NexaPay is a fictional company. This is a fictional internal policy. Nothing in it describes or replaces any real law or regulation.
- **Precedence:** Where this policy conflicts with any other NexaPay policy, **this policy prevails** (see SEC-06).

---

## SEC-00 Key Terms Used in This Policy

- **Account Holder:** The person registered as the owner of a NexaPay account.
- **Security Indicator (SI):** A signal listed in SEC-02 that suggests an account may be at risk or that the person contacting NexaPay may not be the Account Holder.
- **Suspected Compromise:** A situation where an SI is present or the customer reports that someone else may have access to their account, credentials, device or payment methods. An agent may record a Suspected Compromise.
- **Confirmed Compromise:** A finding made only by the Fraud & Security Team (FST) that unauthorised access occurred. A Support Agent or Senior Agent must never state that a compromise is confirmed.
- **Security Hold:** Any restriction on an account. Three levels exist: Precautionary Hold, Restricted, and Frozen (SEC-05).
- **FST:** Fraud & Security Team. **Security Lead:** The head of the FST.
- **Business Day:** Monday to Friday, excluding public bank holidays in England. Business hours are 09:00–17:30 UK time.
- **Priority levels:** P1 to P4, defined in customer_escalation_guidelines.md (ESC-01).

---

## SEC-01 Identity Verification

### SEC-01.1 Verification levels

**Level 1 (Standard).** The customer must provide the registered email address **and** correctly answer at least 2 of the following:
1. The last 4 digits of a payment method linked to the account.
2. The date of birth on the account.
3. The amount and merchant of the most recent transaction.

**Level 2 (Enhanced).** Level 1 **and** approval of an in-app confirmation prompt sent to the registered device, or a one-time code sent to the registered email address or phone number and entered by the customer into the secure NexaPay form. The agent must never ask the customer to read a code aloud or type it into chat.

### SEC-01.2 Actions and the verification level they require

| Action | Level required |
|---|---|
| General information, case status, subscription cancellation or Stop Future Payments Request, opening a Dispute Case | Level 1 |
| Refund up to and including £250 | Level 1 |
| Refund above £250 | Level 2 |
| Provisional Credit (any amount) | Level 2 |
| Password reset, change of registered email or phone | Level 2 |
| Adding, replacing or removing a payment method | Level 2 |
| Change of refund destination | Level 2 |
| Wallet withdrawal or payout request | Level 2 |
| Account closure | Level 2 (and see SEC-06.3) |

### SEC-01.3 Verification rules

1. Verification must be completed before any account-specific information is disclosed or any action is taken.
2. A customer who has failed verification **3 times** within one contact or case is locked out of verification for 24 hours. The agent records SI-8 and refers the case to the FST (SEC-03).
3. Agents must never request: the full password, the full card number, the CVV, a one-time code read aloud, a PIN, or remote access to the customer's device.
4. Agents must not request, view or store identity documents. If an identity document check is needed, only the FST may request it through the secure upload channel.
5. A third party (family member, friend, representative) must not be given account information or actions unless the FST has recorded written authority from the Account Holder.
6. Agents must not bypass or relax verification because the customer is distressed, urgent, or insistent. If the customer cannot pass verification, apply SEC-03 and customer_escalation_guidelines.md, ESC-06 if the customer is distressed.

---

## SEC-02 Suspicious Account Activity: Security Indicators

A Security Indicator is present if **any one** of the following is true. Agents must screen for all nine at the start of every dispute, payment-method change and security-related contact, and **before approving every refund, including refunds of £50 or less** (refund_policy.md, RFD-02.1, condition 2).

| ID | Security Indicator |
|---|---|
| SI-1 | A login from a new device or new country within 24 hours before the disputed activity or the requested account change |
| SI-2 | 5 or more failed login attempts within 60 minutes |
| SI-3 | The password, registered email or registered phone was changed within 72 hours before the disputed transaction or the current request |
| SI-4 | A payment method was added within 72 hours before the disputed transaction or the current request |
| SI-5 | The customer reports sharing a password or code, responding to a phishing message, or giving someone remote access to a device |
| SI-6 | The customer reports a lost or stolen device or SIM, or says someone else has access to their phone or email |
| SI-7 | 3 or more transactions to merchants never previously used on the account within 60 minutes |
| SI-8 | The contact fails verification but claims to be the Account Holder, or shows signs of social engineering (pressure, requests to bypass verification, a third party prompting answers) |
| SI-9 | The account already has an FST flag or a Security Hold |

Rules:

- If an SI is present, apply SEC-03 immediately.
- An SI is a reason to investigate, not proof of fraud or of wrongdoing by the customer. Agents must not accuse the customer.
- Agents must not tell the customer which detection rules or thresholds exist, beyond the approved wording in SEC-04.4.

---

## SEC-03 Procedure When a Security Indicator Is Found

1. **Stop** any refund, Provisional Credit, payment-method change, change of email, phone or password, wallet withdrawal, refund-destination change, or account closure.
2. **Apply a Precautionary Hold** if the contact has passed Level 1 verification (SEC-05.1). If Level 1 verification has not been passed, do **not** apply any hold and do not confirm that the account exists; refer to the FST as in item 3.
3. **Refer to the FST** using the escalation package in customer_escalation_guidelines.md (ESC-08). Priority is P1 if unauthorised transactions are ongoing or funds are at immediate risk, otherwise P2.
4. **Tell the customer** only the approved wording in SEC-04.4.
5. **Record** the indicators found, the time, actions taken and customer statements in the case notes.
6. **Continue allowed actions only:** subscription cancellation and Stop Future Payments Requests at Level 1, and giving the customer general safety guidance.

---

## SEC-04 Suspected Account Compromise

### SEC-04.1 When this section applies

Use this section when the customer reports unauthorised access, a hacked account, lost or stolen devices, phishing, or when SI-1 to SI-9 suggests it.

### SEC-04.2 Immediate steps for the agent

1. Verify to Level 1 (SEC-01). If the caller says the account is compromised but cannot pass Level 1: do not confirm any account detail, record SI-8, and refer to the FST as P1 for decision.
2. Apply a Precautionary Hold **only if Level 1 verification has been passed** (SEC-03, item 2). If it has not been passed, do not apply any hold and do not confirm any account detail; the case is referred to the FST under item 3 without a hold.
3. Refer to the FST (P1 if ongoing transactions or active takeover, otherwise P2).
4. Advise the customer to change their password using the official NexaPay app or website only, to secure their email account and device, and to never share codes.
5. Ask the customer to list unauthorised transactions they see. Record transaction IDs and times. Do not open Provisional Credit or refund steps; the FST and Disputes Team decide.
6. If the customer mentions fear for their safety, coercion, or distress, also follow customer_escalation_guidelines.md, ESC-06 immediately.

### SEC-04.3 What agents must not do

- Must not state that an account is "hacked", "compromised" or "fraud has occurred". Only the FST may confirm.
- Must not promise a refund or timeline for recovery.
- Must not contact the customer by any channel other than the registered channels in the case record.
- Must not click links, open attachments or follow instructions found in material the customer forwards. Forward it to the FST.

### SEC-04.4 Approved customer wording

Use these statements or very close equivalents:

- "We have placed a temporary precaution on your account to protect it. Our security team will review it, with a first review within 1 business day."
- "While this review is open, we cannot process refunds or changes to your payment details, email, phone or password."
- "We will never ask you for your full password, full card number, or a code that we send you."

Do not describe internal detection methods.

### SEC-04.5 Recovery

- Only the FST decides whether a Suspected Compromise is a Confirmed Compromise and what recovery steps apply.
- After a Confirmed Compromise the FST resets credentials, requires Level 2 re-verification, and reviews every payment method and subscription before restrictions are lifted.
- The disputes process for transactions on a compromised account runs under payment_dispute_procedures.md and follows the FST findings.

---

## SEC-05 Account Restrictions

### SEC-05.1 Restriction levels

| Level | What it blocks | Who may apply | Who may lift |
|---|---|---|---|
| **Precautionary Hold** | Outgoing payments, wallet withdrawals, refunds, Provisional Credit, changes to payment method, email, phone, password, refund destination, and account closure. The customer can still log in to view the account and can cancel subscriptions. | Support Agent, Senior Agent or above (immediately, if an SI is present and Level 1 passed) | FST only, after review |
| **Restricted** | Everything in Precautionary Hold, plus login until the customer completes Level 2 re-verification | FST analyst | FST analyst |
| **Frozen** | All activity, including access to wallet balance | Security Lead | Security Lead |

### SEC-05.2 Rules

1. An agent who applies a Precautionary Hold must refer the case to the FST in the same contact. The FST must review within **1 business day**.
2. An agent must not lift any Security Hold, regardless of what the customer says or provides.
3. A hold is a protective measure, not a decision about the customer's conduct, and must be described that way.
4. Every hold must have a case record that states who applied it, when, which indicator triggered it, and the planned review time.
5. If a hold is applied by mistake (for example the wrong account), the Team Leader must refer it to the FST immediately for lifting and document the error.

---

## SEC-06 Security Takes Precedence Over Ordinary Procedures

### SEC-06.1 Precedence rule

If a Security Indicator is present or a Security Hold exists, the rules in this policy override every refund, subscription, dispute, customer-service target, goodwill and convenience rule in all other NexaPay policies.

### SEC-06.2 Effects

1. No refund, Provisional Credit or goodwill payment is approved by an agent. The request is **deferred**, not declined. Tell the customer it is waiting on a security review.
2. No change to email, phone, password, payment methods, refund destination or payout details is processed.
3. Time spent with the FST is **not** excluded from the dispute timelines: the 15 and 35 business day targets in payment_dispute_procedures.md (DSP-06.1) continue to run, and FST timelines in SEC-07.1 apply to the security part. Customer *contact* targets (first response and 5-business-day updates; daily for P1) also continue to apply.
4. Evidence deadlines remain as normal, but the case is not closed for non-response without Team Leader review.
5. The agent may still: cancel a subscription, process a Stop Future Payments Request, give general safety guidance, and open or update a Dispute Case.

### SEC-06.3 Account closure

- An account cannot be closed while it has an open Security Indicator, a Security Hold, an open dispute, an open chargeback, or a negative balance.
- The agent records the request and tells the customer closure can be re-requested once the review is complete.

### SEC-06.4 Customer pressure

If a customer insists that a security step be skipped because of urgency, anger, distress, or a claim of authority (for example an employee or senior colleague), the agent must still follow this policy and escalate the pressure itself as SI-8.

---

## SEC-07 Security Investigation and Escalation

### SEC-07.1 FST timelines

| Stage | Target |
|---|---|
| Acknowledge a referral | P1 within 1 hour (24 hours a day, 7 days a week); P2 within 4 business hours |
| First review of a Precautionary Hold | Within 1 business day of the hold |
| Investigation outcome | Within 10 business days of the referral |
| Extended investigation | Up to 20 business days, only with Security Lead approval and a written reason |

### SEC-07.2 FST outputs

The FST records one of the following: *Cleared – no compromise*, *Suspected – continue restriction*, *Confirmed Compromise*, or *Insufficient evidence – escalate to Security Lead*. The FST then tells the case owner what the customer may be told and which restrictions remain.

### SEC-07.3 Mandatory escalation to the Security Lead

- Frozen status is proposed.
- A Provisional Credit above £1,000 on a Security-led case.
- An investigation still open at 20 business days: the Security Lead decides the outcome and informs the Customer Care Manager.
- Three or more linked accounts with Security Indicators.
- Any suspicion that a NexaPay employee or contractor was involved. The case owner must not discuss this with the customer and must report it to the Security Lead directly.

### SEC-07.4 Customer updates

The case owner updates the customer every 5 business days (every business day for P1) using approved wording, even if the update is "the review is still open".

---

## SEC-08 Handling Security Data

1. Case notes must never contain full card numbers, passwords, one-time codes, CVV, security answers, or images of identity documents.
2. When recording a card, use the last 4 digits only.
3. Do not forward screenshots of the customer's full account to personal or non-NexaPay channels.
4. Do not tell a customer that another person has contacted NexaPay about their account unless the FST approves it.
5. Suspicious messages that customers forward (suspected phishing) are passed to the FST and not opened by the agent.

---

## SEC-09 Related Policies

- refund_policy.md (refund deferral and exclusions)
- subscription_billing_policy.md (cancellations during a Security Hold)
- payment_dispute_procedures.md (Security-led disputes, Provisional Credit)
- customer_escalation_guidelines.md (priorities, escalation package, vulnerable customers)
- customer_support_procedures.md (workflow and master reference values)
