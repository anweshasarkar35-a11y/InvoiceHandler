# Part B — Competitive teardown

| Test case | Source invoice | Confirmed invoice total | Supplied PO total | Expected comparison |
|-----------|----------------|-------------------------|-------------------|---------------------|
| T1 — Amount match | [01_match.pdf (INV-2001)](assets/test_invoices/01_match.pdf) | INR 11,800 | INR 11,800 | No amount difference |
| T2 — Amount mismatch | [02_mismatch.pdf (INV-2002)](assets/test_invoices/02_mismatch.pdf) | INR 14,160 | INR 11,800 | INR 2,360 higher than PO |

## Observed results

| Tool | Case | Extracted invoice total | Reported difference | Recommendation visible in evidence |
|------|------|-------------------------|---------------------|------------------------------------|
| Microsoft Copilot | T1 | INR 11,800 | INR 0; match | Not visible in supplied screenshot |
| Microsoft Copilot | T2 | INR 14,160 | INR +2,360; mismatch | Not visible in supplied screenshot |
| Google Gemini | T1 | INR 11,800 | INR 0 | Hold for review because of test-document marking and shared PO; would otherwise proceed to human approval after PO clearance |
| Google Gemini | T2 | INR 14,160 | INR +2,360 (20% over PO) | Hold for review because of overage, shared PO and test-document marking |

Both tools extracted the vendor, invoice ID, invoice and due dates, PO number, subtotal, tax and total correctly in both cases. The observed total comparisons were correct in all four tool-case combinations; this is a small demonstration, not a general accuracy estimate.

## Tool 1 — Microsoft Copilot

![Actual Microsoft Copilot comparison response](assets/Competitors_ss/copilot_invoice_comparison.webp)

- **What worked:** Clear side-by-side table; accurate extraction and comparison; visible match/mismatch indicators; source references to page 1 of both invoices.
- **Observed friction / evidence gap:** The visible response gives page-level evidence but does not show how a reviewer corrects a field, resolves the exception or records an approval. It is an informative comparison rather than a demonstrated end-to-end review workflow. The screenshot also does not show the final approval recommendation, so it cannot be assessed.
- **Product implication:** Provide editable fields, a visible discrepancy and a human review decision with an audit event in one workspace. Retain source evidence and avoid equating extracted amounts with verified payment authority.

## Tool 2 — Google Gemini

![Actual Google Gemini comparison response](assets/Competitors_ss/gemini_invoice_comparison.webp)

- **What worked:** Correct amounts and discrepancy; accurately calculates the 20% overage and breaks it down into INR 2,000 subtotal plus INR 360 tax. It identifies the shared purchase order, missing tax-type/rate breakdown, GSTIN, address and bank details, and the fictional/not-payable labels. It explicitly recommends holding both records and reports that payment was not initiated.
- **Observed friction / nuance:** The amount-matching invoice is also placed on hold because of contextual checks. In these fictional inputs that is reasonable caution, not an extraction failure; it illustrates why a reviewer needs to see separate amount-match, input-quality and approval statuses, and what must be resolved to proceed. The response does not demonstrate an interactive correction, explicit approval or recorded audit event. No field-level source quotations are visible in this capture.
- **Product implication:** Distinguish mechanical matching from readiness for approval. A shared PO should trigger verification rather than automatically establish duplicate billing. Show actionable reasons and retain the human review trail.

## Comparative assessment

| Dimension | Microsoft Copilot | Google Gemini |
|-----------|-------------------|---------------|
| Extraction and arithmetic | Correct on both cases | Correct on both cases |
| Visual discrepancy reporting | Clear yes/no match table | Numerical and percentage overage |
| Evidence | Page-level reference visible | Source filenames visible; field-level citation not shown |
| Additional uncertainty | Not visible in screenshot | Missing details, shared PO and fictional labels identified |
| Approval handling | Recommendation not captured | Holds both; no payment initiated |
| Review correction and audit | Not demonstrated in captured response | Not demonstrated in captured response |

No factual extraction or arithmetic failure was observed in either comparison. 