"""Patient episode data for all 3 demo cases."""

CASES = {
    "case-01-appendectomy": {
        "case_label": "Case 01 - Acute Appendicitis / Laparoscopic Appendectomy",
        "demo_intent": "Clean green-path case. Should pass with high confidence.",
        "patient": {
            "name": "Rajesh Kumar Sharma",
            "age": 34,
            "gender": "M",
            "mrn": "MH-BLR-2026-0048291",
            "uhid": "UH-2026-04-228491",
            "address_full": "Flat 304, Brigade Meadows, Kanakapura Road, Bengaluru, Karnataka - 560082",
            "address_city": "Bengaluru",
            "phone": "+91-98452-71839",
            "id_proof_type": "Aadhaar",
            "id_proof_number": "XXXX-XXXX-7421",
            "dob": "1991-08-14",
            "blood_group": "B+",
        },
        "policy": {
            "insurer_name": "Star Health and Allied Insurance Co. Ltd.",
            "insurer_short": "Star Health",
            "plan_name": "Star Comprehensive Insurance Policy",
            "policy_number": "P/161118/01/2025/004829",
            "policy_holder": "Rajesh Kumar Sharma",
            "sum_insured_inr": 500000,
            "policy_start": "2023-09-01",
            "policy_end": "2026-08-31",
            "policy_type": "Individual",
            "tpa_name": "Medi Assist Healthcare Services",
            "tpa_id": "MA-IP-25-074829",
        },
        "hospital": {
            "name": "Manipal Hospital",
            "branch": "HAL Old Airport Road",
            "address": "98, HAL Old Airport Road, Bengaluru, Karnataka - 560017",
            "phone": "+91-80-2502-4444",
            "email": "info.bgr@manipalhospitals.com",
            "registration_no": "KA/HOSP/2002/0438",
            "rohini_id": "8900080099231",
        },
        "admission": {
            "admission_date": "2026-04-22",
            "admission_time": "11:42",
            "discharge_date": "2026-04-24",
            "discharge_time": "16:15",
            "room_category": "Semi-private (Twin Sharing)",
            "room_number": "412-B",
            "admission_type": "Emergency",
            "consultant": "Dr. Vivek Ananthakrishnan, MS, FRCS (General & Laparoscopic Surgery), Reg No: KMC-44872",
            "anaesthetist": "Dr. Lakshmi Narayanan, MD (Anaesthesiology), Reg No: KMC-39012",
        },
        "clinical": {
            "chief_complaint": (
                "Patient presented to ER on 22-Apr-2026 at 10:15 hrs with sudden-onset severe pain "
                "in the right iliac fossa for the last 8 hours, associated with two episodes of "
                "non-bilious vomiting, anorexia and low-grade fever (101 F)."
            ),
            "history": (
                "No significant past medical or surgical history. Non-diabetic, non-hypertensive. "
                "Non-smoker, occasional alcohol use. No drug allergies. No previous abdominal surgeries."
            ),
            "examination": (
                "On admission: Pulse 102/min, BP 128/84 mmHg, Temp 100.6 F, SpO2 99% on room air. "
                "Abdomen: tenderness with guarding at McBurney's point. Rovsing sign positive. "
                "Psoas sign positive. Bowel sounds present but reduced."
            ),
            "investigations": [
                ("CBC", "WBC 14,800/cumm with 84% neutrophils; Hb 14.2 g/dL; Platelets 2.4 lakhs"),
                ("CRP", "78 mg/L (raised)"),
                ("S. Electrolytes", "Na 138, K 4.1, Cl 101 mmol/L - within normal limits"),
                ("RFT", "Urea 24, Creatinine 0.9 mg/dL - normal"),
                ("LFT", "Within normal limits"),
                ("Coagulation profile", "PT 12.4 sec, INR 1.0, aPTT 28 sec - normal"),
                ("USG abdomen and pelvis", "Non-compressible blind-ending tubular structure 9.4 mm in diameter at the right iliac fossa with surrounding fat stranding. Findings consistent with acute appendicitis. No collection."),
                ("ECG", "Normal sinus rhythm, rate 96/min"),
                ("Chest X-ray PA view", "Lung fields clear, no air under diaphragm"),
            ],
            "diagnosis_primary": "Acute Appendicitis",
            "icd10_primary": "K35.80",
            "diagnosis_secondary": [],
            "procedure_primary": "Laparoscopic Appendectomy",
            "ppn_code": "PPN-GS-0142",
            "operative_notes": (
                "Under general anaesthesia, patient placed in supine position. Pneumoperitoneum "
                "created via Veress needle technique. Three-port laparoscopic approach (10mm "
                "umbilical, 5mm suprapubic, 5mm left iliac fossa). Appendix identified, found to be "
                "inflamed, oedematous and turgid with fibrinous exudate. No perforation. "
                "Mesoappendix divided using harmonic scalpel. Base of appendix secured with "
                "endoloops x 2. Appendix transected and retrieved through 10mm port in endobag. "
                "Peritoneal lavage with warm saline. Haemostasis confirmed. Ports closed in layers. "
                "Sterile dressing applied. Specimen sent for histopathology."
            ),
            "post_op": (
                "Post-operative course was uneventful. Patient was started on oral sips after 6 "
                "hours and progressed to soft diet on POD 1. Ambulated from POD 1. Pain managed "
                "with IV Paracetamol and oral analgesics. Wound clean and dry on POD 2. "
                "Vitals remained stable throughout."
            ),
            "histopathology": "Acutely inflamed appendix with neutrophilic infiltrate of muscularis. No malignancy. Margins free.",
            "condition_at_discharge": "Stable. Afebrile. Tolerating oral feeds. Wounds healthy.",
            "medications_at_discharge": [
                ("Tab. Augmentin 625mg", "1 tab", "TID (1-1-1)", "5 days"),
                ("Tab. Pantoprazole 40mg", "1 tab", "OD before breakfast", "5 days"),
                ("Tab. Paracetamol 650mg", "1 tab", "TID SOS for pain", "5 days"),
                ("Tab. Drotaverine 80mg", "1 tab", "BD SOS for spasm", "3 days"),
                ("Syp. Cremaffin", "15 ml", "HS", "5 days"),
            ],
            "follow_up": "Review in OPD on 30-Apr-2026 with Dr. Vivek Ananthakrishnan. Suture removal on POD 7. Avoid heavy lifting for 4 weeks. Dietary advice: light, easily digestible diet for 5-7 days.",
        },
        "bill": {
            "bill_number": "MH-BLR-IP-2026-088112",
            "bill_date": "2026-04-24",
            "line_items": [
                # (category, description, qty, rate, amount, date)
                ("Room Rent", "Semi-private room (twin sharing) - 2 nights @ Rs 4,500/night", 2, 4500, 9000, "2026-04-22"),
                ("Doctor Fees", "Surgeon fee - Laparoscopic Appendectomy (Dr. Vivek Ananthakrishnan)", 1, 22000, 22000, "2026-04-22"),
                ("Doctor Fees", "Anaesthetist fee (Dr. Lakshmi Narayanan)", 1, 6500, 6500, "2026-04-22"),
                ("Doctor Fees", "Consultant visit charges (2 visits)", 2, 800, 1600, "2026-04-23"),
                ("Procedure", "OT Charges - Laparoscopic Appendectomy package", 1, 18500, 18500, "2026-04-22"),
                ("Procedure", "OT consumables (sutures, endoloops, harmonic blade)", 1, 6800, 6800, "2026-04-22"),
                ("Investigation", "CBC + ESR + CRP", 1, 850, 850, "2026-04-22"),
                ("Investigation", "Serum Electrolytes + RFT + LFT", 1, 1200, 1200, "2026-04-22"),
                ("Investigation", "Coagulation profile (PT/INR/aPTT)", 1, 950, 950, "2026-04-22"),
                ("Investigation", "USG Abdomen and Pelvis", 1, 1800, 1800, "2026-04-22"),
                ("Investigation", "ECG + Chest X-ray PA view", 1, 600, 600, "2026-04-22"),
                ("Investigation", "Histopathology - appendix specimen", 1, 1500, 1500, "2026-04-23"),
                ("Medicines", "IV antibiotics (Inj. Cefoperazone-Sulbactam x 2 days)", 4, 420, 1680, "2026-04-23"),
                ("Medicines", "IV Paracetamol, Pantoprazole, Ondansetron", 1, 1240, 1240, "2026-04-23"),
                ("Medicines", "IV Fluids (NS, RL) and infusion sets", 1, 850, 850, "2026-04-23"),
                ("Medicines", "Oral medications (post-op)", 1, 480, 480, "2026-04-24"),
                ("Consumables", "Disposables, gloves, surgical drapes", 1, 1850, 1850, "2026-04-22"),
                ("Consumables", "Personal hygiene kit, slippers, gown", 1, 950, 950, "2026-04-22"),
                ("Consumables", "Crepe bandage, dressing material", 1, 320, 320, "2026-04-23"),
                ("Other", "Nursing charges (per day x 2)", 2, 1200, 2400, "2026-04-23"),
                ("Other", "Admission and registration charges", 1, 1500, 1500, "2026-04-22"),
                ("Other", "Discharge summary and documentation", 1, 750, 750, "2026-04-24"),
                ("Other", "Pharmacy take-home medications", 1, 680, 680, "2026-04-24"),
            ],
        },
        "prescription": {
            "rx_number": "MH-BLR-RX-2026-088112",
            "items": [
                ("Tab. Augmentin 625mg (Amoxicillin + Clavulanic acid)", "1-1-1 after food", "5 days", "Continue full course even if feeling better"),
                ("Tab. Pantoprazole 40mg", "1-0-0 before breakfast", "5 days", "On empty stomach, 30 min before food"),
                ("Tab. Paracetamol 650mg", "1 tab TID SOS for pain", "5 days", "Maximum 4 tabs in 24 hours"),
                ("Tab. Drotaverine 80mg", "1-0-1 SOS for spasm", "3 days", "Stop if no spasm"),
                ("Syp. Cremaffin Plus", "15 ml HS", "5 days", "For constipation prevention"),
            ],
        },
    },

    "case-02-angioplasty": {
        "case_label": "Case 02 - Acute Anterior Wall STEMI / Primary PCI",
        "demo_intent": "Expensive case with room-rent sub-limit breach. Should trigger partial coverage verdict.",
        "patient": {
            "name": "Suresh Krishnamurthy Iyer",
            "age": 58,
            "gender": "M",
            "mrn": "AH-CHN-2026-0091847",
            "uhid": "AHC-2026-04-091847",
            "address_full": "B-12, Lakshmi Apartments, T. Nagar, Chennai, Tamil Nadu - 600017",
            "address_city": "Chennai",
            "phone": "+91-94440-83217",
            "id_proof_type": "PAN",
            "id_proof_number": "XXXXX9821K",
            "dob": "1967-11-03",
            "blood_group": "O+",
        },
        "policy": {
            "insurer_name": "HDFC ERGO General Insurance Co. Ltd.",
            "insurer_short": "HDFC Ergo",
            "plan_name": "Optima Secure",
            "policy_number": "2950-2024-9847-1102",
            "policy_holder": "Suresh Krishnamurthy Iyer",
            "sum_insured_inr": 1000000,
            "policy_start": "2022-03-15",
            "policy_end": "2026-03-14",
            "policy_type": "Individual",
            "tpa_name": "HDFC Ergo Health (in-house TPA)",
            "tpa_id": "HE-IP-26-0098471",
            "note": "Policy renewed 15-Mar-2026 - 4th continuous year. PED waiting period (Hypertension declared at inception) completed.",
        },
        "hospital": {
            "name": "Apollo Hospitals",
            "branch": "Greams Road",
            "address": "21, Greams Lane, Off Greams Road, Chennai, Tamil Nadu - 600006",
            "phone": "+91-44-2829-3333",
            "email": "enquiry_chn@apollohospitals.com",
            "registration_no": "TN/HOSP/1983/0012",
            "rohini_id": "8900080011245",
        },
        "admission": {
            "admission_date": "2026-04-18",
            "admission_time": "23:18",
            "discharge_date": "2026-04-21",
            "discharge_time": "11:30",
            "room_category": "Cardiac ICU (1 night) + Deluxe Single Room (2 nights)",
            "room_number": "CICU-7 then 814",
            "admission_type": "Emergency (admitted via ER)",
            "consultant": "Dr. Aravind Sundararajan, MD, DM (Cardiology), FACC, Reg No: TNMC-21847",
            "interventionalist": "Dr. Aravind Sundararajan",
            "anaesthetist": "Dr. Karthik Subramanian, MD (Anaesthesiology, Cath Lab support)",
        },
        "clinical": {
            "chief_complaint": (
                "Patient brought to ER at 23:05 hrs on 18-Apr-2026 with sudden onset severe "
                "retrosternal chest pain radiating to left arm and jaw, associated with "
                "diaphoresis and dyspnoea, of 90 minutes duration. Pain not relieved by sublingual "
                "GTN administered by family."
            ),
            "history": (
                "Known hypertensive on Tab. Telmisartan 40mg OD for 6 years (declared and accepted "
                "at policy inception). Newly diagnosed Type 2 Diabetes Mellitus 8 months ago, on "
                "Tab. Metformin 500mg BD. Strong family history of premature CAD (father had MI at 60). "
                "Smoker - 15 pack-years, quit 2 years ago. Sedentary lifestyle."
            ),
            "examination": (
                "On admission: GCS 15/15, anxious, diaphoretic. Pulse 108/min regular, BP 92/68 mmHg, "
                "RR 24/min, SpO2 94% on room air, Temp afebrile. JVP not raised. CVS: S1 S2 normal, "
                "no murmurs, no S3. Chest: bibasal fine crepitations. Abdomen soft. CNS no focal deficit."
            ),
            "investigations": [
                ("ECG (on arrival)", "Sinus tachycardia 108/min, ST elevation 4mm in V1-V4, reciprocal ST depression in II, III, aVF. Diagnosis: Acute Anterior Wall STEMI"),
                ("Cardiac biomarkers", "Trop-I: 14.8 ng/mL (elevated, normal <0.04); CK-MB: 78 U/L"),
                ("CBC", "Hb 13.4, WBC 11,200, Platelets 2.1 lakhs"),
                ("RFT", "Urea 38, Creatinine 1.1 mg/dL"),
                ("LFT + Lipid profile", "LDL 168 mg/dL (high), HDL 32, TG 218, Total cholesterol 248"),
                ("HbA1c", "8.2% (poorly controlled DM)"),
                ("Coagulation profile", "PT 13.1, INR 1.04, aPTT 30 sec"),
                ("Echo (bedside)", "LV anterior wall hypokinesia, EF 38%. No MR/AR. No effusion."),
                ("Chest X-ray", "Mild pulmonary congestion, no consolidation"),
                ("Coronary angiogram (24-Apr OT)", "100% thrombotic occlusion of proximal LAD. RCA: 30% stenosis. LCX: minor luminal irregularities. Left dominant circulation."),
            ],
            "diagnosis_primary": "Acute ST-Elevation Myocardial Infarction (Anterior Wall) - Killip Class II",
            "icd10_primary": "I21.09",
            "diagnosis_secondary": [
                ("Triple vessel coronary artery disease", "I25.10"),
                ("Type 2 Diabetes Mellitus with poor glycaemic control", "E11.9"),
                ("Essential Hypertension", "I10"),
                ("Dyslipidaemia", "E78.5"),
            ],
            "procedure_primary": "Primary Percutaneous Coronary Intervention (PCI) with Drug-Eluting Stent to Proximal LAD",
            "ppn_code": "PPN-CARD-0218",
            "operative_notes": (
                "Door-to-balloon time: 47 minutes. Right radial access obtained. Coronary angiogram "
                "as above. Decision: Primary PCI to culprit lesion (proximal LAD). 6F EBU 3.5 guide "
                "catheter engaged. Lesion crossed with Sion Blue wire. Pre-dilatation with 2.5x12mm "
                "NC balloon at 12 atm. TIMI flow restored to grade 2. Drug-eluting stent (Xience "
                "Sierra 3.5x23mm) deployed at 14 atm covering proximal LAD. Post-dilatation with "
                "3.5x12mm NC balloon at 18 atm. Final TIMI 3 flow. No dissection, no perforation. "
                "Radial sheath removed, TR-band applied. Patient shifted to CICU."
            ),
            "post_op": (
                "Patient monitored in CICU x 24 hours. Loaded with Aspirin 325mg + Clopidogrel 600mg "
                "+ Atorvastatin 80mg pre-procedure. Started on dual antiplatelet therapy (DAPT). "
                "Day 1: hemodynamically stable, transferred to deluxe ward at family request "
                "(deluxe single room, with ATTENDANT BED facility - higher than entitled category). "
                "Day 2-3: ambulated, cardiac rehab counselling, dietary counselling, diabetic "
                "counselling. Repeat Echo: EF improved to 45%."
            ),
            "condition_at_discharge": "Stable. Chest pain free. Vitals stable. Ambulating independently.",
            "medications_at_discharge": [
                ("Tab. Aspirin 75mg", "1 tab", "OD after lunch", "Lifelong"),
                ("Tab. Ticagrelor 90mg", "1 tab", "BD", "12 months minimum"),
                ("Tab. Atorvastatin 40mg", "1 tab", "OD HS", "Lifelong"),
                ("Tab. Metoprolol Succinate 50mg", "1 tab", "OD", "Continue"),
                ("Tab. Ramipril 5mg", "1 tab", "OD", "Continue"),
                ("Tab. Pantoprazole 40mg", "1 tab", "OD before breakfast", "30 days"),
                ("Tab. Metformin 500mg", "1 tab", "BD", "Continue"),
                ("Tab. Glimepiride 1mg", "1 tab", "OD before breakfast", "Continue"),
                ("Tab. Trimetazidine 35mg MR", "1 tab", "BD", "30 days"),
            ],
            "follow_up": "Review with Dr. Aravind Sundararajan in 1 week with repeat Echo. Cardiac rehab Phase 2 (outpatient) starting 28-Apr-2026. Strict glycaemic control. Follow DAPT for 12 months minimum. ED if chest pain.",
        },
        "bill": {
            "bill_number": "AH-CHN-IP-2026-0918474",
            "bill_date": "2026-04-21",
            "line_items": [
                ("Room Rent", "Cardiac ICU - 1 night @ Rs 18,000/night", 1, 18000, 18000, "2026-04-18"),
                ("Room Rent", "Deluxe Single Room - 2 nights @ Rs 12,000/night", 2, 12000, 24000, "2026-04-19"),
                ("Procedure", "Cath Lab charges - Primary PCI procedure package", 1, 65000, 65000, "2026-04-19"),
                ("Procedure", "Drug-Eluting Stent (Xience Sierra 3.5x23mm) - implant", 1, 95000, 95000, "2026-04-19"),
                ("Procedure", "Coronary guide wires, balloons, guide catheter", 1, 28500, 28500, "2026-04-19"),
                ("Procedure", "Contrast dye and consumables", 1, 12000, 12000, "2026-04-19"),
                ("Doctor Fees", "Cardiologist / Interventionalist fee (Dr. Aravind Sundararajan)", 1, 45000, 45000, "2026-04-19"),
                ("Doctor Fees", "Anaesthetist / Cath Lab support fee", 1, 8500, 8500, "2026-04-19"),
                ("Doctor Fees", "Consultant visit charges (3 visits @ Rs 1,500)", 3, 1500, 4500, "2026-04-21"),
                ("Investigation", "ECG (5 episodes)", 5, 350, 1750, "2026-04-19"),
                ("Investigation", "Cardiac biomarkers panel (3 sets)", 3, 1850, 5550, "2026-04-19"),
                ("Investigation", "CBC, RFT, LFT, Coagulation, Lipid panel, HbA1c", 1, 4200, 4200, "2026-04-18"),
                ("Investigation", "2D Echo (admission + repeat)", 2, 2800, 5600, "2026-04-21"),
                ("Investigation", "Chest X-ray", 1, 650, 650, "2026-04-18"),
                ("Investigation", "Coronary angiogram (diagnostic)", 1, 18000, 18000, "2026-04-19"),
                ("Medicines", "Loading dose - Aspirin, Clopidogrel, Atorvastatin", 1, 850, 850, "2026-04-18"),
                ("Medicines", "IV Heparin infusion (during PCI)", 1, 2400, 2400, "2026-04-19"),
                ("Medicines", "IV antibiotics (1 day cover)", 1, 1850, 1850, "2026-04-19"),
                ("Medicines", "Cardiac drugs - oral (3 days)", 1, 1480, 1480, "2026-04-21"),
                ("Medicines", "IV fluids and other supportive medications", 1, 1200, 1200, "2026-04-21"),
                ("Consumables", "ICU disposables (CVP set, arterial line, ECG electrodes)", 1, 4800, 4800, "2026-04-19"),
                ("Consumables", "Personal hygiene kit, attendant linen, slippers", 1, 1450, 1450, "2026-04-19"),
                ("Consumables", "TR band, dressing kits, gloves", 1, 950, 950, "2026-04-19"),
                ("Other", "Nursing - ICU (1 day) + ward (2 days)", 1, 9000, 9000, "2026-04-21"),
                ("Other", "Admission, registration, MRD charges", 1, 2200, 2200, "2026-04-18"),
                ("Other", "Cardiac monitoring (telemetry) charges", 1, 6500, 6500, "2026-04-21"),
                ("Other", "Cardiac rehab counselling (Phase 1 inpatient)", 1, 2500, 2500, "2026-04-21"),
                ("Other", "Dietician consultation", 1, 1200, 1200, "2026-04-20"),
                ("Other", "Pharmacy take-home medications", 1, 2840, 2840, "2026-04-21"),
                ("Other", "Discharge summary and documentation", 1, 1500, 1500, "2026-04-21"),
            ],
        },
        "prescription": {
            "rx_number": "AH-CHN-RX-2026-0918474",
            "items": [
                ("Tab. Aspirin 75mg", "0-1-0 after lunch", "Lifelong", "DO NOT STOP without cardiology consult"),
                ("Tab. Ticagrelor 90mg (Brilinta)", "1-0-1 (BD)", "12 months minimum", "Critical for stent patency - never miss a dose"),
                ("Tab. Atorvastatin 40mg", "0-0-1 at bedtime", "Lifelong", "Repeat lipid profile in 6 weeks"),
                ("Tab. Metoprolol Succinate 50mg", "1-0-0", "Continue", "Check pulse before dose - hold if HR <55"),
                ("Tab. Ramipril 5mg", "1-0-0", "Continue", "Check BP weekly, RFT in 4 weeks"),
                ("Tab. Pantoprazole 40mg", "1-0-0 before breakfast", "30 days", "GI protection while on DAPT"),
                ("Tab. Metformin 500mg", "1-0-1 with meals", "Continue", "For diabetes"),
                ("Tab. Glimepiride 1mg", "1-0-0 before breakfast", "Continue", "Watch for hypoglycaemia"),
                ("Tab. Trimetazidine MR 35mg", "1-0-1", "30 days", "Anti-anginal"),
            ],
        },
    },

    "case-03-maternity-csection": {
        "case_label": "Case 03 - Term Pregnancy with Previous LSCS / Repeat Caesarean Section",
        "demo_intent": "Maternity case with waiting-period edge. Policy maternity waiting is 24 months; admission is at 22m17d. Should flag.",
        "patient": {
            "name": "Priyanka Reddy Vellanki",
            "age": 28,
            "gender": "F",
            "mrn": "YH-HYD-2026-0034712",
            "uhid": "YHH-2026-04-034712",
            "address_full": "Plot 47, Road No. 12, Banjara Hills, Hyderabad, Telangana - 500034",
            "address_city": "Hyderabad",
            "phone": "+91-99852-44217",
            "id_proof_type": "Aadhaar",
            "id_proof_number": "XXXX-XXXX-3902",
            "dob": "1997-06-21",
            "blood_group": "A+",
        },
        "policy": {
            "insurer_name": "Bajaj Allianz General Insurance Co. Ltd.",
            "insurer_short": "Bajaj Allianz",
            "plan_name": "Health Guard - Gold Variant",
            "policy_number": "OG-24-1601-8401-00009284",
            "policy_holder": "Karthik Vellanki (spouse)",
            "sum_insured_inr": 750000,
            "policy_start": "2024-06-08",
            "policy_end": "2026-06-07",
            "policy_type": "Family Floater (Spouse + 1 dependent)",
            "tpa_name": "Bajaj Allianz Health Administration (in-house)",
            "tpa_id": "BA-IP-26-0034712",
            "note": "Maternity benefit applicable per Health Guard Gold wording (24-month waiting). Policy active continuously since 08-Jun-2024.",
        },
        "hospital": {
            "name": "Yashoda Hospitals",
            "branch": "Secunderabad",
            "address": "Behind Hari Hara Kala Bhavan, S.P. Road, Secunderabad, Telangana - 500003",
            "phone": "+91-40-2771-4466",
            "email": "info@yashodahospitals.com",
            "registration_no": "TG/HOSP/1989/0274",
            "rohini_id": "8900080088471",
        },
        "admission": {
            "admission_date": "2026-04-19",
            "admission_time": "08:30",
            "discharge_date": "2026-04-23",
            "discharge_time": "12:45",
            "room_category": "Private Single Room (Maternity Suite)",
            "room_number": "M-218",
            "admission_type": "Planned (elective LSCS)",
            "consultant": "Dr. Anuradha Bhattacharya, MD, DGO, MRCOG (Obstetrics & Gynaecology), Reg No: TGMC-18847",
            "anaesthetist": "Dr. Mohammad Ismail, MD (Anaesthesiology, Obstetric Anaesthesia)",
            "paediatrician": "Dr. Suchitra Iyer, MD (Paediatrics & Neonatology)",
        },
        "clinical": {
            "chief_complaint": (
                "G2 P1 L1 with 38 weeks 3 days gestation by LMP, admitted for elective repeat "
                "lower segment caesarean section. Previous LSCS in 2023 for breech presentation. "
                "Current pregnancy uneventful with regular antenatal care. Patient reports good "
                "fetal movements. No PV bleed, no leak, no labour pains."
            ),
            "history": (
                "Obstetric: G2 P1 L1. Previous LSCS in May 2023 at the same hospital (term, breech, "
                "live female baby, 2.85 kg, currently healthy). Antenatal course uneventful. "
                "Anomaly scan normal. GTT normal. Hb 11.4 g/dL. "
                "Medical: No DM, HTN, thyroid disorders. No drug allergies. "
                "Surgical: 1 previous LSCS as above. "
                "Family: Mother is hypertensive. No diabetes."
            ),
            "examination": (
                "Vitals stable: BP 118/76 mmHg, Pulse 84/min, Temp afebrile. P/A: Uterus term size, "
                "longitudinal lie, cephalic presentation, FHR 142/min regular. Mild engagement. "
                "Previous LSCS scar healthy. P/V: cervix posterior, closed, uneffaced. No PV bleed. "
                "Per speculum: no leak."
            ),
            "investigations": [
                ("CBC", "Hb 11.4 g/dL, WBC 9,200, Platelets 2.6 lakhs"),
                ("Blood group and Rh", "A+ (mother), Rh negative not applicable"),
                ("RFT + LFT", "All within normal limits"),
                ("Coagulation profile", "PT 12.8, INR 1.02, aPTT 28 sec - normal"),
                ("VDRL / HIV / HBsAg / HCV", "All non-reactive"),
                ("Urine routine", "Normal, no proteinuria"),
                ("Obstetric USG (term)", "Single live fetus, cephalic presentation, EFW 3.1 kg, AFI 12.4 cm, placenta posterior upper segment, no previa. BPP 8/8."),
                ("NST", "Reactive, baseline 142, accelerations present"),
                ("Anaesthesia evaluation", "ASA 2, fit for spinal anaesthesia"),
            ],
            "diagnosis_primary": "Term Pregnancy (38w3d) with Previous LSCS - for Elective Repeat LSCS",
            "icd10_primary": "O34.21",
            "diagnosis_secondary": [
                ("Single live intrauterine pregnancy at term, cephalic presentation", "Z37.0"),
                ("Outcome: Live single birth", "Z37.0"),
            ],
            "procedure_primary": "Lower Segment Caesarean Section (Repeat) under Spinal Anaesthesia",
            "ppn_code": "PPN-OBG-0067",
            "operative_notes": (
                "Patient taken to OT at 09:45 hrs. Spinal anaesthesia administered (Bupivacaine "
                "Heavy 2.0 ml). Catheterised. Pfannenstiel incision through previous LSCS scar. "
                "Layers opened. Lower uterine segment incised. Liquor clear. Live female baby "
                "extracted in cephalic presentation at 10:18 hrs. Birth weight 3.04 kg. APGAR "
                "8/10 at 1 min, 9/10 at 5 min. Cord clamped, baby handed over to neonatologist. "
                "Placenta delivered by controlled cord traction - complete. Uterus contracted "
                "well after Inj. Oxytocin 10 IU. Uterine cavity cleaned. Closure of uterus in "
                "two layers with Vicryl. Rectus, fascia and skin closed in layers. Estimated "
                "blood loss 450 ml. Baby kept under observation in nursery for 2 hours, then "
                "shifted to mother for kangaroo care. Mother shifted to recovery."
            ),
            "post_op": (
                "Day 0: Spinal level recovered by 4 hours. Started on oral sips after 6 hours. "
                "Breastfeeding initiated within 1 hour of birth. Day 1: catheter removed, ambulated, "
                "soft diet. Lactation counselling done. Day 2-3: wound clean, lochia normal in "
                "amount, well-contracted uterus. Baby thriving well, exclusive breastfeeding "
                "established. BCG, Hep B, OPV given to baby on Day 2 per immunisation schedule."
            ),
            "condition_at_discharge": "Mother stable. Wound healing well. Ambulating. Lactating. Baby well, weight 2.96 kg at discharge, feeding well.",
            "medications_at_discharge": [
                ("Tab. Augmentin 625mg", "1 tab", "TID", "5 days"),
                ("Tab. Metronidazole 400mg", "1 tab", "TID", "5 days"),
                ("Tab. Paracetamol 650mg", "1 tab", "TID SOS for pain", "5 days"),
                ("Tab. Pantoprazole 40mg", "1 tab", "OD before breakfast", "5 days"),
                ("Cap. Ferrous Ascorbate + Folic Acid", "1 cap", "OD", "3 months"),
                ("Cap. Calcium + Vit D3", "1 cap", "BD", "3 months"),
                ("Tab. Lactic Acid Bacillus", "1 tab", "TID", "5 days (while on antibiotics)"),
            ],
            "follow_up": "OPD review with Dr. Anuradha Bhattacharya on 30-Apr-2026. Suture removal on POD 7-8. Baby's follow-up with Dr. Suchitra Iyer for newborn screening on 30-Apr-2026. Postnatal care advice given. 6-week postnatal review essential.",
        },
        "bill": {
            "bill_number": "YH-HYD-IP-2026-0347129",
            "bill_date": "2026-04-23",
            "line_items": [
                ("Room Rent", "Private Single Room (Maternity Suite) - 4 nights @ Rs 6,500", 4, 6500, 26000, "2026-04-19"),
                ("Procedure", "OT package - LSCS (incl. nursing, OT charges)", 1, 22000, 22000, "2026-04-19"),
                ("Procedure", "OT consumables (sutures, drapes, instruments)", 1, 4800, 4800, "2026-04-19"),
                ("Procedure", "Spinal anaesthesia + medications", 1, 4500, 4500, "2026-04-19"),
                ("Doctor Fees", "Obstetrician fee (Dr. Anuradha Bhattacharya)", 1, 18000, 18000, "2026-04-19"),
                ("Doctor Fees", "Anaesthetist fee (Dr. Mohammad Ismail)", 1, 6000, 6000, "2026-04-19"),
                ("Doctor Fees", "Paediatrician fee (Dr. Suchitra Iyer) - delivery + 4 day rounds", 1, 6500, 6500, "2026-04-23"),
                ("Doctor Fees", "Lactation consultant", 1, 1500, 1500, "2026-04-20"),
                ("Investigation", "Pre-op CBC, blood group, RFT, LFT, coagulation", 1, 2800, 2800, "2026-04-19"),
                ("Investigation", "Viral markers (VDRL, HIV, HBsAg, HCV)", 1, 1450, 1450, "2026-04-19"),
                ("Investigation", "Urine routine and microscopy", 1, 350, 350, "2026-04-19"),
                ("Investigation", "Obstetric USG + NST", 1, 2200, 2200, "2026-04-19"),
                ("Investigation", "Newborn screening (TSH, G6PD)", 1, 1850, 1850, "2026-04-21"),
                ("Investigation", "Post-op Hb check", 1, 350, 350, "2026-04-20"),
                ("Medicines", "IV antibiotics (Inj. Cefoperazone-Sulbactam x 3 days)", 6, 380, 2280, "2026-04-22"),
                ("Medicines", "IV Oxytocin, Methylergometrine, IV fluids", 1, 1450, 1450, "2026-04-19"),
                ("Medicines", "IV analgesics, Ondansetron, Pantoprazole", 1, 1180, 1180, "2026-04-22"),
                ("Medicines", "Oral medications (POD 1-3)", 1, 680, 680, "2026-04-23"),
                ("Medicines", "Newborn medications (Vit K, BCG, Hep B, OPV)", 1, 850, 850, "2026-04-21"),
                ("Consumables", "Maternity kit (sanitary pads, perineal care)", 1, 1450, 1450, "2026-04-19"),
                ("Consumables", "Newborn kit (clothes, diapers, blanket)", 1, 1850, 1850, "2026-04-19"),
                ("Consumables", "Personal hygiene kit, gown, slippers", 1, 950, 950, "2026-04-19"),
                ("Consumables", "Dressing material, gloves", 1, 480, 480, "2026-04-22"),
                ("Other", "Nursing charges (4 days)", 4, 1100, 4400, "2026-04-23"),
                ("Other", "Admission and registration charges", 1, 1500, 1500, "2026-04-19"),
                ("Other", "Birth registration documentation", 1, 800, 800, "2026-04-23"),
                ("Other", "Discharge summary and documentation", 1, 750, 750, "2026-04-23"),
                ("Other", "Pharmacy take-home medications", 1, 920, 920, "2026-04-23"),
            ],
        },
        "prescription": {
            "rx_number": "YH-HYD-RX-2026-0347129",
            "items": [
                ("Tab. Augmentin 625mg", "1-1-1 after food", "5 days", "Continue full course"),
                ("Tab. Metronidazole 400mg", "1-1-1 after food", "5 days", "Avoid alcohol"),
                ("Tab. Paracetamol 650mg", "1 tab TID SOS", "5 days", "For pain - max 4/day"),
                ("Tab. Pantoprazole 40mg", "1-0-0 before breakfast", "5 days", "Empty stomach"),
                ("Cap. Ferrous Ascorbate + Folic Acid (Orofer XT)", "0-1-0 with food", "3 months", "Iron supplementation"),
                ("Cap. Calcium + Vit D3 (Shelcal HD)", "1-0-1", "3 months", "Take with food"),
                ("Tab. Lactic Acid Bacillus (Sporlac)", "1-1-1", "5 days", "While on antibiotics"),
                ("Cream. Mupirocin (for wound site)", "Apply BD", "7 days", "On dry, clean wound"),
            ],
        },
    },
}
