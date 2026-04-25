"""Generate the 5 PDFs (discharge summary, bill, policy, ID, prescription) for each case."""
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(__file__))

from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)

from common import (
    make_styles, build_pdf, kv_table, data_table, hospital_letterhead,
    insurer_letterhead, fmt_inr, small_spacer
)
from case_data import CASES


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


# ---------------- Discharge Summary ---------------- #
def make_discharge_summary(case_key, case, out_path):
    s = make_styles()
    story = []

    h = case["hospital"]
    story += hospital_letterhead(h["name"], h["address"], h["phone"], h["email"])
    story.append(Paragraph(f"Hospital Reg. No: {h['registration_no']} &nbsp;&nbsp;|&nbsp;&nbsp; Rohini ID: {h['rohini_id']}", s["Small"]))
    story.append(small_spacer(8))
    story.append(Paragraph("DISCHARGE SUMMARY", s["H2"]))

    p = case["patient"]; a = case["admission"]; pol = case["policy"]
    story.append(kv_table([
        ["Patient Name", p["name"]],
        ["Age / Gender", f"{p['age']} years / {p['gender']}"],
        ["MRN", p["mrn"]],
        ["UHID", p["uhid"]],
        ["DOB / Blood Group", f"{p['dob']} / {p['blood_group']}"],
        ["Address", p["address_full"]],
        ["Contact", p["phone"]],
        ["Insurer / Policy No.", f"{pol['insurer_short']} / {pol['policy_number']}"],
        ["TPA / TPA Ref", f"{pol['tpa_name']} / {pol['tpa_id']}"],
        ["Admission Date / Time", f"{a['admission_date']}  {a['admission_time']}"],
        ["Discharge Date / Time", f"{a['discharge_date']}  {a['discharge_time']}"],
        ["Room Category", a["room_category"]],
        ["Room No.", a["room_number"]],
        ["Admission Type", a["admission_type"]],
        ["Treating Consultant", a["consultant"]],
    ]))
    story.append(small_spacer(8))

    cl = case["clinical"]
    story.append(Paragraph("Chief Complaint", s["H3"]))
    story.append(Paragraph(cl["chief_complaint"], s["Body"]))

    story.append(Paragraph("History", s["H3"]))
    story.append(Paragraph(cl["history"], s["Body"]))

    story.append(Paragraph("Examination on Admission", s["H3"]))
    story.append(Paragraph(cl["examination"], s["Body"]))

    story.append(Paragraph("Investigations", s["H3"]))
    inv_rows = [[Paragraph(f"<b>{n}</b>", s["Small"]), Paragraph(v, s["Small"])] for n, v in cl["investigations"]]
    inv_t = Table(inv_rows, colWidths=[45*mm, 120*mm])
    inv_t.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Helvetica", 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("BOX", (0, 0), (-1, -1), 0.4, colors.grey),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
    ]))
    story.append(inv_t)
    story.append(small_spacer(6))

    story.append(Paragraph("Diagnosis", s["H3"]))
    diag_html = f"<b>Primary:</b> {cl['diagnosis_primary']} (ICD-10: {cl['icd10_primary']})"
    if cl.get("diagnosis_secondary"):
        sec = "<br/><b>Secondary:</b><br/>" + "<br/>".join(
            f"&nbsp;&nbsp;- {d} (ICD-10: {code})" for d, code in cl["diagnosis_secondary"]
        )
        diag_html += sec
    story.append(Paragraph(diag_html, s["Body"]))

    story.append(Paragraph("Procedure Performed", s["H3"]))
    story.append(Paragraph(f"{cl['procedure_primary']} (PPN Code: {cl['ppn_code']})", s["Body"]))

    story.append(Paragraph("Operative / Procedural Notes", s["H3"]))
    story.append(Paragraph(cl["operative_notes"], s["Body"]))

    story.append(Paragraph("Post-operative Course", s["H3"]))
    story.append(Paragraph(cl["post_op"], s["Body"]))

    if cl.get("histopathology"):
        story.append(Paragraph("Histopathology", s["H3"]))
        story.append(Paragraph(cl["histopathology"], s["Body"]))

    story.append(Paragraph("Condition at Discharge", s["H3"]))
    story.append(Paragraph(cl["condition_at_discharge"], s["Body"]))

    story.append(Paragraph("Medications at Discharge", s["H3"]))
    med_rows = [[m[0], m[1], m[2], m[3]] for m in cl["medications_at_discharge"]]
    story.append(data_table(
        ["Drug / Strength", "Dose", "Frequency", "Duration"],
        med_rows,
        col_widths=[75*mm, 22*mm, 38*mm, 30*mm],
    ))
    story.append(small_spacer(6))

    story.append(Paragraph("Follow-up Plan", s["H3"]))
    story.append(Paragraph(cl["follow_up"], s["Body"]))

    story.append(small_spacer(10))
    sig_rows = [
        ["Treating Consultant Signature", "Hospital Stamp"],
        [a["consultant"].split(",")[0], h["name"] + " - " + h["branch"]],
    ]
    sig_t = Table(sig_rows, colWidths=[85*mm, 85*mm], rowHeights=[18*mm, 8*mm])
    sig_t.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.4, colors.grey),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ("FONT", (0, 0), (-1, -1), "Helvetica", 8),
        ("VALIGN", (0, 0), (-1, 0), "BOTTOM"),
        ("VALIGN", (0, 1), (-1, 1), "TOP"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    story.append(sig_t)

    build_pdf(out_path, story, title=f"Discharge Summary - {p['name']}")


# ---------------- Itemized Bill ---------------- #
def make_itemized_bill(case_key, case, out_path):
    s = make_styles()
    story = []

    h = case["hospital"]
    story += hospital_letterhead(h["name"], h["address"], h["phone"], h["email"])
    story.append(Paragraph(f"GSTIN: 29AAACM2434E1ZP &nbsp;&nbsp;|&nbsp;&nbsp; Rohini ID: {h['rohini_id']}", s["Small"]))
    story.append(small_spacer(6))
    story.append(Paragraph("FINAL ITEMIZED HOSPITAL BILL", s["H2"]))

    p = case["patient"]; a = case["admission"]; pol = case["policy"]; b = case["bill"]
    story.append(kv_table([
        ["Bill No.", b["bill_number"]],
        ["Bill Date", b["bill_date"]],
        ["Patient Name", p["name"]],
        ["MRN / UHID", f"{p['mrn']}  /  {p['uhid']}"],
        ["Age / Gender", f"{p['age']} / {p['gender']}"],
        ["Admission - Discharge", f"{a['admission_date']} to {a['discharge_date']} ({a['room_category']})"],
        ["Insurer / Policy No.", f"{pol['insurer_short']} / {pol['policy_number']}"],
        ["TPA / TPA Ref", f"{pol['tpa_name']} / {pol['tpa_id']}"],
        ["Treatment", case["clinical"]["procedure_primary"]],
    ], col_widths=[50*mm, 120*mm]))
    story.append(small_spacer(8))

    rows = []
    sn = 1
    total = 0
    for cat, desc, qty, rate, amt, dt in b["line_items"]:
        rows.append([
            str(sn), cat, Paragraph(desc, s["Small"]),
            str(qty), fmt_inr(rate), fmt_inr(amt), dt,
        ])
        total += amt
        sn += 1

    bill_t = data_table(
        ["#", "Category", "Description", "Qty", "Rate", "Amount (INR)", "Date"],
        rows,
        col_widths=[8*mm, 22*mm, 70*mm, 10*mm, 22*mm, 24*mm, 18*mm],
        align_right_cols=(3, 4, 5),
    )
    story.append(bill_t)
    story.append(small_spacer(6))

    summary = [
        ["Gross Total", fmt_inr(total)],
        ["Discount", fmt_inr(0)],
        ["GST (where applicable)", "Included"],
        ["Net Payable Amount", fmt_inr(total)],
    ]
    sum_t = Table(summary, colWidths=[120*mm, 50*mm])
    sum_t.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Helvetica", 9.5),
        ("FONT", (0, -1), (-1, -1), "Helvetica-Bold", 10.5),
        ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#0f4c5c")),
        ("TEXTCOLOR", (0, -1), (-1, -1), colors.white),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("BOX", (0, 0), (-1, -1), 0.4, colors.grey),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(sum_t)
    story.append(small_spacer(8))

    story.append(Paragraph(
        f"Amount in words: <b>Indian Rupees {_inr_in_words(total)} Only</b>",
        s["Body"],
    ))
    story.append(small_spacer(8))
    story.append(Paragraph(
        "This bill is generated for cashless / reimbursement claim submission. "
        "Original bill, payment receipts and KYC will be furnished to the TPA / insurer "
        "as required. Please retain this document for your records.",
        s["Small"],
    ))
    story.append(small_spacer(15))
    story.append(Paragraph("Authorised Signatory - Billing Department", s["Small"]))
    story.append(Paragraph(f"For {h['name']}, {h['branch']}", s["Small"]))

    build_pdf(out_path, story, title=f"Itemized Bill - {p['name']}")


def _inr_in_words(amount):
    # Lightweight Indian numeric -> words for bills (approximate, used only in display)
    units = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
    teens = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen",
             "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty",
            "Sixty", "Seventy", "Eighty", "Ninety"]

    def two_digit(n):
        if n < 10: return units[n]
        if n < 20: return teens[n - 10]
        return (tens[n // 10] + (" " + units[n % 10] if n % 10 else "")).strip()

    def three_digit(n):
        h = n // 100
        r = n % 100
        out = []
        if h: out.append(units[h] + " Hundred")
        if r: out.append(two_digit(r))
        return " ".join(out) if out else "Zero"

    rupees = int(amount)
    paise = int(round((amount - rupees) * 100))

    crore = rupees // 10000000
    rupees %= 10000000
    lakh = rupees // 100000
    rupees %= 100000
    thousand = rupees // 1000
    rupees %= 1000
    hundred = rupees

    parts = []
    if crore: parts.append(two_digit(crore) + " Crore")
    if lakh: parts.append(two_digit(lakh) + " Lakh")
    if thousand: parts.append(two_digit(thousand) + " Thousand")
    if hundred: parts.append(three_digit(hundred))
    if not parts: parts = ["Zero"]
    out = " ".join(parts)
    if paise:
        out += f" and {two_digit(paise)} Paise"
    return out


# ---------------- Policy Document ---------------- #
def make_policy_document(case_key, case, out_path):
    """Patient-specific policy schedule / certificate (NOT the full insurer policy wording).
    The full wording lives in policy-library/. This is the cover-style schedule for the patient."""
    s = make_styles()
    story = []
    pol = case["policy"]
    p = case["patient"]

    story += insurer_letterhead(pol["insurer_name"], "Health Insurance - Policy Schedule", "INS-" + pol["policy_number"][:6])
    story.append(small_spacer(6))
    story.append(Paragraph("POLICY SCHEDULE / CERTIFICATE OF INSURANCE", s["H2"]))
    story.append(Paragraph(f"Plan: {pol['plan_name']}", s["Body"]))

    story.append(small_spacer(6))
    story.append(Paragraph("1. Policy Identification", s["H3"]))
    story.append(kv_table([
        ["Policy Number", pol["policy_number"]],
        ["Plan Name / Variant", pol["plan_name"]],
        ["Policy Type", pol["policy_type"]],
        ["Policy Period", f"{pol['policy_start']} to {pol['policy_end']}"],
        ["Sum Insured (Base, INR)", f"Rs. {pol['sum_insured_inr']:,}"],
        ["TPA", pol["tpa_name"]],
        ["TPA Member ID", pol["tpa_id"]],
    ]))

    story.append(small_spacer(6))
    story.append(Paragraph("2. Policyholder & Insured Persons", s["H3"]))
    story.append(kv_table([
        ["Policy Holder", pol["policy_holder"]],
        ["Primary Insured", p["name"]],
        ["Date of Birth", p["dob"]],
        ["Address", p["address_full"]],
        ["Contact", p["phone"]],
        ["KYC ID Type", p["id_proof_type"]],
        ["KYC ID Number", p["id_proof_number"]],
    ]))

    story.append(small_spacer(6))
    story.append(Paragraph("3. Key Coverage Features (Summary - subject to full policy wording)", s["H3"]))

    # Coverage table by plan
    coverage = _coverage_table_for(pol["insurer_short"], pol["plan_name"], pol["sum_insured_inr"])
    story.append(data_table(
        ["Benefit", "Coverage / Limit"],
        coverage,
        col_widths=[80*mm, 90*mm],
    ))

    story.append(small_spacer(8))
    story.append(Paragraph("4. Waiting Periods (extract)", s["H3"]))
    waits = [
        ["Initial waiting period (any illness except accident)", "30 days from policy inception"],
        ["Pre-existing diseases (declared & accepted)", "36 months of continuous coverage"],
        ["Specified diseases / surgeries (incl. cataract, hernia, joint replacement, etc.)", "24 months of continuous coverage"],
        ["Maternity benefit (where opted)", "24 months of continuous coverage"],
        ["New-born baby cover (where opted)", "From day 1 if maternity claim is admissible"],
    ]
    story.append(data_table(["Waiting Period", "Duration"], waits, col_widths=[110*mm, 60*mm]))

    if pol.get("note"):
        story.append(small_spacer(8))
        story.append(Paragraph("5. Underwriting Notes Specific to this Policy", s["H3"]))
        story.append(Paragraph(pol["note"], s["Body"]))

    story.append(small_spacer(10))
    story.append(Paragraph(
        "This is a Policy Schedule / Certificate of Insurance issued under the master policy "
        f"<b>{pol['plan_name']}</b> by {pol['insurer_name']}. The detailed terms, conditions, exclusions and "
        "claim procedure are governed by the master policy wording, a copy of which has been "
        "made available to the policyholder and is available on the insurer's website. "
        "In case of any conflict between this schedule and the master wording, the master wording "
        "shall prevail.",
        s["Small"],
    ))

    story.append(small_spacer(12))
    sig = Table([
        ["For " + pol["insurer_name"], "Date of Issue: " + pol["policy_start"]],
        ["Authorised Signatory", "Place: " + p["address_city"]],
    ], colWidths=[90*mm, 80*mm])
    sig.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Helvetica", 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEABOVE", (0, 1), (-1, 1), 0.4, colors.grey),
    ]))
    story.append(sig)

    build_pdf(out_path, story, title=f"Policy Schedule - {p['name']}")


