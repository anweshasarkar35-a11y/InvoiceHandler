# Part C — PRD and strategy

## Problem and target
The assignment scenario reports 68% of beta customers stop using the copilot by week three. This is scenario data, not measured InvoiceHandler performance. Target small finance/ops teams reviewing recurring vendor invoices against purchase orders without dedicated automation staff.

**Job to be done:** When an invoice arrives, help me verify its amounts and supporting evidence quickly so I can approve or hold it confidently without rechecking everything.

## Research-informed prioritisation

The interview findings support a narrow review workflow: P02 and P03 describe repetitive document checking; P01 and P02 emphasise oversight rather than full automation; P03 raises traceability, transparency and restricted access for financial records. The respondents are operational proxies, not representative SMB finance professionals. See [Part A](01_user_research.md).

In the proposed sprint, access to any real financial documents must be restricted and sensitive records must not be used in an unrestricted demo. The current prototype uses fictional or redacted inputs and does not implement role-based access or persistent secure storage.

## Four-week sprint: one AI engineer and one full-stack engineer
| Feature | Acceptance criteria | Delivery |
|---------|---------------------|----------|
| 1. Fast onboarding and extraction | Sample review available without setup; first useful result within 120 seconds; text PDF fields editable; unreadable data flagged | Weeks 1–2: AI engineer extraction; full-stack engineer onboarding |
| 2. Evidence and exception review | Compare invoice and PO totals; show source evidence and uncertainty; unresolved conflicts block approval | Weeks 2–3: AI engineer validation; full-stack engineer review UI |
| 3. Human decisions and audit | Correct fields, approve or reject; record before/after values, reason and timestamp; export audit | Weeks 3–4: full-stack engineer workflow; AI engineer regression tests |

Week 4 includes joint testing and release. Prototype uses rule-based PDF extraction, simulated confidence and sample PO evidence; persistent audit is a proposed sprint deliverable, not a current capability.

## Anti-roadmap
| Cut | Reason |
|-----|--------|
| Automatic payments | Irreversible financial risk; human accountability is central |
| ERP/accounting integrations | Integration effort exceeds sprint capacity; manual PO entry is sufficient to test core value |
| Full OCR for every invoice layout | Accuracy and testing effort; begin with selectable text and manual fallback |
| Multi-user roles and analytics dashboards | Defer until the core review workflow demonstrates repeat usage |

## AI failure matrix
| Situation | UX pattern | Exact microcopy | Fallback | Feedback signal |
|-----------|------------|-----------------|----------|-----------------|
| Low confidence | Highlight uncertain fields; block approval | “Some invoice details could not be verified. Check the original document before approving.” | Manual correction or hold | Field corrected, reason, confidence |
| Conflicting sources | Side-by-side amounts and discrepancy | “Invoice and purchase order totals differ. Resolve the difference before approval.” | Verify PO or request corrected invoice | Difference, source chosen, resolution |
| User overrides AI | Editable fields and reason capture | “You changed the suggested value. Add a reason so this decision can be reviewed later.” | Save corrected value and rerun checks | Original value, new value, reason |
| Irreversible high-stakes action | Explicit confirmation and no automatic execution | “This approval does not send payment. Verify the amount and obtain the required payment authorisation.” | Hold or route to authorised finance reviewer | Amount, reviewer, confirmation or cancellation |

## Prototype versus planned product
The Streamlit demo illustrates the review workflow with fictional scenarios, text extraction and session audit history. Confidence and PO integrations are simulated. The failure matrix describes intended production behaviour; not every safeguard is verified in the demo. No payment execution is supported.
