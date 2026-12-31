# Part A — User research

## P01 — Marketing lead and Rigel foundation vice president
- Repeated work: coordinating people and aligning teams.
- Incomplete information causes misunderstanding and errors.
- Multiple responsibilities can lead to missed deadlines and follow-ups.
- Concerned about excessive reliance on AI; wants to question its output before trusting it.

Exact excerpts from the Interview:

> I would not completely trust an automated system to check financial or administrative information.

> But if I have to, then I would Ask follow up questions to that automated system and if they can answer properly then I guess I would trust its result.

## P02 — Consulting forum president and student entrepreneurship participant
- Repeatedly reviews documents and connects spreadsheet information.
- Uses Google Sheets and Excel for expenses, budgets and payments.
- Returns incomplete documentation for correction or fixes it during final review.
- Prefers AI processing followed by human checking; accuracy influences trust.

Exact excerpts from the Interview:
> Task that I find myself repeating almost everyday is probably going to multiple similar documents or sheets and then deriving some insights out of it.

> Okay, I use Google sheets or Excel to track expenses, budget, SP and all payment related.

> I would prefer a hybrid way right now, rather than pushing towards fully automation

## P03 — Marketing lead at a student-led lab

| Repetitive work | Constantly writes reminders on her hand or phone, sets reminders and keeps track of deadlines while coordinating multiple societies, events and academic work. |
| Team coordination | Uses lists and associates names with responsibilities. Keeping track of everyone's progress and replies across teams can delay her own work. |
| Most time-consuming responsibility | Budget approval and explaining proposals to administrators. A gap between the intended proposal and what gets approved can reduce the scale of an event. |
| Documentation errors | Has encountered unclear instructions and documentation problems in budgets, MoUs and spreadsheets. Cross-checking dates, signatures, remuneration and edits is important for financial accuracy and accountability. |
| Financial tools | Uses Google Sheets for sponsorship tracking, budgets, expenses and reimbursements; Google Forms linked to Sheets for payment-related records. Mentions Notion as a more organised alternative, especially when many spreadsheets are involved. |
| Manual verification | Reviews and proofreads information herself when colleagues forward it without checking. Errors are sometimes discovered only after information has been distributed widely. |
| Incomplete information | Wants complete, transparent communication because missing information leaves other team members uncertain about decisions, feedback and next steps. |
| Missed deadlines | Has missed deadlines or follow-ups when several activities happen at once; would value assistance with keeping track of them. |
| Biggest frustration | Lack of transparency in fund management, expenses, MoUs and proposals, particularly when the team cannot understand where funds came from or how they were used. |
| Trust in automation | Open to trying AI for financial verification, but currently trusts human verification more for financial tasks. More receptive to automation for administrative records, signatures, emails and meeting calendars. |
| Conditions for trust | Wants the system to demonstrate financial-data privacy, restricted access for authorised people, and its ability to read, understand and verify financial information accurately. |

Exact excerpts from the Interview:

> I think the maximum amount of time goes into passing a budget simply because people are like on administration side unable to go ahead and understand that budgets are different from just their social media reach.

> Because you need someone to constantly cross-check. You need someone to constantly check who put that data in, who put that, who edited that last, etc.

> I think yes, because sometimes I have to manually verify information. I really hope someone could go ahead and do it for me.

> So for that reason I do think it's easier for the person to do it even if it's more time taking. I think I trust that a little bit more.

> I think it will still need to go ahead and show me how it's exactly making sure that my financial information is one completely private, is only accessible to people who are supposed to get access and not everyone.

### Pain points identified

- Fragmented work across multiple spreadsheets and teams creates manual tracking and checking effort.
- Inaccurate or incomplete financial documentation creates rework and uncertainty.
- Reviewing documents after changes is time-consuming; knowing who changed a value matters.
- A lack of transparency around financial decisions makes accountability difficult.
- AI adoption depends on evidence of accuracy, privacy and appropriate human oversight.

### Implications for InvoiceHandler

- Show invoice fields, their source and purchase-order comparisons in one review workspace.
- Flag missing or conflicting details instead of assuming a value or approving automatically.
- Record corrections, reviewer decisions and reasons in the audit history.
- Require manual confirmation before financial approval.
- Use fictional or redacted documents for the public demo. Authorised-access controls and private, persistent storage are production requirements, not features claimed to be implemented in the prototype.

## Synthesis — consolidated findings

All three participants describe a need for human verification or oversight rather than relying blindly on AI. P03 also highlights that willingness to automate depends on the type and sensitivity of the task: administrative automation is more acceptable than unverified financial decisions.



