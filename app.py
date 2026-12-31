import streamlit as st
import pandas as pd
import re
from pypdf import PdfReader
from datetime import datetime
from io import BytesIO

st.set_page_config(
    page_title="InvoiceHandler | Invoice Review Copilot",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- Theme ---------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

/* GLOBAL FONT */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* MAIN APPLICATION BACKGROUND */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #E8F5E9 !important;
}

/* TOP HEADER */
[data-testid="stHeader"] {
    background: #E8F5E9 !important;
}
[data-testid="stHeader"] button {
    color: #17243D !important;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #101B35 !important;
}
[data-testid="stSidebar"] > div {
    background: #101B35 !important;
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* SIDEBAR NAVIGATION */
[data-testid="stSidebar"] .stButton > button {
    background: #17243D !important;
    color: #FFFFFF !important;
    border: 1px solid #344563 !important;
    border-radius: 9px;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #263D65 !important;
    border-color: #D1EBD6 !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: #D1EBD6 !important;
    border-color: #D1EBD6 !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"] * {
    color: #101B35 !important;
}

/* GENERAL HEADINGS */
h1, h2, h3, h4 {
    font-family: 'Manrope', sans-serif;
    color: #17243D !important;
}

/* MAIN CONTENT TEXT */
[data-testid="stMain"] {
    color: #17243D !important;
}
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] .stMarkdown,
[data-testid="stMain"] [data-testid="stWidgetLabel"] p {
    color: #374151 !important;
}

/* HERO BANNER */
.hero {
    background: linear-gradient(115deg, #101B35, #263D65);
    padding: 26px 30px;
    border-radius: 18px;
    color: #FFFFFF;
    margin-bottom: 18px;
}
.hero h1 {
    color: #D1EBD6 !important;
    font-size: 32px;
    margin: 0 0 6px 0;
}
[data-testid="stMain"] .hero p {
    color: #FFFFFF !important;
    margin: 0;
    font-size: 14px;
}
.eyebrow {
    color: #D1EBD6 !important;
    text-transform: uppercase;
    letter-spacing: 1.7px;
    font-size: 10px;
    font-weight: 700;
}

/* METRIC CARDS */
.metric-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E0;
    border-radius: 14px;
    padding: 17px 18px;
    min-height: 105px;
    box-shadow: 0 3px 10px rgba(16, 27, 53, 0.04);
}
.metric-label {
    color: #64748B !important;
    font-size: 12px;
    font-weight: 600;
}
.metric-value {
    color: #17243D !important;
    font-size: 27px;
    font-weight: 800;
    font-family: 'Manrope', sans-serif;
    margin-top: 7px;
}
.metric-note {
    color: #64748B !important;
    font-size: 11px;
    margin-top: 2px;
}

/* PANELS */
.panel {
    background: #FFFFFF;
    border: 1px solid #DCE7E0;
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 14px;
    box-shadow: 0 3px 10px rgba(16, 27, 53, 0.04);
}
.panel h1,
.panel h2,
.panel h3,
.panel h4 {
    color: #17243D !important;
}
.panel p {
    color: #374151 !important;
}
.small-muted {
    color: #64748B !important;
    font-size: 12px;
}

/* STATUS PILLS */
.pill {
    display: inline-block;
    border-radius: 20px;
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 700;
}
.pill-green {
    background: #D1EBD6;
    color: #177245 !important;
}
.pill-amber {
    background: #FFF4DC;
    color: #996400 !important;
}
.pill-red {
    background: #FDEBEC;
    color: #B4232F !important;
}
.pill-blue {
    background: #E8EEF5;
    color: #17243D !important;
}

/* STREAMLIT METRICS */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE7E0;
    padding: 12px 15px;
    border-radius: 12px;
}
div[data-testid="stMetric"] * {
    color: #17243D !important;
}

/* BUTTONS */
.stButton > button,
.stFormSubmitButton > button {
    border-radius: 9px !important;
    font-weight: 600;
    min-height: 42px;
    transition: all 0.2s ease;
}

/* PRIMARY BUTTONS */
[data-testid="stMain"] button[kind="primary"] {
    background: #17243D !important;
    color: #FFFFFF !important;
    border: 1px solid #17243D !important;
}
[data-testid="stMain"] button[kind="primary"] p {
    color: #FFFFFF !important;
}
[data-testid="stMain"] button[kind="primary"]:hover {
    background: #263D65 !important;
    border-color: #263D65 !important;
}

