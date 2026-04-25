"""Generate 4 insurer policy wording PDFs for the Insurer Policy KB.

These are SYNTHETIC policy wordings that mirror real published policy structures.
Numbers and clauses are crafted so the demo cases produce the intended verdicts:

- Star Health Comprehensive: liberal room rent (no cap on Single Pvt Room) - Case 1 clean.
- HDFC Ergo Optima Secure: room category linked - Case 2 deluxe room triggers proportionate
  deduction because the policy entitlement is single private room.
- Bajaj Allianz Health Guard Gold: maternity benefit, 24 month waiting period - Case 3 admission
  is at 22m17d, just SHORT of waiting completion -> flag.
- Niva Bupa ReAssure: included for breadth (not used by demo cases directly).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak

from common import (
    make_styles, build_pdf, kv_table, data_table, insurer_letterhead,
    small_spacer
)


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "kb-insurancepolicykb")


def _section(s, title, paragraphs):
    out = [Paragraph(title, s["H2"])]
    for p in paragraphs:
        if isinstance(p, str):
            out.append(Paragraph(p, s["Body"]))
        else:
            out.append(p)
    return out


def _clause(s, num, heading, body):
    return [
        Paragraph(f"<b>{num}. {heading}</b>", s["H3"]),
        Paragraph(body, s["Body"]),
    ]


# ---------------- Star Health Comprehensive ---------------- #
def make_star_comprehensive():
    s = make_styles()
    story = []
    story += insurer_letterhead(
        "Star Health and Allied Insurance Co. Ltd.",
        "Star Comprehensive Insurance Policy - Master Policy Wording",
        "129"
    )
    story.append(Paragraph("UIN: SHAHLIP21211V042021 (Edition: April 2024)", s["SubTitle"]))
    story.append(small_spacer(6))

    story += _section(s, "Preamble", [
        "This document, along with the Schedule of Insurance and the Proposal Form, constitutes the "
        "contract of insurance between the Insured and Star Health and Allied Insurance Co. Ltd. "
        "This Policy provides the Insured Person with comprehensive health insurance cover for "
        "in-patient hospitalisation expenses, day care procedures, pre and post hospitalisation, "
        "domiciliary hospitalisation and other defined benefits, subject to the terms, conditions "
        "and exclusions set out herein."
    ])

    story += _clause(s, "1", "Definitions",
        "<b>1.1 Hospital</b> means any institution established for in-patient care and day care "
        "treatment of illness and/or injuries and which has been registered as a hospital with the "
        "local authorities under the Clinical Establishments (Registration and Regulation) Act, 2010 "
        "or under the enactments specified under Schedule of Section 56(1) of the said Act, OR has "
        "qualified Nursing staff and Medical Practitioners on duty 24x7, has at least 10 inpatient "
        "beds in towns less than 10 lakh population and 15 inpatient beds in all other places, has "
        "qualified medical practitioner(s) in charge round the clock, has a fully equipped operation "
        "theatre and maintains daily records of patients accessible to the Company.<br/><br/>"
        "<b>1.2 Sum Insured</b> means the maximum amount of cover available to the Insured Person "
        "during a Policy Year as specified in the Schedule.<br/><br/>"
        "<b>1.3 Pre-existing Disease (PED)</b> means any condition, ailment, injury or disease that "
        "is/are diagnosed by a physician within 48 months prior to the effective date of the policy "
        "issued by the insurer or its reinstatement, or for which medical advice or treatment was "
        "recommended by, or received from, a physician within 48 months prior to the effective date "
        "of the policy or its reinstatement."
    )

    story += _clause(s, "2", "Scope of Cover - In-patient Hospitalisation",
        "The Company shall indemnify Medical Expenses incurred by the Insured Person on Hospitalisation "
        "as an inpatient for a minimum continuous period of 24 hours for medically necessary treatment of "
        "Illness or Injury, including:<br/>"
        "(i) Room, boarding and nursing expenses;<br/>"
        "(ii) Intensive Care Unit (ICU) charges;<br/>"
        "(iii) Surgeon, Anaesthetist, Medical Practitioner, Consultants, Specialist fees;<br/>"
        "(iv) Anaesthesia, blood, oxygen, operation theatre charges, surgical appliances, "
        "medicines and drugs, diagnostic materials and X-ray, dialysis, chemotherapy, "
        "radiotherapy, cost of pacemaker, prosthesis/internal implants and any medical expenses "
        "incurred which is integral part of the treatment.<br/><br/>"
        "Coverage is subject to the Sum Insured specified in the Schedule and the sub-limits, "
        "exclusions and conditions specified in this Policy."
    )

    story += _clause(s, "3", "Room Rent and ICU Charges",
        "<b>3.1</b> The Company shall indemnify expenses incurred towards room rent up to the category "
        "of <b>Single Private Air-Conditioned Room</b>. There is <b>no separate per-day cap</b> on room "
        "rent or on ICU charges under this Policy.<br/><br/>"
        "<b>3.2</b> If the Insured Person opts for a room category higher than Single Private "
        "Air-Conditioned Room (such as Suite or above), the difference between the actual room rent "
        "and the entitled Single Private Room rent shall be borne by the Insured Person, and a "
        "<b>proportionate deduction</b> shall apply on associated charges (Doctor fees, OT, "
        "investigations) in the same ratio.<br/><br/>"
        "<b>3.3</b> Charges towards Intensive Care Unit (ICU/CCU/HDU) shall be payable at actuals "
        "with no separate sub-limit, irrespective of the room category chosen for non-ICU days."
    )

    story += _clause(s, "4", "Pre and Post Hospitalisation",
        "Medical expenses incurred during the <b>60 days immediately before</b> the date of "
        "Hospitalisation and <b>90 days immediately following</b> the date of discharge from the "
        "Hospital, in respect of the same Illness/Injury for which Hospitalisation was claimed, "
        "shall be reimbursed up to the limit of the Sum Insured, on a documented and reasonable basis."
    )

    story += _clause(s, "5", "Day Care Procedures",
        "Medical expenses incurred for treatment of Day Care procedures listed in Annexure A "
        "(540+ procedures), where such treatment is taken in a Hospital/Day Care Centre on an "
        "in-patient basis but does not require 24-hour hospitalisation due to advancement of "
        "technology, are payable. Procedures performed under local anaesthesia are NOT covered "
        "unless specifically listed."
    )

    story += _clause(s, "6", "Restoration of Sum Insured",
        "If the Sum Insured (including any accrued bonus) is utilised partially or fully due to a "
        "claim during the Policy Year, the Company shall <b>automatically restore 100% of the Base "
        "Sum Insured once during the Policy Year</b>. The restored Sum Insured can be used only "
        "for subsequent claims arising out of an unrelated illness/injury for the Insured Person. "
        "Restored amount cannot be carried forward to next policy year."
    )

    story += _clause(s, "7", "Waiting Periods",
        "<b>7.1 Initial Waiting Period:</b> 30 days from the policy commencement date for any "
        "illness, except for accidents.<br/><br/>"
        "<b>7.2 Pre-existing Diseases (PED):</b> Pre-existing diseases declared at the time of "
        "proposal and accepted by the Company shall be covered after a continuous coverage period "
        "of <b>36 months</b> with the Company.<br/><br/>"
        "<b>7.3 Specified Diseases / Surgeries (24-month waiting):</b> Treatment for the following "
        "is covered only after 24 months of continuous coverage: cataract; benign prostatic "
        "hypertrophy; hernia of all types; hydrocele; varicose veins/ulcers; congenital internal "
        "diseases; fistula in anus, piles; sinusitis and related disorders; gall bladder and "
        "pancreatic stones; gastric/duodenal ulcer; surgery on tonsils and adenoids; surgery on all "
        "internal/external benign tumours, cysts; deviated nasal septum; arthritis, gout and "
        "rheumatism; calculus diseases; surgery for prolapsed inter-vertebral disc; joint "
        "replacements; chronic kidney disease.<br/><br/>"
        "<b>7.4 Maternity Benefit:</b> Not covered under the Star Comprehensive base wording (where "
        "applicable, an optional rider applies; refer to Annexure)."
    )

    story += _clause(s, "8", "Permanent Exclusions",
        "The Company shall not be liable for any claim arising out of:<br/>"
        "(a) Treatment for any condition for which the Insured Person sought medical advice or "
        "treatment that was not declared in the proposal form (Non-Disclosure);<br/>"
        "(b) Self-inflicted injury, suicide or attempted suicide;<br/>"
        "(c) Treatment of alcoholism, drug or substance abuse and any addictive condition;<br/>"
        "(d) Cosmetic or aesthetic treatments, including hair transplant;<br/>"
        "(e) Sterility, infertility, sub-fertility, assisted conception (IVF, etc.);<br/>"
        "(f) Sex change or treatment which results from or is in any way related to sex change;<br/>"
        "(g) Items of personal comfort and convenience including but not limited to TV, telephone "
        "charges, attendant charges (where not part of nursing), dietary supplements unless "
        "prescribed and integral to the treatment, toiletries, baby food."
    )

    story += _clause(s, "9", "Co-payment",
        "For Insured Persons whose age at the time of proposal is below 60 years, NO co-payment "
        "shall apply. For Insured Persons aged 60 years and above at the time of proposal, a "
        "co-payment of 20% shall apply on every admissible claim. Co-payment is the deduction the "
        "Insured Person bears out of pocket; the balance is paid by the Company."
    )

    story += _clause(s, "10", "Cashless Claim Procedure",
        "(a) Submit the cashless authorisation form to the network hospital at least 72 hours before "
        "planned admission, or within 24 hours of emergency admission.<br/>"
        "(b) The hospital shall forward the form along with proof of admission, treatment plan, "
        "estimated cost and medical reports to the TPA / Insurer.<br/>"
        "(c) The TPA shall respond with approval/query/denial within 6 hours during business hours "
        "(approval not later than 30 minutes for emergencies).<br/>"
        "(d) The Insurer's authorisation is binding only to the extent of the policy terms; "
        "non-payable items shall be borne by the Insured."
    )

    story += _clause(s, "11", "Annexure - Non-Payable / Non-Medical Expenses (extract from IRDAI list)",
        "The following are not payable as part of any claim. The Insured Person shall settle "
        "directly with the hospital:<br/>"
        "1. Toiletries, hygiene products, cosmetics.<br/>"
        "2. Telephone, television, internet charges, food charges for attendants beyond what is "
        "essential for the patient.<br/>"
        "3. Personal comfort items: slippers, gowns, toiletries kit, room service charges.<br/>"
        "4. Stationery, registration, admission, MRD/medical record charges (where charged "
        "separately as administrative).<br/>"
        "5. Documentation/photocopying, discharge summary preparation charges (where charged "
        "separately).<br/>"
        "6. Service charges, surcharges, miscellaneous charges not part of clinical care.<br/>"
        "Note: where the hospital has bundled some of the above into a single procedure package "
        "rate, they may be admissible as part of the package. Itemised non-medical lines shall be "
        "excluded."
    )

    out = os.path.join(OUT_DIR, "star_comprehensive_policy.pdf")
    build_pdf(out, story, title="Star Comprehensive - Master Policy Wording")
    print(f"  -> {out}")


# ---------------- HDFC Ergo Optima Secure ---------------- #
def make_hdfc_ergo_optima_secure():
    s = make_styles()
    story = []
    story += insurer_letterhead(
        "HDFC ERGO General Insurance Co. Ltd.",
        "Optima Secure - Master Policy Wording",
        "146"
    )
    story.append(Paragraph("UIN: HDFHLIP21477V032021 (Edition: 2024)", s["SubTitle"]))
    story.append(small_spacer(6))

    story += _section(s, "Preamble", [
        "Optima Secure is a comprehensive indemnity health policy that combines a base Sum Insured "
        "with three benefit multipliers - Secure Benefit, Plus Benefit and Restore Benefit - so "
        "that the effective cover available to the Insured Person is materially higher than the base "
        "Sum Insured. This document along with the Schedule of Insurance constitutes the contract "
        "between the Insured and the Company."
    ])

    story += _clause(s, "1", "Sum Insured Mechanics",
        "<b>1.1 Base Sum Insured (BSI):</b> Selected at proposal stage. "
        "<b>1.2 Secure Benefit:</b> An additional 100% of the BSI is automatically added from Day "
        "1 of the policy and is available for use on any admissible claim, in the same Policy Year. "
        "Effective Total Sum Insured at policy inception is therefore 2 x BSI.<br/><br/>"
        "<b>1.3 Plus Benefit:</b> An additional 50% of BSI is added at the end of every claim-free "
        "policy year, capped at 100% of BSI accumulation, regardless of claims. Plus Benefit is "
        "non-resetting.<br/><br/>"
        "<b>1.4 Restore Benefit:</b> If the Sum Insured (including Secure and Plus benefits) is "
        "utilised partially or fully due to a claim, 100% of the BSI is automatically restored once "
        "during the Policy Year. The restored amount can be used for any subsequent claim "
        "(related or unrelated) for the same or any other Insured Person."
    )

    story += _clause(s, "2", "Room Rent / Hospital Accommodation",
        "<b>2.1</b> There is no separate per-day rupee cap on Room Rent under this Policy.<br/><br/>"
        "<b>2.2 Room Category Entitlement:</b> The Insured Person is entitled to a "
        "<b>Single Private Room</b> as the standard category under this Policy.<br/><br/>"
        "<b>2.3 Higher Category Room - Proportionate Deduction:</b> If the Insured Person occupies "
        "a room category that is higher than the entitled Single Private Room (such as Deluxe Room, "
        "Suite, Super Deluxe), then a <b>proportionate deduction shall be applied on the associated "
        "variable charges</b> in the ratio of (Eligible Single Private Room rent of the hospital) "
        "to (Actual Room Rent charged). Variable charges include: Doctor / Surgeon / Consultant "
        "fees, OT charges, Anaesthesia, Investigations, Procedure / Package charges and Nursing "
        "charges.<br/><br/>"
        "<b>2.4 ICU Charges:</b> Payable at actuals with no sub-limit. Proportionate deduction "
        "does NOT apply on ICU days.<br/><br/>"
        "<b>2.5 Implants and Pharmacy:</b> Cost of implants (stents, prostheses) and itemised "
        "pharmacy are NOT subject to proportionate deduction."
    )

    story += _clause(s, "3", "Pre and Post Hospitalisation",
        "Medical expenses incurred during the <b>60 days immediately preceding</b> the date of "
        "Hospitalisation and <b>180 days immediately following</b> the date of discharge are "
        "covered up to the available Sum Insured."
    )

    story += _clause(s, "4", "Day Care Procedures",
        "All Day Care Procedures, including but not limited to those listed in Annexure A, are "
        "covered. There is no separate list cap; any procedure that requires hospitalisation but "
        "for less than 24 hours due to technological advancement is payable."
    )

    story += _clause(s, "5", "Waiting Periods",
        "<b>5.1 Initial Waiting:</b> 30 days for any illness (accidents excluded).<br/>"
        "<b>5.2 Pre-existing Diseases:</b> 36 months continuous coverage.<br/>"
        "<b>5.3 Specified Illnesses / Surgeries:</b> 24 months continuous coverage for cataract, "
        "hernia, hydrocele, fistula, piles, gall stones, kidney stones, joint replacements, ENT "
        "surgeries, varicose veins, sinusitis, internal benign tumours, etc.<br/>"
        "<b>5.4 Maternity:</b> Not covered under base Optima Secure (rider available)."
    )

    story += _clause(s, "6", "Permanent Exclusions",
        "(a) Cosmetic or aesthetic treatments;<br/>"
        "(b) Investigations not directly related to the admitting diagnosis;<br/>"
        "(c) Hospitalisation primarily for diagnostic purposes without active treatment;<br/>"
        "(d) Items of personal comfort: telephone, TV, attendant comforts, hygiene kits, hospital "
        "registration charges, service charges, MRD documentation charges where billed separately;<br/>"
        "(e) Treatment of alcohol/drug abuse, self-inflicted injury, war / nuclear risks."
    )

    story += _clause(s, "7", "No Co-payment",
        "There is NO co-payment under this Policy for any age band, except where specifically "
        "opted as a discount option in the proposal form."
    )

    story += _clause(s, "8", "Cumulative / Cashless Procedure",
        "(a) For planned hospitalisation, the cashless authorisation form shall be submitted to "
        "the TPA at least 48 hours before admission.<br/>"
        "(b) For emergency admission, intimation must reach the TPA within 24 hours.<br/>"
        "(c) Authorisation is granted within 4 hours of receipt of complete documentation. "
        "Final discharge approval within 4 hours of submission of discharge summary and final bill."
    )

    out = os.path.join(OUT_DIR, "hdfc_ergo_optima_secure_policy.pdf")
    build_pdf(out, story, title="HDFC Ergo Optima Secure - Master Policy Wording")
    print(f"  -> {out}")


# ---------------- Bajaj Allianz Health Guard - Gold ---------------- #
def make_bajaj_health_guard():
    s = make_styles()
    story = []
    story += insurer_letterhead(
        "Bajaj Allianz General Insurance Co. Ltd.",
        "Health Guard (Gold Variant) - Master Policy Wording",
        "113"
    )
    story.append(Paragraph("UIN: BAJHLIP21015V032021 (Edition: April 2025)", s["SubTitle"]))
    story.append(small_spacer(6))

    story += _section(s, "Preamble", [
        "Health Guard is a comprehensive family floater health insurance policy. The Gold variant "
        "provides enhanced sub-limits, maternity benefit and new-born baby cover compared to the "
        "Silver variant. This document, along with the Schedule of Insurance, constitutes the "
        "contract."
    ])

    story += _clause(s, "1", "Sum Insured",
        "Family floater Sum Insured options: Rs. 3,00,000 / Rs. 5,00,000 / Rs. 7,50,000 / "
        "Rs. 10,00,000 / Rs. 15,00,000 / Rs. 25,00,000 / Rs. 50,00,000. The Sum Insured is "
        "available on a floater basis to all Insured Persons named in the Schedule, in aggregate."
    )

    story += _clause(s, "2", "Room Rent and ICU - Sub-limits",
        "<b>2.1 Room Rent:</b> The Company shall indemnify Room Rent expenses up to <b>1% of the "
        "Sum Insured per day</b>, subject to the entitled category being Single Private "
        "Air-Conditioned Room.<br/><br/>"
        "<b>2.2 ICU Charges:</b> ICU/CCU/HDU charges are indemnified up to <b>2% of the Sum Insured "
        "per day</b>.<br/><br/>"
        "<b>2.3 Excess over Sub-limit:</b> Where the actual room rent or ICU charge exceeds the "
        "above sub-limit, the excess shall be borne by the Insured Person AND a <b>proportionate "
        "deduction shall be applied on associated variable charges</b> (Surgeon fees, OT, "
        "Anaesthesia, Consultant fees, Investigations) in the ratio of (Sub-limit eligible) to "
        "(Actual)."
    )

    story += _clause(s, "3", "Pre and Post Hospitalisation",
        "Pre-hospitalisation expenses for the <b>60 days</b> preceding admission and "
        "post-hospitalisation expenses for the <b>90 days</b> after discharge are covered, "
        "subject to the available Sum Insured."
    )

    story += _clause(s, "4", "Day Care Procedures",
        "<b>150 listed Day Care Procedures</b> are covered (refer to Annexure I). Procedures not "
        "in the list are excluded unless they qualify as full inpatient hospitalisation (>24 hours)."
    )

    story += _clause(s, "5", "Maternity Benefit (Gold variant)",
        "<b>5.1 Coverage:</b> The Company shall indemnify the medical expenses incurred for delivery "
        "(including caesarean section), lawful medical termination of pregnancy and treatment of "
        "complications arising during childbirth, subject to the limits set out below:<br/>"
        "&nbsp;&nbsp;(a) <b>Normal delivery: up to Rs. 50,000 per delivery</b>;<br/>"
        "&nbsp;&nbsp;(b) <b>Caesarean delivery: up to Rs. 75,000 per delivery</b>.<br/><br/>"
        "<b>5.2 Waiting Period:</b> Maternity expenses are payable only after the Insured Person "
        "has had <b>continuous coverage of 24 months under this Policy</b> with the Company. The "
        "24 months shall be calculated from the original policy inception date, provided the policy "
        "has been continuously renewed without break.<br/><br/>"
        "<b>5.3 Number of Deliveries:</b> Limited to first two deliveries during the lifetime of "
        "the Insured Person under this Policy.<br/><br/>"
        "<b>5.4 New-born Baby:</b> Medical expenses for the new-born baby from birth up to 90 days "
        "of age, covered up to the maternity benefit limit, only if the maternity claim is "
        "admissible under this Policy."
    )

    story += _clause(s, "6", "Other Waiting Periods",
        "<b>6.1 Initial Waiting:</b> 30 days for all illness except accidents.<br/>"
        "<b>6.2 Pre-existing Diseases:</b> 36 months of continuous coverage.<br/>"
        "<b>6.3 Specific Illnesses/Surgeries:</b> 24 months for cataract, hernia, hydrocele, gall "
        "stones, kidney stones, fistula, piles, sinusitis, joint replacements, surgery for "
        "prolapsed intervertebral disc, knee/hip replacement, cardiomyopathy, internal congenital "
        "anomalies."
    )

    story += _clause(s, "7", "Cumulative Bonus",
        "10% increase in Sum Insured for each claim-free policy year, up to a maximum of 100% of "
        "the Base Sum Insured. Cumulative Bonus is forfeited in the year of claim by 10% (down to a "
        "minimum of 0%)."
    )

    story += _clause(s, "8", "Co-payment",
        "No co-payment for Insured Persons aged below 60 years at the time of proposal. For "
        "Insured Persons aged 60 years and above, a co-payment of 20% shall apply on each "
        "admissible claim."
    )

    story += _clause(s, "9", "Permanent Exclusions",
        "(a) Pre-existing diseases not declared at proposal stage;<br/>"
        "(b) Cosmetic surgery, weight-loss treatments, infertility treatment;<br/>"
        "(c) Self-inflicted injury, treatment of alcohol/drug abuse;<br/>"
        "(d) Items of personal comfort: TV, telephone, attendant comforts, baby food (except where "
        "part of admissible maternity), toiletries, slippers, gowns;<br/>"
        "(e) Charges for documentation, registration, MRD where billed separately."
    )

    story += _clause(s, "10", "Cashless Claim Procedure",
        "(a) Pre-authorisation form to be submitted at least 48 hours before planned hospitalisation, "
        "or within 24 hours of emergency admission.<br/>"
        "(b) Network hospital list and TPA contact details are available at "
        "www.bajajallianz.com.<br/>"
        "(c) Authorisation typically within 6 hours of receipt of complete documents."
    )

    out = os.path.join(OUT_DIR, "bajaj_allianz_health_guard_policy.pdf")
    build_pdf(out, story, title="Bajaj Allianz Health Guard - Master Policy Wording")
    print(f"  -> {out}")


# ---------------- Niva Bupa ReAssure ---------------- #
def make_niva_bupa_reassure():
    s = make_styles()
    story = []
    story += insurer_letterhead(
        "Niva Bupa Health Insurance Co. Ltd.",
        "ReAssure 2.0 - Master Policy Wording",
        "145"
    )
    story.append(Paragraph("UIN: NBHHLIP22156V022122 (Edition: 2024)", s["SubTitle"]))
    story.append(small_spacer(6))

    story += _section(s, "Preamble", [
        "ReAssure 2.0 provides comprehensive indemnity health insurance with industry-first "
        "benefits including unlimited Sum Insured restoration (ReAssure benefit), no claim-based "
        "loading, and a Booster+ benefit that carries forward unutilised Sum Insured. This document "
        "along with the Schedule constitutes the contract."
    ])

    story += _clause(s, "1", "Sum Insured and Benefits",
        "<b>1.1 Base Sum Insured:</b> As per Schedule.<br/>"
        "<b>1.2 ReAssure Benefit:</b> 100% of Base Sum Insured restored upon any claim during the "
        "policy year. Restoration applies <b>unlimited times</b> within the policy year for any "
        "subsequent unrelated illness/injury for the Insured Person or any family floater member.<br/>"
        "<b>1.3 Booster+ Benefit:</b> Unutilised Base Sum Insured carries forward to the next "
        "policy year, capped at 10x base SI accumulation."
    )

    story += _clause(s, "2", "Room Rent",
        "Single Private Room category, no rupee per-day cap. Suite or above category attracts "
        "proportionate deduction on variable charges in the ratio of (Single Private Room rent) "
        "to (Actual room rent)."
    )

    story += _clause(s, "3", "Waiting Periods",
        "Initial: 30 days. PED: 36 months continuous coverage. Specified illnesses: 24 months. "
        "Maternity: 24 months (only on plans where maternity is opted)."
    )

    story += _clause(s, "4", "Permanent Exclusions",
        "Standard list aligned with IRDAI: cosmetic, infertility, items of personal comfort, "
        "war/nuclear, self-inflicted, alcohol/drug abuse, congenital external anomalies."
    )

    story += _clause(s, "5", "Cashless and Claim Procedure",
        "Cashless authorisation through Niva Bupa's network hospitals, processed within 60 minutes "
        "of complete documentation submission for emergencies and 4 hours for planned admissions."
    )

    out = os.path.join(OUT_DIR, "niva_bupa_reassure_policy.pdf")
    build_pdf(out, story, title="Niva Bupa ReAssure - Master Policy Wording")
    print(f"  -> {out}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    make_star_comprehensive()
    make_hdfc_ergo_optima_secure()
    make_bajaj_health_guard()
    make_niva_bupa_reassure()
    print("Done.")


if __name__ == "__main__":
    main()