def _coverage_table_for(insurer_short, plan_name, sum_insured):
    """Plan-specific summary numbers (must match the policy library wordings)."""
    si = sum_insured
    if "Star Health" in insurer_short:
        return [
            ["Base Sum Insured", f"Rs. {si:,}"],
            ["Room Rent (per day)", "Single Private A/C Room - actual, no upper cap"],
            ["ICU charges (per day)", "Actual, no upper cap"],
            ["Pre-hospitalisation", "60 days"],
            ["Post-hospitalisation", "90 days"],
            ["Day-care procedures", "Covered as per IRDAI list of 540+ procedures"],
            ["Co-payment", "Nil for insured below 60 years"],
            ["Restoration of Sum Insured", "Once per policy year (auto)"],
            ["Health check-up", "Annual, up to Rs. 5,000"],
            ["Domiciliary hospitalisation", "Up to 10% of SI"],
        ]
    if "HDFC Ergo" in insurer_short or "Optima Secure" in plan_name:
        return [
            ["Base Sum Insured", f"Rs. {si:,}"],
            ["Secure Benefit (auto 100% SI from Day 1)", f"Rs. {si:,} (effective Total SI: Rs. {si*2:,})"],
            ["Plus Benefit (50% SI added every 2 claim-free years)", "Up to 100% SI accumulated"],
            ["Restore Benefit", "Auto 100% SI restored on partial/full utilisation"],
            ["Room Rent (per day)", "Single Private Room (no separate cap on rent, but room category-linked proportionate deduction)"],
            ["ICU charges (per day)", "Actual"],
            ["Pre-hospitalisation", "60 days"],
            ["Post-hospitalisation", "180 days"],
            ["Day-care procedures", "All day-cares covered"],
            ["Co-payment", "Nil"],
            ["Sub-limits on ailments (cataract, knee replacement, etc.)", "As specified in policy wording"],
        ]
    if "Bajaj Allianz" in insurer_short or "Health Guard" in plan_name:
        return [
            ["Base Sum Insured (per family floater)", f"Rs. {si:,}"],
            ["Room Rent (per day)", "Single Private A/C Room - capped at 1% of SI per day"],
            ["ICU charges (per day)", "Capped at 2% of SI per day"],
            ["Pre-hospitalisation", "60 days"],
            ["Post-hospitalisation", "90 days"],
            ["Day-care procedures", "150 listed procedures"],
            ["Co-payment", "Nil for insured below 60"],
            ["Maternity benefit (Gold variant)", f"Rs. 50,000 (normal) / Rs. 75,000 (caesarean) - 24-month waiting"],
            ["New-born baby cover", "Up to maternity limit, from day 1 (if maternity claim admissible)"],
            ["Cumulative bonus", "10% per claim-free year, max 100% of SI"],
        ]
    return [
        ["Base Sum Insured", f"Rs. {si:,}"],
        ["Room Rent (per day)", "1% of SI"],
        ["ICU charges (per day)", "2% of SI"],
    ]