/* SECONDARY BUTTONS */
[data-testid="stMain"] button[kind="secondary"] {
    background: #FFFFFF !important;
    color: #17243D !important;
    border: 1px solid #DCE7E0 !important;
}
[data-testid="stMain"] button[kind="secondary"] p {
    color: #17243D !important;
}
[data-testid="stMain"] button[kind="secondary"]:hover {
    background: #D1EBD6 !important;
    border-color: #17243D !important;
}

/* DISABLED BUTTONS */
button:disabled {
    opacity: 0.45 !important;
    cursor: not-allowed !important;
}

/* FORM INPUTS */
input, textarea {
    background: #FFFFFF !important;
    color: #17243D !important;
}
[data-baseweb="input"],
[data-baseweb="textarea"] {
    background: #FFFFFF !important;
    border-color: #DCE7E0 !important;
    border-radius: 8px !important;
}
[data-baseweb="input"]:focus-within,
[data-baseweb="textarea"]:focus-within {
    border-color: #23865B !important;
}
input::placeholder,
textarea::placeholder {
    color: #64748B !important;
}

/* DROPDOWN MENU */
[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #17243D !important;
    border-color: #DCE7E0 !important;
    border-radius: 8px !important;
}
[data-baseweb="select"] span {
    color: #17243D !important;
}
[data-baseweb="menu"] {
    background: #FFFFFF !important;
}
[role="option"] {
    background: #FFFFFF !important;
    color: #17243D !important;
}
[role="option"]:hover {
    background: #E8F5E9 !important;
}

/* FILE UPLOAD AREA */
[data-testid="stFileUploaderDropzone"] {
    background: #FFFFFF !important;
    border: 1px dashed #8FA99A !important;
    border-radius: 12px !important;
}
[data-testid="stFileUploaderDropzone"] p,
[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] small {
    color: #374151 !important;
}
[data-testid="stFileUploaderDropzone"] button {
    background: #17243D !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    border: none !important;
}
[data-testid="stFileUploaderDropzone"] button p {
    color: #FFFFFF !important;
}ok

/* INFORMATION AND ALERT BOXES */
[data-testid="stAlert"] {
    border-radius: 10px !important;
}
[data-testid="stAlertContainer"] {
    border-radius: 10px !important;
}

/* INFORMATION MESSAGE */
[data-testid="stAlert"] [data-baseweb="notification"][kind="info"] {
    background: #D1EBD6 !important;
}
[data-testid="stMain"] [data-baseweb="notification"][kind="info"] p {
    color: #17243D !important;
}

/* SUCCESS MESSAGE */
[data-testid="stAlert"] [data-baseweb="notification"][kind="positive"] {
    background: #D1EBD6 !important;
}
[data-testid="stMain"] [data-baseweb="notification"][kind="positive"] p {
    color: #166534 !important;
}

/* WARNING MESSAGE */
[data-testid="stAlert"] [data-baseweb="notification"][kind="warning"] {
    background: #FFF4DC !important;
}
[data-testid="stMain"] [data-baseweb="notification"][kind="warning"] p {
    color: #854D0E !important;
}

/* ERROR MESSAGE */
[data-testid="stAlert"] [data-baseweb="notification"][kind="negative"] {
    background: #FDEBEC !important;
}
[data-testid="stMain"] [data-baseweb="notification"][kind="negative"] p {
    color: #991B1B !important;
}

/* EXPANDABLE SECTIONS */
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE7E0 !important;
    border-radius: 12px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #17243D !important;
}

/* FORMS */
[data-testid="stForm"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE7E0 !important;
    border-radius: 14px !important;
}

/* DOWNLOAD BUTTON */
[data-testid="stDownloadButton"] button {
    background: #17243D !important;
    color: #FFFFFF !important;
    border-radius: 9px !important;
    border: none !important;
}
[data-testid="stDownloadButton"] button p {
    color: #FFFFFF !important;
}

/* DATA TABLES */
[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE7E0;
    border-radius: 10px;
    overflow: hidden;
}

/* CAPTIONS */
[data-testid="stCaptionContainer"] p {
    color: #64748B !important;
}

/* DIVIDERS */
hr {
    border-color: #DCE7E0 !important;
}

