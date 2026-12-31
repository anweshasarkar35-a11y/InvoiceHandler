
# InvoiceHandler

### Invoice review, with clarity.

InvoiceHandler is an AI-assisted invoice review prototype designed for small and medium-sized business finance and operations teams.

Developed for the AntBox Product Intern Assignment — Problem Set 2.

## Problem Statement

Manual invoice verification can be time-consuming and prone to errors. Finance teams need a reliable way to identify discrepancies, review uncertain information and maintain accountability without blindly trusting automated decisions.

## Proposed Solution

InvoiceHandler provides a structured invoice review workspace where users can examine extracted invoice details, compare invoice amounts against purchase orders, identify discrepancies and make informed approval decisions.

## Key Features

- Interactive invoice review dashboard
- PDF text extraction using pypdf
- Rule-based invoice field identification
- Editable invoice and purchase-order details
- Invoice discrepancy detection
- Simulated AI confidence assessment
- Human-in-the-loop approval and rejection
- Session-level audit history
- CSV export

## Demonstration Scenarios

### Scenario 1: High-confidence match

An invoice with matching purchase-order details that can proceed to human approval.

### Scenario 2: Amount mismatch

An invoice containing a financial discrepancy that requires investigation and correction.

### Scenario 3: Low-confidence extraction

An invoice containing uncertain information that requires manual verification before approval.

## Technology Stack

- Python
- Streamlit
- Pandas
- pypdf
- Regular expressions
- CSS

## Running Locally

Install the dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

## Product Design Principles

- Human accountability over blind automation
- Transparent review decisions
- Clear communication of uncertainty
- Prevention of premature approvals
- Traceability of reviewer actions

## Prototype Limitations

- AI confidence assessments are simulated.
- PDF extraction is limited to selectable text.
- OCR for scanned documents is not implemented.
- Purchase-order records are manually supplied or simulated.
- Audit records are stored within the current session.
- No live accounting integrations or persistent database.

## Future Scope

- OCR integration for scanned invoices
- AI-powered structured invoice extraction
- Field-level confidence assessment
- Accounting and ERP integrations
- Persistent audit records
- Role-based access control
- Duplicate invoice detection

## Disclaimer

InvoiceHandler is a demonstration prototype and is not intended for production financial operations. All built-in sample records are fictional. Users should only upload fictional or redacted documents.

## Developer

Anwesha Sarkar

Computer Science and Engineering | KIIT University

GitHub: https://github.com/anweshasarkar35-a11y
