# Evidence and fictional test documents

All included PDFs are synthetic examples, not payable invoices or confidential financial documents.

| File | Invoice total | Manually supplied PO total | Expected behaviour (not a measured result) |
|---|---:|---:|---|
| [01_match.pdf](test_invoices/01_match.pdf) | INR 11,800 | INR 11,800 | Extract selectable text; matching totals; human verification required |
| [02_mismatch.pdf](test_invoices/02_mismatch.pdf) | INR 14,160 | INR 11,800 | Extract selectable text; INR 2,360 discrepancy; block approval |

## Evidence to capture

Two genuine competitor screenshots are included: [Microsoft Copilot](copilot_invoice_comparison.webp) and [Google Gemini](gemini_invoice_comparison.webp). Add actual prototype screenshots to this folder. Capture only synthetic data; redact account details and other sensitive information. Suggested filenames:

- prototype_matching.png, prototype_mismatch.png, prototype_scan.png
- prototype_correction.png, prototype_audit.png

The competitor screenshots are the actual user-supplied comparison responses. No screenshots have been fabricated. Add links to any additional genuine evidence as needed.