/* LINKS */
a {
    color: #23865B;
}

</style>
""", unsafe_allow_html=True)


# -------------------------- Demo data --------------------------------
SCENARIOS = {
    "High-confidence match": {
        "invoice_id": "INV-1045", "vendor": "ABC Technologies Pvt. Ltd.",
        "invoice_date": "28 Dec 2026", "due_date": "12 Jan 2027",
        "invoice_amount": 25000.00, "po_amount": 25000.00,
        "tax": 4500.00, "currency": "INR", "confidence": "High",
        "confidence_note": "Key fields are readable and the invoice total matches the purchase order.",
        "issue": "No discrepancy detected", "status": "Ready for approval",
        "source": "Sample invoice record · Demo data"
    },
    "Amount mismatch": {
        "invoice_id": "INV-1046", "vendor": "ABC Technologies Pvt. Ltd.",
        "invoice_date": "29 Dec 2026", "due_date": "13 Jan 2027",
        "invoice_amount": 48500.00, "po_amount": 45000.00,
        "tax": 7350.00, "currency": "INR", "confidence": "High",
        "confidence_note": "The invoice fields are readable, but the invoice and purchase order totals differ.",
        "issue": "Invoice is ₹3,500 higher than the purchase order.", "status": "Review required",
        "source": "Sample invoice record · Demo data"
    },
    "Unclear scan / low confidence": {
        "invoice_id": "INV-1047", "vendor": "Northstar Office Supplies",
        "invoice_date": "30 Dec 2026", "due_date": "14 Jan 2027",
        "invoice_amount": 18600.00, "po_amount": 18600.00,
        "tax": 2827.12, "currency": "INR", "confidence": "Low",
        "confidence_note": "The total field is partially obscured in the sample scan. The displayed amount is a provisional extraction.",
        "issue": "The invoice total needs manual verification.", "status": "Review required",
        "source": "Sample invoice record · Demo data"
    },
}

def money(value):
    return f"₹{float(value):,.2f}"

def extract_pdf_text(file_bytes):
    """Extract selectable text from a PDF."""
    try:
        reader = PdfReader(BytesIO(file_bytes))

        if reader.is_encrypted:
            return "", "This PDF is encrypted. Please use an unlocked PDF."

        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")

        text = "\n".join(pages).strip()

        if not text:
            return "", "No selectable text found. This may be a scanned PDF and needs OCR."

        return text, None

    except Exception as e:
        return "", f"Could not read this PDF: {e}"


def parse_invoice_fields(text):
    fields = {
        "invoice_id": "Not detected",
        "vendor": "Not confidently detected",
        "invoice_date": "Not detected",
        "due_date": "Not detected",
        "invoice_amount": 0.0,
        "tax": 0.0,
    }

    # Invoice number
    match = re.search(
        r"invoice\s*(?:number|no\.?|#|id)\s*[:#\-]?\s*([A-Z0-9][A-Z0-9/_\-]+)",
        text,
        re.IGNORECASE
    )
    if match:
        fields["invoice_id"] = match.group(1).strip()

    # Dates
    date_pattern = r"\b(?:\d{1,2}[-/ ](?:\d{1,2}|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[-/ , ]\d{2,4}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})\b"

    match = re.search(r"invoice\s*date\s*[:\-]?\s*(" + date_pattern + ")", text, re.IGNORECASE)
    if match:
        fields["invoice_date"] = match.group(1).strip()

    match = re.search(r"due\s*date\s*[:\-]?\s*(" + date_pattern + ")", text, re.IGNORECASE)
    if match:
        fields["due_date"] = match.group(1).strip()

    # Amount detection: try specific total labels first
    amount_labels = [
        r"grand\s*total",
        r"invoice\s*total",
        r"total\s*amount",
        r"amount\s*due",
        r"balance\s*due",
        r"total",
    ]

    for label in amount_labels:
        match = re.search(
            label + r"\s*[:\-]?\s*(?:INR|Rs\.?|₹)?\s*([\d,]+(?:\.\d{1,2})?)",
            text,
            re.IGNORECASE
        )
        if match:
            fields["invoice_amount"] = float(match.group(1).replace(",", ""))
            break

    # Tax amount
    match = re.search(
        r"(?:GST|tax|IGST|CGST|SGST)\s*(?:amount)?\s*[:\-]?\s*(?:INR|Rs\.?|₹)?\s*([\d,]+(?:\.\d{1,2})?)",
        text,
        re.IGNORECASE
    )
    if match:
        fields["tax"] = float(match.group(1).replace(",", ""))

    # Basic vendor guess: first suitable non-empty line
    for line in text.splitlines():
        candidate = line.strip()
        if (
            candidate
            and len(candidate) > 3
            and not re.search(r"invoice|bill to|ship to|date| GST |total", candidate, re.IGNORECASE)
            and not re.fullmatch(r"[\d\s.,₹/-]+", candidate)
        ):
            fields["vendor"] = candidate[:100]
            break

    return fields

def init_state():
    defaults = {
        "page": "Overview",
        "invoices": {},
        "audit": [],
        "active_invoice": None,
        "upload_name": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def add_audit(invoice_id, action, detail):
    st.session_state.audit.insert(0, {
        "Time": datetime.now().strftime("%d %b %Y, %I:%M:%S %p"),
        "Invoice": invoice_id,
        "Action": action,
        "Detail": detail,
        "Actor": "Demo reviewer",
    })

def make_record(name, data):
    record = data.copy()
    record.update({
        "scenario": name,
        "reviewed": False,
        "approved": False,
        "rejected": False,
        "corrected": False,
        "correction_note": "",
        "file_name": st.session_state.get("upload_name") or "Built-in sample",
    })
    return record

def get_record(key):
    return st.session_state.invoices.get(key)

init_state()

# --------------------------- Sidebar ---------------------------------
with st.sidebar:
    st.markdown("## 🛡️ InvoiceHandler")
    st.caption("AI INVOICE REVIEW COPILOT")
    st.markdown("---")
    pages = ["Overview", "Review an invoice", "Audit history", "About this prototype"]
    for p in pages:
        if st.button(("●  " if st.session_state.page == p else "○  ") + p,
                     key="nav_" + p, use_container_width=True):
            st.session_state.page = p
            st.rerun()
    st.markdown("---")
    st.markdown("**WORKSPACE**")
    st.caption("Demo Finance Team")
    st.caption("Prototype environment")
    st.markdown("---")
    st.caption("Human approval remains in control.")
    st.caption("Version 1.0 · Demonstration")

# -------------------------- Header -----------------------------------
st.markdown("""
<div class="hero">
  <div class="eyebrow">FINANCE OPERATIONS WORKSPACE</div>
  <h1>Invoice review, with clarity.</h1>
  <p>Review extracted details, understand exceptions and keep every decision traceable.</p>
