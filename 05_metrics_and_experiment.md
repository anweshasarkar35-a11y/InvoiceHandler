# Part E — Metrics and experiment

## Success metrics
All thresholds below are proposed targets, not measured results. Collect a baseline during shadow mode using the existing manual review process.

| Metric | Definition | Proposed target and window |
|--------|------------|----------------------------|
| North Star | Correctly resolved invoices per active reviewer per week, verified against independent review | 25% above manual baseline by week 4 |
| Activation | New reviewers reaching a useful invoice comparison within 120 seconds / new reviewers starting onboarding | At least 80% during first 2 weeks |
| Retention | Week-1 activated reviewers who complete a review in week 3 / week-1 activated reviewers | At least 60% by week 3; scenario baseline is 32% overall continuation, not directly equivalent |
| Guardrail: silent error rate | AI recommendations containing a material error without a warning / independently checked recommendations | At most 1% during 14-day shadow test |
| Guardrail: override rate | Recommendations corrected or rejected by reviewers / recommendations reviewed | Monitor weekly; investigate above 20%, segmented by reason |

## Shadow mode experiment
Run AI suggestions without changing the existing approval process. Compare each suggestion with independent human review and record material discrepancies, missed warnings, review time and overrides. Include clean, conflicting and incomplete invoices. Use fictional or authorised redacted data.

## Ship-or-kill rule
Move to Assisted Review only if the silent material error rate is at most 1% over 14 consecutive days with at least 200 independently reviewed invoices, and no unflagged high-stakes error. Otherwise remain in Shadow Mode, investigate failure patterns and repeat the evaluation. This is a pilot threshold, not statistical proof of safety. Assisted Review still requires human approval.

## Instrumentation
Capture anonymised session ID, invoice ID, extraction method, confidence, comparison result, review start/end timestamps, corrections, decision and independent verification outcome. Do not log unnecessary sensitive invoice content. Current prototype audit is session-only; production telemetry is proposed.