# ---------------- Patient ID Proof ---------------- #
def make_patient_id(case_key, case, out_path):
    s = make_styles()
    story = []
    p = case["patient"]

    if p["id_proof_type"] == "Aadhaar":
        story += _make_aadhaar(p, s)
    else:
        story += _make_pan(p, s)

    build_pdf(out_path, story, title=f"ID Proof - {p['name']}")


def _make_aadhaar(p, s):
    """Aadhaar-style card mock-up (clearly marked as DEMO / SYNTHETIC)."""
    story = []

    # Top banner
    banner = Table(
        [["GOVERNMENT OF INDIA", "Unique Identification Authority of India"]],
        colWidths=[85*mm, 85*mm],
    )
    banner.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Helvetica-Bold", 11),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fdf6e3")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#9a3412")),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#9a3412")),
        ("LINEAFTER", (0, 0), (0, 0), 0.4, colors.HexColor("#9a3412")),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(banner)
    story.append(small_spacer(8))

    story.append(Paragraph("AADHAAR (Digital Copy - Demo / Synthetic)", s["H2"]))
    story.append(Paragraph("This document is a synthetic ID proof generated solely for the Pravaha AI demo. It does not represent a real Aadhaar.", s["Small"]))
    story.append(small_spacer(8))

    # Card-style box
    card_rows = [
        [Paragraph("<b>Name</b>", s["Body"]), Paragraph(p["name"], s["Body"])],
        [Paragraph("<b>Date of Birth</b>", s["Body"]), Paragraph(p["dob"], s["Body"])],
        [Paragraph("<b>Gender</b>", s["Body"]), Paragraph({"M": "MALE", "F": "FEMALE", "O": "OTHER"}.get(p["gender"], "MALE"), s["Body"])],
        [Paragraph("<b>Aadhaar Number</b>", s["Body"]), Paragraph(p["id_proof_number"], s["Body"])],
        [Paragraph("<b>Address</b>", s["Body"]), Paragraph(p["address_full"], s["Body"])],
        [Paragraph("<b>Mobile (Last 4)</b>", s["Body"]), Paragraph(p["phone"][-4:], s["Body"])],
    ]
    card = Table(card_rows, colWidths=[45*mm, 125*mm])
    card.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#9a3412")),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#fdf6e3")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(card)

    story.append(small_spacer(12))
    story.append(Paragraph(
        "<i>Aadhaar is a proof of identity, not of citizenship. Verify identity by authentication. "
        "This Aadhaar can be used anywhere in the country to establish identity.</i>",
        s["Small"],
    ))
    story.append(small_spacer(20))
    story.append(Paragraph(
        "<font color='#888888'>** SYNTHETIC DEMO DATA - NOT A REAL AADHAAR - GENERATED FOR PRAVAHA AI HACKATHON **</font>",
        s["Small"],
    ))
    return story