</div>
""", unsafe_allow_html=True)

# -------------------------- Overview ---------------------------------
if st.session_state.page == "Overview":
    records = list(st.session_state.invoices.values())
    total = len(records)
    pending = sum(1 for r in records if not r["approved"] and not r["rejected"])
    approved = sum(1 for r in records if r["approved"])
    flagged = sum(1 for r in records if r["status"] == "Review required" and not r["approved"])

    c1,c2,c3,c4 = st.columns(4)
    for col, label, val, note in [
        (c1,"Invoices in workspace",total,"Includes demo and uploaded sessions"),
        (c2,"Pending review",pending,"Awaiting a reviewer decision"),
        (c3,"Approved",approved,"Human-approved records"),
        (c4,"Flagged for review",flagged,"Uncertainty or discrepancy detected"),
    ]:
        with col:
            st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{val}</div><div class="metric-note">{note}</div></div>', unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.35, 1])
    with left:
        st.markdown("### Recent invoice activity")
        if records:
            rows = []
            for r in records:
                state = "Approved" if r["approved"] else "Rejected" if r["rejected"] else r["status"]
                rows.append({"Invoice":r["invoice_id"],"Vendor":r["vendor"],"Amount":money(r["invoice_amount"]),"Review status":state})
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        else:
            st.markdown("""
            <div style="
                background-color: #D1EBD6;
                color: #17243D;
                padding: 18px 20px;
                border: 1px solid #B8D8BF;
                border-radius: 12px;
                font-size: 14px;
                line-height: 1.6;
            ">
                Your workspace is empty. Start with a sample
                invoice or upload a document in
                <strong>Review an invoice.</strong>
            </div>
            """, unsafe_allow_html=True)
            
    with right:
        st.markdown("### Quick start")
        st.markdown("""
        <div class="panel">
          <b>1. Choose an invoice</b><br><span class="small-muted">Start with a clean match or a flagged case.</span><br><br>
          <b>2. Review the evidence</b><br><span class="small-muted">Compare extracted details with the purchase order.</span><br><br>
          <b>3. Make the decision</b><br><span class="small-muted">Correct, approve or reject. Every action is logged.</span>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start invoice review →", type="primary", use_container_width=True):
            st.session_state.page = "Review an invoice"
            st.rerun()

    st.markdown("### How InvoiceHandler approaches trust")
    a,b,c = st.columns(3)
    with a:
        st.markdown('<div class="panel"><h4>01 · Evidence</h4><p class="small-muted">Show the extracted values and what they are being compared against.</p></div>',unsafe_allow_html=True)
    with b:
        st.markdown('<div class="panel"><h4>02 · Uncertainty</h4><p class="small-muted">Flag unclear fields and conflicting values instead of hiding uncertainty.</p></div>',unsafe_allow_html=True)
    with c:
        st.markdown('<div class="panel"><h4>03 · Human control</h4><p class="small-muted">Keep approval decisions with the reviewer and record the outcome.</p></div>',unsafe_allow_html=True)

