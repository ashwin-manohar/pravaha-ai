"""Generate the Insurer Format Knowledge Base content.

Six PDFs:
  - generic_irdai_preauth_schema.pdf : IRDAI standard pre-auth form (fallback)
  - star_preauth_schema.pdf          : Star Health Form C1
  - hdfc_ergo_preauth_schema.pdf     : HDFC Ergo Optima Secure cashless format
  - bajaj_preauth_schema.pdf         : Bajaj Allianz Health Guard cashless format
  - sample_accepted_packet_star.pdf  : Realistic example of an APPROVED packet (Case 1 reference)
  - sample_accepted_packet_hdfc.pdf  : Realistic example of an APPROVED packet showing
                                       proportionate-deduction acknowledgement (Case 2 style)

Each schema PDF has a consistent structure:
  1. Form metadata (form name, version, applicable plans)
  2. Required sections with field-by-field schema
  3. JSON template (machine-friendly)
  4. Validation rules
  5. Cover letter template
  6. Filing requirements / submission channel

This makes Agent 4 (Submission Agent) able to (a) identify the right schema by insurer,
(b) populate every required field, (c) generate a compliant cover letter, (d) leave nothing
blank that would cause auto-rejection at the TPA gateway.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, Preformatted
from reportlab.lib.styles import ParagraphStyle

from common import (
    make_styles, build_pdf, kv_table, data_table, insurer_letterhead,
    small_spacer
)


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "kb-insurerformatkb")


# -----------------------------------------------------------------------------
# Helpers specific to schema PDFs
# -----------------------------------------------------------------------------

def code_block(text):
    return Preformatted(text, ParagraphStyle(
        "Code", fontName="Courier", fontSize=8, leading=10,
        backColor=colors.HexColor("#f4f6f7"),
        borderColor=colors.HexColor("#cfd8dc"),
        borderWidth=0.4, borderPadding=4,
        leftIndent=4, rightIndent=4,
    ))


def field_table(rows):
    """Renders a field-schema table.
    rows: [(field_path, type, required, description)]
    """
    header = ["Field Path", "Type", "Req?", "Description / Validation"]
    body = []
    for fp, ty, req, desc in rows:
        body.append([fp, ty, "YES" if req else "no", desc])
    t = data_table(
        header, body,
        col_widths=[55*mm, 22*mm, 12*mm, 80*mm],
    )
    return t


# -----------------------------------------------------------------------------
# 1. Generic IRDAI Pre-authorisation Schema
# -----------------------------------------------------------------------------

def make_irdai_generic():
    s = make_styles()
    story = []
    story.append(Paragraph("Insurance Regulatory and Development Authority of India", s["Title"]))
    story.append(Paragraph("Standard Pre-Authorisation Format for Cashless Hospitalisation (Form E1)", s["SubTitle"]))
    story.append(Paragraph(
        "This is the IRDAI-standardised pre-authorisation submission format applicable to all "
        "general and health insurance companies operating in India. Where an insurer-specific "
        "format is not available, this format SHALL be used as the fallback. All fields marked "
        "as required must be populated for the submission to pass automated validation at the "
        "insurer / TPA gateway.",
        s["Body"],
    ))

    story.append(Paragraph("1. Form Metadata", s["H2"]))
    story.append(kv_table([
        ["Form Name", "Standard Cashless Pre-authorisation Form"],
        ["Form Code", "IRDAI-PREAUTH-E1"],
        ["Schema Version", "v3.2 (effective 2024-04-01)"],
        ["Applicable to", "All IRDAI-licensed general and health insurers in India"],
        ["Submission Channel", "Insurer / TPA cashless gateway (HTTPS POST, JSON over TLS 1.2+)"],
        ["Response SLA", "Emergency: 1 hour; Planned: 6 hours from complete submission"],
    ]))

    story.append(Paragraph("2. Required Sections", s["H2"]))

    # ---- Section A: Insured details ----
    story.append(Paragraph("2.1 Section A - Insured Person Details", s["H3"]))
    story.append(field_table([
        ("insured.name", "string", True, "Full legal name as on policy. 2-100 chars."),
        ("insured.dob", "ISO date", True, "YYYY-MM-DD."),
        ("insured.gender", "enum[M,F,O]", True, "Single character."),
        ("insured.policy_number", "string", True, "Insurer policy number, exactly as printed on schedule."),
        ("insured.member_id_tpa", "string", True, "TPA member ID."),
        ("insured.relationship_to_policyholder", "enum[self,spouse,child,parent,other]", True, "."),
        ("insured.address_city", "string", True, "City only - PII masking applies to street address."),
        ("insured.contact_last4", "string(4)", True, "Last 4 digits of registered mobile."),
        ("insured.id_proof_type", "enum[aadhaar,pan,passport,voter,driving_licence]", True, "."),
        ("insured.id_proof_last4", "string(4)", True, "Last 4 digits of ID number."),
    ]))

    # ---- Section B: Hospital details ----
    story.append(Paragraph("2.2 Section B - Hospital Details", s["H3"]))
    story.append(field_table([
        ("hospital.name", "string", True, "Full hospital name."),
        ("hospital.rohini_id", "string(13)", True, "Registry Of Hospitals In Network of Insurance ID."),
        ("hospital.address", "string", True, "Full hospital address."),
        ("hospital.network_status", "enum[network,non_network]", True, "Cashless only on network hospitals."),
        ("hospital.gstin", "string(15)", False, "Required for billing reconciliation."),
    ]))

    story.append(Paragraph("2.3 Section C - Treating Physician", s["H3"]))
    story.append(field_table([
        ("physician.name", "string", True, "Full name with degrees."),
        ("physician.registration_no", "string", True, "State medical council registration number."),
        ("physician.speciality", "string", True, "Primary clinical speciality."),
    ]))

    # ---- Section D: Clinical ----
    story.append(Paragraph("2.4 Section D - Clinical Details", s["H3"]))
    story.append(field_table([
        ("clinical.chief_complaint", "string", True, "Free text, 50-500 chars."),
        ("clinical.history_brief", "string", True, "100-1000 chars."),
        ("clinical.diagnoses", "array[obj]", True, "At least one entry. Each: {description, icd10_code}."),
        ("clinical.diagnoses[].icd10_code", "string", True, "Valid ICD-10 code."),
        ("clinical.procedure_planned", "string", True, "Procedure name."),
        ("clinical.ppn_code", "string", True, "Procedure Package Name code."),
        ("clinical.medical_necessity_narrative", "string", True, "200-800 words clinical justification grounded in chief complaint, examination and investigations."),
        ("clinical.investigations_done", "array[string]", True, "Itemise key investigations supporting the diagnosis."),
    ]))

    # ---- Section E: Admission ----
    story.append(Paragraph("2.5 Section E - Admission Details", s["H3"]))
    story.append(field_table([
        ("admission.type", "enum[emergency,planned,maternity,daycare]", True, "."),
        ("admission.admission_date", "ISO date", True, "."),
        ("admission.expected_discharge_date", "ISO date", True, "."),
        ("admission.length_of_stay_days", "integer", True, "."),
        ("admission.room_category_requested", "enum[general,semi_private,single_private,deluxe,suite,icu]", True, "Must match policy entitlement."),
    ]))

    # ---- Section F: Estimated cost ----
    story.append(Paragraph("2.6 Section F - Estimated Cost", s["H3"]))
    story.append(field_table([
        ("cost.total_estimated_inr", "number", True, "Total claim amount."),
        ("cost.line_items", "array[obj]", True, "Itemised by category."),
        ("cost.line_items[].category", "enum[room,procedure,doctor_fees,investigation,medicines,consumables,other]", True, "."),
        ("cost.line_items[].amount_inr", "number", True, "Non-negative."),
        ("cost.non_payable_acknowledged_inr", "number", True, "Items hospital agrees are non-payable per IRDAI list."),
        ("cost.requested_pre_auth_amount_inr", "number", True, "= total_estimated - non_payable_acknowledged."),
    ]))

    story.append(Paragraph("2.7 Section G - Declaration", s["H3"]))
    story.append(field_table([
        ("declaration.signed_by_treating_physician", "boolean", True, "Must be true."),
        ("declaration.hospital_seal_present", "boolean", True, "Must be true."),
        ("declaration.signed_by_insured_or_representative", "boolean", True, "Must be true."),
        ("declaration.timestamp", "ISO datetime", True, "Submission timestamp."),
    ]))

    story.append(PageBreak())
    story.append(Paragraph("3. JSON Template", s["H2"]))
    story.append(code_block('''{
  "form_code": "IRDAI-PREAUTH-E1",
  "schema_version": "v3.2",
  "submission_id_hospital": "<hospital generated reference>",
  "insured": {
    "name": "...", "dob": "YYYY-MM-DD", "gender": "M|F|O",
    "policy_number": "...", "member_id_tpa": "...",
    "relationship_to_policyholder": "self|spouse|child|parent|other",
    "address_city": "...", "contact_last4": "....",
    "id_proof_type": "aadhaar|pan|...", "id_proof_last4": "...."
  },
  "hospital": {
    "name": "...", "rohini_id": "...", "address": "...",
    "network_status": "network|non_network", "gstin": "..."
  },
  "physician": {
    "name": "...", "registration_no": "...", "speciality": "..."
  },
  "clinical": {
    "chief_complaint": "...",
    "history_brief": "...",
    "diagnoses": [{"description": "...", "icd10_code": "..."}],
    "procedure_planned": "...",
    "ppn_code": "...",
    "medical_necessity_narrative": "...",
    "investigations_done": ["..."]
  },
  "admission": {
    "type": "emergency|planned|maternity|daycare",
    "admission_date": "YYYY-MM-DD",
    "expected_discharge_date": "YYYY-MM-DD",
    "length_of_stay_days": 0,
    "room_category_requested": "single_private"
  },
  "cost": {
    "total_estimated_inr": 0,
    "line_items": [{"category": "room", "amount_inr": 0, "description": "..."}],
    "non_payable_acknowledged_inr": 0,
    "requested_pre_auth_amount_inr": 0
  },
  "declaration": {
    "signed_by_treating_physician": true,
    "hospital_seal_present": true,
    "signed_by_insured_or_representative": true,
    "timestamp": "YYYY-MM-DDTHH:MM:SSZ"
  }
}'''))

    story.append(Paragraph("4. Validation Rules", s["H2"]))
    rules = [
        "(R1) ALL required fields must be populated; empty string is treated as missing.",
        "(R2) cost.requested_pre_auth_amount_inr MUST equal cost.total_estimated_inr - cost.non_payable_acknowledged_inr; mismatch causes auto-rejection.",
        "(R3) admission.length_of_stay_days = expected_discharge_date - admission_date; mismatch causes auto-rejection.",
        "(R4) hospital.network_status = 'non_network' triggers reimbursement-only path (no cashless).",
        "(R5) clinical.medical_necessity_narrative must reference at least one investigation listed in clinical.investigations_done.",
        "(R6) For emergency admissions, intimation must reach insurer within 24 hours; documented timestamp required.",
        "(R7) clinical.diagnoses[].icd10_code must be a valid ICD-10 code in current WHO ICD-10 master list.",
        "(R8) clinical.ppn_code must match the insurer's negotiated PPN list for the hospital; if absent, treated as out-of-package and adjudicated at rack rate.",
    ]
    for r in rules:
        story.append(Paragraph(r, s["Body"]))

    story.append(Paragraph("5. Cover Letter Template", s["H2"]))
    story.append(code_block('''To,
The Claims Manager
[Insurer Name]
[TPA Name and Address]

Subject: Cashless pre-authorisation request for [Insured Name],
         Policy No. [Policy Number], TPA ID [TPA Member ID]

Dear Sir / Madam,

Please find herewith the cashless pre-authorisation request in respect of the
above-named insured patient who has been admitted to [Hospital Name] on
[Admission Date] for [Diagnosis - ICD-10 Code]. The treating consultant has
recommended [Procedure - PPN Code] in view of [one-line medical necessity].

Estimated total bill: Rs. [Total]
Non-payable items per IRDAI list (acknowledged): Rs. [Non-Payable]
Pre-authorisation amount requested: Rs. [Requested]

The medical-necessity narrative, ICD-10 coding, PPN coding, investigations
report and treatment plan are enclosed in the standard E1 schema.

We request you to expedite the cashless authorisation. We confirm that the
patient and the hospital have signed the standard declaration enclosed herein.

For [Hospital Name]
[Authorised Signatory]
[Designation, Date, Hospital Seal]'''))

    story.append(Paragraph("6. Filing Requirements", s["H2"]))
    story.append(Paragraph(
        "(a) Pre-authorisation must reach the TPA at least 48 hours before planned hospitalisation, "
        "or within 24 hours of an emergency admission. (b) All supporting documents (discharge "
        "summary or treatment plan, investigations, prior consultation notes, KYC) must be attached "
        "as PDF, max 10 MB total, named per the convention "
        "&lt;policy_number&gt;_&lt;document_type&gt;_&lt;date&gt;.pdf. (c) Hospital seal and treating "
        "physician signature are mandatory. (d) Any line item not in the IRDAI payable list MUST "
        "appear under cost.non_payable_acknowledged_inr, NOT under requested_pre_auth_amount_inr.",
        s["Body"],
    ))

    out = os.path.join(OUT_DIR, "generic_irdai_preauth_schema.pdf")
    build_pdf(out, story, title="IRDAI Generic Pre-Auth Schema")
    print(f"  -> {out}")


# -----------------------------------------------------------------------------
# 2. Star Health Pre-auth Schema (Form C1)
# -----------------------------------------------------------------------------

def make_star_schema():
    s = make_styles()
    story = []
    story += insurer_letterhead("Star Health and Allied Insurance Co. Ltd.", "Cashless Pre-Authorisation Format - Form C1", "129")
    story.append(Paragraph(
        "This is the Star Health-specific cashless pre-authorisation submission format. "
        "It extends the IRDAI E1 schema with Star-specific fields used for routing to the "
        "Medi Assist TPA gateway. All Star Comprehensive, Star Family Health Optima, and "
        "Senior Citizens Red Carpet policies use this format.",
        s["Body"],
    ))

    story.append(Paragraph("1. Form Metadata", s["H2"]))
    story.append(kv_table([
        ["Form Name", "Star Health Cashless Pre-Authorisation - Form C1"],
        ["Form Code", "STAR-PREAUTH-C1"],
        ["Schema Version", "v4.1 (effective 2025-01-15)"],
        ["Applicable Plans", "Star Comprehensive, Family Health Optima, Senior Citizens Red Carpet, Health Optima"],
        ["TPA Gateway", "Medi Assist (mediassist.in/preauth/star)"],
        ["Submission Channel", "JSON POST over TLS 1.3 + email backup to preauth.star@mediassist.in"],
        ["Response SLA", "Emergency: 30 minutes; Planned: 4 hours"],
    ]))

    story.append(Paragraph("2. Star-Specific Required Fields (extension of IRDAI E1)", s["H2"]))
    story.append(field_table([
        ("star.tpa_id", "string", True, "Medi Assist Member ID assigned at policy inception (format MA-IP-YY-NNNNNN)."),
        ("star.policy_variant", "enum[comprehensive,family_optima,red_carpet,health_optima]", True, "Plan variant - drives sub-limit logic."),
        ("star.cb_balance_pct", "number", False, "Cumulative bonus balance as % of base SI; informational."),
        ("star.room_entitlement", "enum[single_private_ac,suite]", True, "Per Star Comprehensive Clause 3.1, 'single_private_ac' is the default - no per-day cap."),
        ("star.copay_applicable", "boolean", True, "Auto-derived: false if insured age <60, true otherwise."),
        ("star.copay_pct", "number", False, "20 if star.copay_applicable, else 0."),
        ("star.restoration_used_in_year", "boolean", True, "If true, restoration benefit not available again this year."),
        ("star.day_care_procedure", "boolean", True, "Set to true if the procedure is in the Star Day-Care list (Annexure A, 540+ procedures)."),
    ]))

    story.append(Paragraph("3. Star JSON Template (delta from IRDAI E1)", s["H2"]))
    story.append(code_block('''{
  "form_code": "STAR-PREAUTH-C1",
  "schema_version": "v4.1",
  "irdai_block": { /* full IRDAI E1 schema as nested object */ },
  "star": {
    "tpa_id": "MA-IP-25-074829",
    "policy_variant": "comprehensive",
    "cb_balance_pct": 25.0,
    "room_entitlement": "single_private_ac",
    "copay_applicable": false,
    "copay_pct": 0,
    "restoration_used_in_year": false,
    "day_care_procedure": false
  }
}'''))

    story.append(Paragraph("4. Validation Rules", s["H2"]))
    for r in [
        "(S1) star.tpa_id format must match regex ^MA-IP-\\d{2}-\\d{6}$.",
        "(S2) If room_entitlement = single_private_ac AND admission.room_category_requested = single_private (or below), no proportionate deduction. If above (suite), proportionate deduction applies on variable charges.",
        "(S3) ICU days are NOT subject to room category proportionate deduction (Clause 3.3, Star Comprehensive wording).",
        "(S4) day_care_procedure = true requires the PPN code to map to a procedure in the published Day-Care list. If false but length_of_stay_days < 1, packet is rejected.",
        "(S5) Pre-existing diseases declared at proposal must have completed 36 months before any related claim is admissible.",
    ]:
        story.append(Paragraph(r, s["Body"]))

    story.append(Paragraph("5. Cover Letter Template - Star", s["H2"]))
    story.append(code_block('''To,
The Claims Manager
Medi Assist Healthcare Services Pvt. Ltd. (TPA for Star Health)
[Address]

Subject: Cashless Pre-Authorisation - [Insured Name] -
         Policy No. [Star Policy Number] - TPA ID [MA-IP-...]

Dear Sir / Madam,

We submit herewith the cashless pre-authorisation request under the above
Star Comprehensive Insurance Policy. The patient was admitted on [date] under
[ICD-10 code - diagnosis] for [Procedure - PPN code].

Salient points:
1. Room category requested: [Single Private AC] - within Star Comprehensive
   entitlement under Clause 3.1; no proportionate deduction expected.
2. Procedure is [a/not a] day-care procedure under Star's Annexure A.
3. Cumulative bonus balance: [X]% of base SI.
4. Estimated total bill: Rs. [...]; Non-payable acknowledged: Rs. [...];
   Requested pre-auth: Rs. [...].

We request expedited cashless authorisation. Detailed clinical narrative,
investigations and KYC are enclosed.

For [Hospital]
[Authorised Signatory] | [Date] | [Hospital Seal]'''))

    out = os.path.join(OUT_DIR, "star_preauth_schema.pdf")
    build_pdf(out, story, title="Star Health Pre-Auth Schema (Form C1)")
    print(f"  -> {out}")


# -----------------------------------------------------------------------------
# 3. HDFC Ergo Pre-auth Schema
# -----------------------------------------------------------------------------

def make_hdfc_schema():
    s = make_styles()
    story = []
    story += insurer_letterhead("HDFC ERGO General Insurance Co. Ltd.", "Optima Secure - Cashless Pre-Authorisation Format", "146")
    story.append(Paragraph(
        "HDFC Ergo runs cashless authorisation through its in-house TPA (HDFC Ergo Health). "
        "This format extends the IRDAI E1 schema with HDFC Ergo-specific fields that drive "
        "Optima Secure's Secure Benefit, Plus Benefit, Restore Benefit and the room-category "
        "proportionate deduction calculation.",
        s["Body"],
    ))

    story.append(Paragraph("1. Form Metadata", s["H2"]))
    story.append(kv_table([
        ["Form Name", "HDFC Ergo Cashless Pre-Authorisation"],
        ["Form Code", "HE-PREAUTH-OS"],
        ["Schema Version", "v5.0 (effective 2025-04-01)"],
        ["Applicable Plans", "Optima Secure, Optima Restore, Health Suraksha"],
        ["TPA Gateway", "HDFC Ergo Health (in-house) at portal.hdfcergo.com/preauth"],
        ["Submission Channel", "JSON POST over TLS 1.3 (preferred) or fax to dedicated TPA cell"],
        ["Response SLA", "Emergency: 1 hour; Planned: 4 hours"],
    ]))

    story.append(Paragraph("2. HDFC Ergo-Specific Required Fields (extension of IRDAI E1)", s["H2"]))
    story.append(field_table([
        ("hdfc.member_id", "string", True, "HDFC Ergo member ID (format HE-IP-YY-NNNNNNN)."),
        ("hdfc.plan_code", "enum[OPTIMA_SECURE,OPTIMA_RESTORE,HEALTH_SURAKSHA]", True, "Plan code."),
        ("hdfc.base_sum_insured_inr", "number", True, "Base SI as on policy schedule."),
        ("hdfc.secure_benefit_active", "boolean", True, "Always true for Optima Secure (auto Day-1)."),
        ("hdfc.plus_benefit_accrued_pct", "number", True, "Plus benefit accumulation in % of base SI."),
        ("hdfc.restore_benefit_used", "boolean", True, "Whether restore was triggered earlier in policy year."),
        ("hdfc.room_entitlement", "enum[single_private,suite]", True, "Default 'single_private' for Optima Secure."),
        ("hdfc.proportionate_deduction_acknowledged", "boolean", True, "Set true if requested room is above entitled - hospital acknowledges deduction will apply on variable charges."),
        ("hdfc.deduction_calc", "object", False, "If proportionate_deduction_acknowledged: include {entitled_room_rent_inr, actual_room_rent_inr, deduction_ratio}."),
        ("hdfc.icu_days", "integer", True, "ICU days are NOT subject to deduction (Clause 2.4 of policy wording)."),
    ]))

    story.append(Paragraph("3. HDFC Ergo JSON Template", s["H2"]))
    story.append(code_block('''{
  "form_code": "HE-PREAUTH-OS",
  "schema_version": "v5.0",
  "irdai_block": { /* full IRDAI E1 schema as nested object */ },
  "hdfc": {
    "member_id": "HE-IP-26-0098471",
    "plan_code": "OPTIMA_SECURE",
    "base_sum_insured_inr": 1000000,
    "secure_benefit_active": true,
    "plus_benefit_accrued_pct": 50.0,
    "restore_benefit_used": false,
    "room_entitlement": "single_private",
    "proportionate_deduction_acknowledged": true,
    "deduction_calc": {
      "entitled_room_rent_inr": 8000,
      "actual_room_rent_inr": 12000,
      "deduction_ratio": 0.6667,
      "applies_to_categories": ["doctor_fees", "ot_charges", "anaesthesia",
                                 "investigations", "procedure_package", "nursing"]
    },
    "icu_days": 1
  }
}'''))

    story.append(Paragraph("4. Validation Rules", s["H2"]))
    for r in [
        "(H1) Effective Sum Insured = base_sum_insured_inr * (1 + 1.0 [Secure] + plus_benefit_accrued_pct/100). For example, base 10L with 50% Plus = effective SI 25L.",
        "(H2) If admission.room_category_requested is higher than hdfc.room_entitlement, hdfc.proportionate_deduction_acknowledged MUST be true and hdfc.deduction_calc must be provided. Submission without this is auto-rejected.",
        "(H3) Proportionate deduction applies ONLY to variable charges in deduction_calc.applies_to_categories. Implants, pharmacy, ICU, consumables are NOT deducted (Clause 2.4 / 2.5 of policy wording).",
        "(H4) ICU days (hdfc.icu_days) are billed at actuals with no sub-limit and no proportionate deduction.",
        "(H5) plus_benefit_accrued_pct can range 0-100, in multiples of 50 (every 2 claim-free years).",
        "(H6) Pre-existing diseases require 36 months continuous coverage before claim is admissible.",
    ]:
        story.append(Paragraph(r, s["Body"]))

    story.append(Paragraph("5. Cover Letter Template - HDFC Ergo", s["H2"]))
    story.append(code_block('''To,
The Claims Manager
HDFC ERGO General Insurance Co. Ltd. (Health Cell)
[TPA Address]

Subject: Cashless Pre-Authorisation - [Insured Name] -
         Optima Secure Policy [Policy Number] - Member ID [HE-IP-...]

Dear Sir / Madam,

We submit herewith the cashless pre-authorisation request under the above
Optima Secure policy.

Patient details: [Name], [Age]/[Sex]. Admitted: [date]. Diagnosis:
[ICD-10 code, description]. Procedure: [Procedure name, PPN code].

Sum Insured Position:
- Base Sum Insured: Rs. [base]
- Secure Benefit (auto 100%): Rs. [base] - effective as on Day 1
- Plus Benefit accrued: [X]% (= Rs. [...])
- Effective Sum Insured available: Rs. [...]
- Restore Benefit available: [Yes/No]

Room Category:
- Entitled: Single Private Room
- Requested: [room category]
- Proportionate deduction: [Acknowledged - ratio X.XX] / [Not applicable]
- ICU days: [N] (not subject to deduction per Clause 2.4)

Estimated bill Rs. [...]; Non-payable acknowledged Rs. [...];
Pre-auth amount requested Rs. [...].

We request authorisation per the standard SLA.

For [Hospital]
[Authorised Signatory] | [Date] | [Hospital Seal]'''))

    out = os.path.join(OUT_DIR, "hdfc_ergo_preauth_schema.pdf")
    build_pdf(out, story, title="HDFC Ergo Pre-Auth Schema")
    print(f"  -> {out}")


# -----------------------------------------------------------------------------
# 4. Bajaj Allianz Pre-auth Schema
# -----------------------------------------------------------------------------

def make_bajaj_schema():
    s = make_styles()
    story = []
    story += insurer_letterhead("Bajaj Allianz General Insurance Co. Ltd.", "Health Guard - Cashless Pre-Authorisation Format", "113")
    story.append(Paragraph(
        "Bajaj Allianz Health Guard cashless authorisation runs through Bajaj's in-house TPA. "
        "This format extends the IRDAI E1 schema with Bajaj-specific fields driving "
        "(a) the 1%/2% per-day room and ICU sub-limits, "
        "(b) maternity benefit eligibility and waiting-period validation, "
        "(c) cumulative bonus accrual.",
        s["Body"],
    ))

    story.append(Paragraph("1. Form Metadata", s["H2"]))
    story.append(kv_table([
        ["Form Name", "Bajaj Allianz Health Guard Cashless Pre-Auth"],
        ["Form Code", "BA-PREAUTH-HG"],
        ["Schema Version", "v3.4 (effective 2025-03-01)"],
        ["Applicable Plans", "Health Guard (Silver, Gold, Platinum), Health Care Supreme"],
        ["TPA Gateway", "Bajaj Allianz Health Administration (in-house)"],
        ["Submission Channel", "JSON POST over TLS 1.2 to bagic-cashless.in/preauth/health-guard"],
        ["Response SLA", "Emergency: 1 hour; Planned: 6 hours"],
    ]))

    story.append(Paragraph("2. Bajaj-Specific Required Fields (extension of IRDAI E1)", s["H2"]))
    story.append(field_table([
        ("bajaj.member_id", "string", True, "Bajaj member ID (format BA-IP-YY-NNNNNNN)."),
        ("bajaj.plan_variant", "enum[silver,gold,platinum]", True, "Variant determines maternity benefit, sub-limit values."),
        ("bajaj.policy_inception_date", "ISO date", True, "Continuous coverage start date - critical for waiting-period checks."),
        ("bajaj.continuous_coverage_months", "integer", True, "Computed: months between policy_inception_date and admission_date."),
        ("bajaj.room_rent_per_day_eligible_inr", "number", True, "= 1% * sum_insured."),
        ("bajaj.icu_per_day_eligible_inr", "number", True, "= 2% * sum_insured."),
        ("bajaj.cb_pct_balance", "number", True, "Cumulative bonus balance in % of base SI."),
        ("bajaj.maternity_claim", "boolean", True, "True if procedure is OBG delivery-related (LSCS / NVD / D&C-MTP)."),
        ("bajaj.maternity_waiting_satisfied", "boolean", False, "Required if maternity_claim=true. True only if continuous_coverage_months >= 24."),
        ("bajaj.maternity_eligible_amount_inr", "number", False, "Required if maternity_claim=true. Gold variant: Rs.50,000 normal / Rs.75,000 caesarean."),
    ]))

    story.append(Paragraph("3. Bajaj JSON Template", s["H2"]))
    story.append(code_block('''{
  "form_code": "BA-PREAUTH-HG",
  "schema_version": "v3.4",
  "irdai_block": { /* full IRDAI E1 schema */ },
  "bajaj": {
    "member_id": "BA-IP-26-0034712",
    "plan_variant": "gold",
    "policy_inception_date": "2024-06-08",
    "continuous_coverage_months": 22,
    "room_rent_per_day_eligible_inr": 7500,
    "icu_per_day_eligible_inr": 15000,
    "cb_pct_balance": 0,
    "maternity_claim": true,
    "maternity_waiting_satisfied": false,
    "maternity_eligible_amount_inr": 0
  }
}'''))

    story.append(Paragraph("4. Validation Rules", s["H2"]))
    for r in [
        "(B1) bajaj.room_rent_per_day_eligible_inr = 1% of sum_insured. If actual room rent > eligible, excess + proportionate deduction on variable charges (Clause 2.3 of policy wording).",
        "(B2) bajaj.icu_per_day_eligible_inr = 2% of sum_insured. ICU charges above this cap are NOT covered.",
        "(B3) bajaj.maternity_claim = true AND bajaj.maternity_waiting_satisfied = false => maternity expenses NOT covered. Submission must explicitly flag this in cost.non_payable_acknowledged_inr.",
        "(B4) Maternity benefit (Gold variant): up to Rs. 50,000 per normal delivery, Rs. 75,000 per caesarean. Limit applies to maternity_eligible_amount_inr; balance is non-payable.",
        "(B5) bajaj.continuous_coverage_months is computed from policy_inception_date to admission_date. Renewals without break preserve continuous coverage.",
        "(B6) Day-care procedures: only the 150 procedures listed in Annexure I are covered; others require >24h hospitalisation.",
        "(B7) Pre-existing disease waiting period: 36 months continuous coverage.",
    ]:
        story.append(Paragraph(r, s["Body"]))

    story.append(Paragraph("5. Cover Letter Template - Bajaj", s["H2"]))
    story.append(code_block('''To,
The Claims Manager
Bajaj Allianz General Insurance Co. Ltd. (Health Administration)
[TPA Address]

Subject: Cashless Pre-Authorisation - [Insured Name] -
         Health Guard Policy [Policy Number] - Member ID [BA-IP-...]

Dear Sir / Madam,

We submit herewith the cashless pre-authorisation request under the above
Bajaj Allianz Health Guard ([variant]) policy.

Patient: [Name], [Age]/[Sex]. Admitted [Date] for [Diagnosis - ICD-10] -
[Procedure - PPN].

Sub-limit Position:
- Sum Insured: Rs. [...]
- Eligible Room Rent: Rs. [1%] / day; Actual: Rs. [...] / day
- Eligible ICU: Rs. [2%] / day
- Continuous Coverage: [N] months from inception ([date])

Maternity Status (where applicable):
- Maternity claim: [Yes/No]
- Waiting period satisfied (24 months): [Yes/No]
- Maternity benefit cap: Rs. [50,000 / 75,000]

Estimated bill Rs. [...]; Non-payable acknowledged Rs. [...];
Pre-auth amount requested Rs. [...].

For [Hospital]
[Authorised Signatory] | [Date] | [Hospital Seal]'''))

    out = os.path.join(OUT_DIR, "bajaj_preauth_schema.pdf")
    build_pdf(out, story, title="Bajaj Allianz Health Guard Pre-Auth Schema")
    print(f"  -> {out}")


# -----------------------------------------------------------------------------
# 5. Sample Accepted Packet - Star (clean approval reference)
# -----------------------------------------------------------------------------

def make_sample_accepted_star():
    s = make_styles()
    story = []
    story.append(Paragraph("SAMPLE - APPROVED CASHLESS PRE-AUTHORISATION PACKET", s["Title"]))
    story.append(Paragraph("Reference example - Star Health Comprehensive - Laparoscopic Appendectomy - Approved within 38 minutes", s["SubTitle"]))
    story.append(Paragraph(
        "<b>Purpose:</b> This is a reference exemplar of a complete, well-formed Star Health "
        "pre-authorisation packet that received cashless authorisation cleanly. Agent 4 should "
        "use this as a worked example when assembling new submissions for Star.",
        s["Body"],
    ))
    story.append(small_spacer(6))

    story.append(Paragraph("Submission Header", s["H2"]))
    story.append(kv_table([
        ["Submission ID (hospital)", "MH-BLR-PA-2026-074-A"],
        ["Insurer", "Star Health and Allied Insurance Co. Ltd."],
        ["Plan", "Star Comprehensive Insurance Policy"],
        ["Form Code", "STAR-PREAUTH-C1 v4.1"],
        ["Status", "APPROVED"],
        ["TPA Auth ID", "MA-AUTH-2026-0497112"],
        ["Time to authorisation", "00:38 hours from receipt"],
    ]))

    story.append(Paragraph("Cover Letter (verbatim, as filed)", s["H2"]))
    story.append(code_block('''To,
The Claims Manager
Medi Assist Healthcare Services Pvt. Ltd.
9th Floor, Brigade Software Park, Banashankari II Stage,
Bengaluru - 560070

Date: 22-Apr-2026

Subject: Cashless Pre-Authorisation Request -
         Mr. Praveen Kumar G. - Policy No. P/161118/01/2025/004701 -
         TPA ID MA-IP-25-074701

Dear Sir / Madam,

We submit herewith the cashless pre-authorisation request in respect of
Mr. Praveen Kumar G., aged 31 years, male, admitted to Manipal Hospital,
HAL Old Airport Road, Bengaluru on 22-Apr-2026 at 09:18 hrs through the
Emergency Department with acute lower abdominal pain of 12 hours' duration.

Diagnosis: Acute Appendicitis (ICD-10: K35.80), confirmed on
ultrasonography of abdomen showing a non-compressible blind-ending tubular
structure of 9.2 mm with surrounding fat-stranding at the right iliac fossa,
along with neutrophilic leucocytosis (WBC 15,600/cmm with 86% neutrophils)
and CRP of 84 mg/L.

Procedure planned: Laparoscopic Appendectomy (PPN-GS-0142). The patient is
on the planned theatre list at 13:30 hrs today.

Salient points:
1. Room category requested: Single Private AC - within Star Comprehensive
   entitlement (Clause 3.1, no per-day cap; no proportionate deduction).
2. The procedure is listed in Star Day-Care Annexure A; however, expected
   length of stay is 1-2 nights.
3. Cumulative bonus balance: 30% of base SI (continuous coverage 5 years,
   policy inception 01-Sep-2021).
4. Estimated total bill: Rs. 84,000.
5. Non-payable acknowledged (per IRDAI list): Rs. 4,200
   (admission/registration, MRD/discharge documentation, attendant
   comforts, take-home pharmacy).
6. Pre-authorisation amount requested: Rs. 79,800.

The medical-necessity narrative, ICD-10 / PPN coding, investigations report,
treating consultant's plan, KYC and IRDAI E1 + Star C1 schema JSON are
enclosed.

For Manipal Hospital, HAL Old Airport Road
[Authorised Signatory]
Mr. Sanjay Rao, Insurance Desk Manager
Date: 22-Apr-2026
[Hospital Seal]'''))

    story.append(Paragraph("Submitted JSON Packet (verbatim)", s["H2"]))
    story.append(code_block('''{
  "form_code": "STAR-PREAUTH-C1", "schema_version": "v4.1",
  "submission_id_hospital": "MH-BLR-PA-2026-074-A",
  "irdai_block": {
    "form_code": "IRDAI-PREAUTH-E1", "schema_version": "v3.2",
    "insured": {
      "name": "Praveen Kumar G",
      "dob": "1994-12-04", "gender": "M",
      "policy_number": "P/161118/01/2025/004701",
      "member_id_tpa": "MA-IP-25-074701",
      "relationship_to_policyholder": "self",
      "address_city": "Bengaluru", "contact_last4": "8214",
      "id_proof_type": "aadhaar", "id_proof_last4": "9182"
    },
    "hospital": {
      "name": "Manipal Hospital",
      "rohini_id": "8900080099231",
      "address": "98, HAL Old Airport Road, Bengaluru - 560017",
      "network_status": "network",
      "gstin": "29AAACM2434E1ZP"
    },
    "physician": {
      "name": "Dr. Vivek Ananthakrishnan, MS, FRCS",
      "registration_no": "KMC-44872",
      "speciality": "General and Laparoscopic Surgery"
    },
    "clinical": {
      "chief_complaint": "Acute pain right iliac fossa x 12 hours, with vomiting and low-grade fever.",
      "history_brief": "No comorbidities. No previous abdominal surgery. No allergies.",
      "diagnoses": [{"description": "Acute Appendicitis", "icd10_code": "K35.80"}],
      "procedure_planned": "Laparoscopic Appendectomy",
      "ppn_code": "PPN-GS-0142",
      "medical_necessity_narrative": "31-year-old male presenting with classical features of acute appendicitis - RIF tenderness with positive Rovsing and psoas signs, leucocytosis with neutrophilia, raised CRP and ultrasound confirming a 9.2 mm non-compressible appendix with peri-appendiceal fat stranding. Conservative management is contraindicated; laparoscopic appendectomy is the standard of care to prevent perforation and peritonitis.",
      "investigations_done": ["CBC with differential", "CRP", "Serum electrolytes",
                              "RFT", "LFT", "USG abdomen and pelvis", "ECG", "Chest X-ray"]
    },
    "admission": {
      "type": "emergency", "admission_date": "2026-04-22",
      "expected_discharge_date": "2026-04-24", "length_of_stay_days": 2,
      "room_category_requested": "single_private"
    },
    "cost": {
      "total_estimated_inr": 84000,
      "line_items": [
        {"category": "room", "amount_inr": 9000, "description": "Semi-private 2 nights"},
        {"category": "procedure", "amount_inr": 25300, "description": "OT package + consumables"},
        {"category": "doctor_fees", "amount_inr": 30100, "description": "Surgeon, anaesthetist, consultant"},
        {"category": "investigation", "amount_inr": 6900, "description": "Pre-op + histopathology"},
        {"category": "medicines", "amount_inr": 4250, "description": "IV antibiotics, analgesics"},
        {"category": "consumables", "amount_inr": 3120, "description": "OT consumables, dressings"},
        {"category": "other", "amount_inr": 5330, "description": "Nursing, registration, take-home pharma"}
      ],
      "non_payable_acknowledged_inr": 4200,
      "requested_pre_auth_amount_inr": 79800
    },
    "declaration": {
      "signed_by_treating_physician": true,
      "hospital_seal_present": true,
      "signed_by_insured_or_representative": true,
      "timestamp": "2026-04-22T11:18:00+05:30"
    }
  },
  "star": {
    "tpa_id": "MA-IP-25-074701",
    "policy_variant": "comprehensive",
    "cb_balance_pct": 30.0,
    "room_entitlement": "single_private_ac",
    "copay_applicable": false,
    "copay_pct": 0,
    "restoration_used_in_year": false,
    "day_care_procedure": false
  }
}'''))

    story.append(Paragraph("Insurer Response (received 38 minutes after submission)", s["H2"]))
    story.append(code_block('''{
  "tpa_auth_id": "MA-AUTH-2026-0497112",
  "decision": "APPROVED",
  "approved_amount_inr": 79800,
  "approval_validity_hours": 72,
  "approval_timestamp": "2026-04-22T11:56:14+05:30",
  "remarks": "Cashless authorisation approved as requested. Final bill subject to discharge adjudication. Hospital to ensure room category and procedure remain as authorised. Any escalation in costs to be re-authorised before discharge."
}'''))

    out = os.path.join(OUT_DIR, "sample_accepted_packet_star.pdf")
    build_pdf(out, story, title="Sample Accepted Packet - Star")
    print(f"  -> {out}")


# -----------------------------------------------------------------------------
# 6. Sample Accepted Packet - HDFC (with proportionate-deduction acknowledged)
# -----------------------------------------------------------------------------

def make_sample_accepted_hdfc():
    s = make_styles()
    story = []
    story.append(Paragraph("SAMPLE - APPROVED PRE-AUTHORISATION WITH PROPORTIONATE DEDUCTION", s["Title"]))
    story.append(Paragraph("Reference example - HDFC Ergo Optima Secure - Primary PCI - Approved on revised terms within 2h 12m", s["SubTitle"]))
    story.append(Paragraph(
        "<b>Purpose:</b> This exemplar shows how a packet that requests a higher-than-entitled "
        "room category should be assembled when the hospital intends to proceed and the patient "
        "is willing to bear the proportionate deduction. The cover letter explicitly acknowledges "
        "the deduction; the JSON sets <b>hdfc.proportionate_deduction_acknowledged = true</b> and "
        "supplies <b>hdfc.deduction_calc</b>. The TPA approves the requested amount minus the "
        "deduction without back-and-forth.",
        s["Body"],
    ))

    story.append(Paragraph("Submission Header", s["H2"]))
    story.append(kv_table([
        ["Insurer", "HDFC ERGO General Insurance Co. Ltd."],
        ["Plan", "Optima Secure"],
        ["Form Code", "HE-PREAUTH-OS v5.0"],
        ["Status", "APPROVED (revised amount)"],
        ["TPA Auth ID", "HE-AUTH-2026-0072194"],
        ["Time to authorisation", "02:12 hours"],
    ]))

    story.append(Paragraph("Key fields (illustrative)", s["H2"]))
    story.append(code_block('''"hdfc": {
  "member_id": "HE-IP-26-0072194",
  "plan_code": "OPTIMA_SECURE",
  "base_sum_insured_inr": 1000000,
  "secure_benefit_active": true,
  "plus_benefit_accrued_pct": 100.0,
  "restore_benefit_used": false,
  "room_entitlement": "single_private",
  "proportionate_deduction_acknowledged": true,
  "deduction_calc": {
    "entitled_room_rent_inr": 8000,
    "actual_room_rent_inr": 12000,
    "deduction_ratio": 0.6667,
    "applies_to_categories": ["doctor_fees", "ot_charges", "anaesthesia",
                               "investigations", "procedure_package", "nursing"]
  },
  "icu_days": 1
}'''))

    story.append(Paragraph("Cover Letter Excerpt", s["H2"]))
    story.append(code_block('''Room Category:
- Entitled: Single Private Room (Clause 2.2 of Optima Secure wording)
- Patient family request: Deluxe Single Room (with attendant bed)
- Actual room rent: Rs. 12,000/day vs entitled Rs. 8,000/day at this hospital
- Proportionate deduction acknowledged: ratio 0.6667 on Doctor fees, OT,
  Anaesthesia, Investigations, Procedure package, Nursing.
- ICU days: 1 (NOT subject to deduction per Clause 2.4).
- Implants (DES) and pharmacy: NOT subject to deduction (Clause 2.5).

We confirm the patient/family understand the proportionate deduction and
agree to settle the differential out of pocket.'''))

    story.append(Paragraph("Insurer Response", s["H2"]))
    story.append(code_block('''{
  "tpa_auth_id": "HE-AUTH-2026-0072194",
  "decision": "APPROVED",
  "approved_amount_inr": 312500,
  "deduction_applied_inr": 24470,
  "deduction_basis": "Proportionate deduction per Clause 2.3, ratio 0.6667 applied to doctor fees, OT, anaesthesia, investigations, procedure package and nursing. Implants, pharmacy and ICU charges paid at actuals.",
  "approval_validity_hours": 72,
  "approval_timestamp": "2026-04-19T01:30:18+05:30",
  "remarks": "Cashless approved on revised terms. Patient-borne differential approx Rs. 24,470 to be collected at discharge."
}'''))

    out = os.path.join(OUT_DIR, "sample_accepted_packet_hdfc.pdf")
    build_pdf(out, story, title="Sample Accepted Packet - HDFC Ergo")
    print(f"  -> {out}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    make_irdai_generic()
    make_star_schema()
    make_hdfc_schema()
    make_bajaj_schema()
    make_sample_accepted_star()
    make_sample_accepted_hdfc()
    print("Done.")


if __name__ == "__main__":
    main()