def _make_pan(p, s):
    story = []
    story.append(Paragraph("INCOME TAX DEPARTMENT, GOVT. OF INDIA", s["Title"]))
    story.append(Paragraph("Permanent Account Number Card (Digital - Demo / Synthetic)", s["SubTitle"]))
    story.append(small_spacer(10))

    pan_rows = [
        [Paragraph("<b>Name</b>", s["Body"]), Paragraph(p["name"], s["Body"])],
        [Paragraph("<b>Father's Name</b>", s["Body"]), Paragraph("Krishnamurthy Iyer", s["Body"])],
        [Paragraph("<b>Date of Birth</b>", s["Body"]), Paragraph(p["dob"], s["Body"])],
        [Paragraph("<b>Permanent Account No.</b>", s["Body"]), Paragraph(p["id_proof_number"], s["Body"])],
        [Paragraph("<b>Signature</b>", s["Body"]), Paragraph("(signed)", s["Body"])],
    ]
    card = Table(pan_rows, colWidths=[45*mm, 125*mm])
    card.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#1e40af")),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eff6ff")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(card)
    story.append(small_spacer(20))
    story.append(Paragraph(
        "<font color='#888888'>** SYNTHETIC DEMO DATA - NOT A REAL PAN - GENERATED FOR PRAVAHA AI HACKATHON **</font>",
        s["Small"],
    ))
    return story