# ------------------------ Review workflow ----------------------------
elif st.session_state.page == "Review an invoice":
    st.markdown("### Start a review")
    st.caption("Use a built-in scenario to explore the workflow, or upload a document to attach it to a demo review.")
    col1, col2 = st.columns([1,1])
    with col1:
        scenario = st.selectbox("Choose a demonstration case", list(SCENARIOS.keys()))
        if st.button("Load selected scenario", type="primary", use_container_width=True):
            key = SCENARIOS[scenario]["invoice_id"]
            if key not in st.session_state.invoices:
                st.session_state.invoices[key] = make_record(scenario, SCENARIOS[scenario])
                add_audit(key, "Scenario loaded", f"Loaded '{scenario}' demonstration record.")
            st.session_state.active_invoice = key
            st.session_state.upload_name = None
            st.rerun()

    with col2:
        uploaded = st.file_uploader(
            "Upload an invoice PDF",
            type=["pdf"],
            key="invoice_upload"
        )

    if uploaded is not None:
        file_bytes = uploaded.getvalue()
        st.session_state.upload_name = uploaded.name

        # Avoid processing the same upload repeatedly
        import hashlib
        fingerprint = hashlib.sha256(file_bytes).hexdigest()

        if st.session_state.get("processed_upload") != fingerprint:
            extracted_text, error = extract_pdf_text(file_bytes)

            if error:
                st.error(error)
            else:
                fields = parse_invoice_fields(extracted_text)

                invoice_id = fields["invoice_id"]
                if invoice_id == "Not detected":
                    invoice_id = "UPLOAD-" + fingerprint[:8].upper()

                key = invoice_id
                if key in st.session_state.invoices:
                    key = invoice_id + "-" + fingerprint[:5].upper()

                record_data = {
                    "invoice_id": invoice_id,
                    "vendor": fields["vendor"],
                    "invoice_date": fields["invoice_date"],
                    "due_date": fields["due_date"],
                    "invoice_amount": fields["invoice_amount"],
                    "po_amount": 0.0,
                    "tax": fields["tax"],
                    "currency": "INR",
                    "confidence": "Low",
                    "confidence_note": (
                        "Text was extracted from the uploaded PDF using pypdf. "
                        "Field identification uses basic pattern matching and "
                        "must be verified by a human reviewer."
                    ),
                    "issue": "Purchase order total and extracted fields need verification.",
                    "status": "Review required",
                    "source": "Uploaded PDF · Text extraction + rule-based field detection",
                }

                record = make_record("Uploaded PDF", record_data)
                record["source_text"] = extracted_text
                record["extraction_method"] = "pypdf text extraction + rule-based parsing"

                st.session_state.invoices[key] = record
                st.session_state.active_invoice = key
                st.session_state.processed_upload = fingerprint

                add_audit(
                    invoice_id,
                    "PDF uploaded and text extracted",
                    "PDF text extracted. Fields require human verification."
                )

                st.success("PDF text extracted. Please verify the detected fields below.")
                st.rerun()

        else:
            st.success("This PDF has already been processed in this session.")


    st.markdown("---")
    active = st.session_state.active_invoice
    if active and active in st.session_state.invoices:
        r = st.session_state.invoices[active]
        st.markdown(f"### Review: {r['invoice_id']}")
        if r.get("source_text"):
            with st.expander("View original extracted PDF text"):
                st.text(r["source_text"])
        st.caption(
            "Text extracted from the uploaded PDF. "
            "Verify all detected values against the original document."
        )
        status = "Approved" if r["approved"] else "Rejected" if r["rejected"] else r["status"]
        if status == "Approved":
            st.success("Approved by human reviewer")
        elif status == "Rejected":
            st.error("Rejected by human reviewer")
        elif r["status"] == "Review required":
            st.warning("Review required — do not approve until the issue is resolved.")
        else:
            st.info("Ready for human review.")

        x1,x2,x3 = st.columns(3)
        x1.metric("Vendor", r["vendor"])
        x2.metric("Invoice amount", money(r["invoice_amount"]))
        x3.metric("Purchase order", money(r["po_amount"]))

        left,right = st.columns([1.15,1])
        with left:
            st.markdown("#### Extracted invoice details")
            with st.form("edit_invoice_form"):
                vendor = st.text_input("Vendor name", value=r["vendor"])
                inv_id = st.text_input("Invoice number", value=r["invoice_id"])
                inv_date = st.text_input("Invoice date", value=r["invoice_date"])
                due_date = st.text_input("Due date", value=r["due_date"])
                amount = st.number_input("Invoice total (₹)", min_value=0.0, value=float(r["invoice_amount"]), step=100.0)
                tax = st.number_input("Tax amount (₹)", min_value=0.0, value=float(r["tax"]), step=100.0)
                po_amount = st.number_input("Purchase order total (₹)", min_value=0.0, value=float(r["po_amount"]), step=100.0)
                correction_note = st.text_input("Correction note (required if changing values)", value=r.get("correction_note",""))
                save = st.form_submit_button("Save reviewed details", use_container_width=True)
                if save:
                    changed = (vendor != r["vendor"] or inv_id != r["invoice_id"] or amount != float(r["invoice_amount"]) or po_amount != float(r["po_amount"]) or tax != float(r["tax"]))
                    if changed and not correction_note.strip():
                        st.error("Please add a short correction note so the audit trail explains the change.")
                    else:
                        before = f"Vendor {r['vendor']}; invoice total {money(r['invoice_amount'])}; PO total {money(r['po_amount'])}"
                        r.update({"vendor":vendor,"invoice_id":inv_id,"invoice_date":inv_date,"due_date":due_date,
                                  "invoice_amount":amount,"tax":tax,"po_amount":po_amount,
                                  "correction_note":correction_note})
                        mismatch = abs(float(amount)-float(po_amount)) > 0.01
                        if r["confidence"] == "Low":
                            r["status"] = "Review required"
                        else:
                            r["status"] = "Review required" if mismatch else "Ready for approval"
                        if changed:
                            r["corrected"] = True
                            after = f"Vendor {vendor}; invoice total {money(amount)}; PO total {money(po_amount)}"
                            add_audit(r["invoice_id"], "Details corrected", f"{correction_note}. Before: {before}. After: {after}.")
                        else:
                            add_audit(r["invoice_id"], "Review saved", "Reviewer saved the displayed details.")
                        st.success("Review details saved.")
                        st.rerun()
        with right:
            st.markdown("#### AI review explanation")
            if r["confidence"] == "High":
                st.markdown('<span class="pill pill-green">HIGH CONFIDENCE</span>', unsafe_allow_html=True)
            else:
                st.markdown('<span class="pill pill-amber">LOW CONFIDENCE · CHECK REQUIRED</span>', unsafe_allow_html=True)
            st.write(r["confidence_note"])
            st.markdown("#### Evidence comparison")
            st.write(f"**Invoice total:** {money(r['invoice_amount'])}")
            st.write(f"**Purchase order total:** {money(r['po_amount'])}")
            difference = float(r["invoice_amount"]) - float(r["po_amount"])
            if abs(difference) > 0.01:
                st.error(f"Mismatch: {money(abs(difference))} {'above' if difference > 0 else 'below'} the purchase order.")
            elif r["confidence"] == "Low":
                st.warning("The values match, but the source scan is unclear. Verify the original document.")
            else:
                st.success("The invoice and purchase order totals match.")
            st.caption("Evidence shown here is seeded demonstration data, not a live AI citation or OCR result.")
            st.markdown("#### Decision")
            unresolved = abs(difference) > 0.01 or r["confidence"] == "Low"
            if unresolved:
                st.warning("Approval is blocked until the discrepancy or uncertainty is resolved.")
            if st.button("Mark uncertainty / discrepancy resolved", disabled=not unresolved or not r.get("corrected",False), use_container_width=True):
                r["confidence"] = "High"
                r["confidence_note"] = "Reviewer confirmed the corrected details against the source document."
                r["status"] = "Ready for approval" if abs(float(r["invoice_amount"])-float(r["po_amount"])) <= 0.01 else "Review required"
                add_audit(r["invoice_id"], "Review issue resolved", "Reviewer confirmed the corrected information against the source document.")
                st.rerun()
            if r["status"] == "Ready for approval" and not r["approved"] and not r["rejected"]:
                confirm = st.checkbox("I have checked the source document and supporting records.", key="confirm_"+active)
                if st.button("Approve invoice", type="primary", disabled=not confirm, use_container_width=True):
                    r["approved"] = True
                    r["reviewed"] = True
                    add_audit(r["invoice_id"], "Invoice approved", "Human reviewer approved after checking the source document.")
                    st.success("Invoice approved and audit history updated.")
                    st.rerun()
            if not r["approved"] and not r["rejected"]:
                with st.popover("Reject invoice", use_container_width=True):
                    reason = st.text_area("Reason for rejection", key="reject_reason")
                    if st.button("Confirm rejection", disabled=not reason.strip()):
                        r["rejected"] = True
                        r["reviewed"] = True
                        add_audit(r["invoice_id"], "Invoice rejected", reason)
                        st.rerun()
            if r["approved"] or r["rejected"]:
                st.info("This record has a final decision in this demo session.")
    else:
        st.info("No invoice selected yet. Load one of the demonstration cases above to begin.")

# -------------------------- Audit history ----------------------------
elif st.session_state.page == "Audit history":
    st.markdown("### Audit history")
    st.caption("A chronological record of reviewer actions during this browser session.")
    if st.session_state.audit:
        audit_df = pd.DataFrame(st.session_state.audit)
        st.dataframe(audit_df, use_container_width=True, hide_index=True)
        csv = audit_df.to_csv(index=False).encode("utf-8")
        st.download_button("Download audit log (CSV)", data=csv, file_name="invoicehandler_audit_log.csv", mime="text/csv")
    else:
        st.info("No actions recorded yet. Load a sample invoice and make a correction or decision to populate the audit log.")

# ------------------------------ About --------------------------------

elif st.session_state.page == "About this prototype":

    st.markdown("""
    ### About this prototype

    **InvoiceHandler** is an AI-assisted invoice review product concept designed for SMB finance and operations teams. It helps reviewers identify discrepancies, verify invoice details and make traceable decisions.

    #### What works in this prototype

    - Three selectable invoice-review scenarios.
    - PDF text extraction from uploaded text-based invoices.
    - Rule-based identification of invoice fields.
    - Editable invoice and purchase-order fields.
    - Invoice and purchase-order mismatch detection.
    - Review blocking for unresolved mismatches and low-confidence records.
    - Human approval and rejection.
    - Session-level audit history and CSV export.
    - Access to extracted PDF text for manual verification.

    #### What is simulated

    - AI-generated confidence assessments.
    - AI-based reasoning and explanations.
    - Sample purchase-order records and supporting evidence.

    #### Current limitations

    - Scanned and image-based invoices require OCR, which is not currently implemented.
    - Extracted fields may require manual correction.
    - No live accounting or purchase-order system integrations.
    - No persistent database storage or multi-user access.

    #### What this is not

    InvoiceHandler is a functional prototype, not production-ready financial software. It does not execute payments, connect to accounting systems or guarantee invoice validity. Final decisions remain with the human reviewer.

    All built-in sample records are fictional.
    """)

    st.warning(
        "Never upload confidential financial documents to this public demo. "
        "Please use fictional or redacted invoices when testing."
    )


st.markdown("---")
st.caption("InvoiceHandler · Product prototype · All sample invoice records are fictional.")