# ---------------- Prescription ---------------- #
def make_prescription(case_key, case, out_path):
    s = make_styles()
    story = []
    h = case["hospital"]
    p = case["patient"]; a = case["admission"]
    rx = case["prescription"]

    story += hospital_letterhead(h["name"], h["address"], h["phone"], h["email"])
    story.append(small_spacer(4))
    story.append(Paragraph("DISCHARGE PRESCRIPTION (Rx)", s["H2"]))

    consultant = a["consultant"]
    story.append(Paragraph(f"<b>{consultant}</b>", s["Body"]))
    story.append(small_spacer(6))
    story.append(kv_table([
        ["Rx No.", rx["rx_number"]],
        ["Patient", f"{p['name']}, {p['age']}/{p['gender']}, MRN: {p['mrn']}"],
        ["Date", a["discharge_date"]],
        ["Diagnosis", f"{case['clinical']['diagnosis_primary']} (ICD-10: {case['clinical']['icd10_primary']})"],
        ["Procedure", case["clinical"]["procedure_primary"]],
    ]))

    story.append(small_spacer(8))
    story.append(Paragraph("Rx", s["H3"]))

    rx_rows = []
    for n, (drug, freq, dur, note) in enumerate(rx["items"], 1):
        rx_rows.append([
            str(n),
            Paragraph(f"<b>{drug}</b>", s["Small"]),
            Paragraph(freq, s["Small"]),
            Paragraph(dur, s["Small"]),
            Paragraph(note, s["Small"]),
        ])
    rx_t = data_table(
        ["#", "Drug", "Dose / Frequency", "Duration", "Notes"],
        rx_rows,
        col_widths=[8*mm, 60*mm, 38*mm, 24*mm, 40*mm],
    )
    story.append(rx_t)

    story.append(small_spacer(8))
    story.append(Paragraph(case["clinical"]["follow_up"], s["Body"]))

    story.append(small_spacer(20))
    sig = Table([
        ["", ""],
        ["___________________________", "Hospital Stamp"],
        [consultant.split(",")[0], h["name"] + " - " + h["branch"]],
    ], colWidths=[85*mm, 85*mm])
    sig.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Helvetica", 8),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    story.append(sig)

    build_pdf(out_path, story, title=f"Prescription - {p['name']}")


# ---------------- Main ---------------- #
def main():
    for case_key, case in CASES.items():
        case_dir = os.path.join(ROOT, case_key)
        os.makedirs(case_dir, exist_ok=True)
        print(f"=== {case_key} ===")

        outs = {
            "discharge_summary.pdf": make_discharge_summary,
            "itemized_bill.pdf": make_itemized_bill,
            "policy_document.pdf": make_policy_document,
            "patient_id.pdf": make_patient_id,
            "prescription.pdf": make_prescription,
        }
        for filename, fn in outs.items():
            out_path = os.path.join(case_dir, filename)
            fn(case_key, case, out_path)
            print(f"  -> {filename}")
    print("Done.")


if __name__ == "__main__":
    main()
