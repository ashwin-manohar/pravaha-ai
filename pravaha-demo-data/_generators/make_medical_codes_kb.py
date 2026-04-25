"""Generate the Medical Codes Knowledge Base content.

Two PDFs, both written long-form (one self-contained paragraph per code) so semantic
chunking gives Agent 3 a clean retrieval target when it sees a diagnosis or procedure
in the discharge summary.

  - icd10_diagnosis_codes.pdf : ~100 ICD-10 codes covering common Indian hospital
    admitting diagnoses across all major specialties. Includes EVERY code that
    appears in case-01/02/03 demo data.
  - ppn_procedure_codes.pdf  : ~60 Procedure Package Name (PPN) codes covering the
    common surgical and interventional procedures billed to Indian health insurers.
    Includes every PPN code in the demo cases.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak

from common import make_styles, build_pdf, small_spacer


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "kb-medicalcodeskb")


# -----------------------------------------------------------------------------
# ICD-10 DATA
# Each entry: (code, title, [synonyms], description_for_retrieval)
# Description is written as if explaining to a clinical coder: includes the typical
# clinical presentation, common synonyms found in discharge summaries, and (where
# relevant) the related procedure that often accompanies the diagnosis.
# -----------------------------------------------------------------------------

ICD10 = [
    # ---- Surgical / GI ----
    ("K35.80", "Acute appendicitis without perforation or abscess", ["acute appendicitis", "appendicitis", "uncomplicated appendicitis"],
     "Acute inflammation of the vermiform appendix without rupture or localised abscess formation. Typical discharge-summary phrasing: 'acute appendicitis', 'inflamed appendix', 'appendix turgid and oedematous, no perforation'. Commonly associated with right iliac fossa pain, tenderness at McBurney's point, leucocytosis and ultrasound showing a non-compressible blind-ending tubular structure greater than 6 mm. Associated procedure is typically PPN-GS-0142 (laparoscopic appendectomy) or PPN-GS-0141 (open appendectomy)."),
    ("K35.32", "Acute appendicitis with perforation and localised peritonitis", ["perforated appendicitis", "ruptured appendicitis"],
     "Perforated appendicitis with localised pus collection. More severe variant; discharge summary may mention 'pus drained from RIF', 'peritoneal lavage', 'intra-operative findings of perforation'. Higher risk of post-op sepsis. Often requires extended IV antibiotics and longer length of stay."),
    ("K40.90", "Unilateral inguinal hernia, without obstruction or gangrene", ["inguinal hernia", "right inguinal hernia", "left inguinal hernia"],
     "Reducible inguinal hernia, no signs of strangulation. Discharge summary phrasing: 'reducible inguinoscrotal swelling', 'cough impulse positive'. Associated procedure PPN-GS-0156 (open mesh hernioplasty) or PPN-GS-0157 (laparoscopic TEP/TAPP)."),
    ("K80.20", "Calculus of gallbladder without cholecystitis", ["cholelithiasis", "gallstones"],
     "Stones in the gallbladder without active inflammation. Often asymptomatic or with biliary colic. Discharge summary: 'multiple gallstones noted on USG, plan elective cholecystectomy'."),
    ("K80.10", "Calculus of gallbladder with chronic cholecystitis", ["chronic cholecystitis with stones", "symptomatic cholelithiasis"],
     "Chronic inflammation of the gallbladder due to recurrent stone-related episodes. Typical phrasing: 'thickened gallbladder wall on USG', 'recurrent right hypochondrial pain'. Procedure PPN-GS-0210 (laparoscopic cholecystectomy)."),
    ("K85.9", "Acute pancreatitis, unspecified", ["acute pancreatitis"],
     "Acute inflammation of the pancreas. Markers: serum amylase/lipase 3x upper limit. Common aetiologies: gallstones, alcohol. Discharge summary may quote Atlanta criteria, Ranson's score."),
    ("K57.32", "Diverticulitis of large intestine without perforation or bleeding", ["diverticulitis"],
     "Inflammation of colonic diverticula. Imaging shows pericolic fat stranding, wall thickening. Typically managed conservatively in mild cases."),
    ("K92.2", "Gastrointestinal haemorrhage, unspecified", ["GI bleed", "upper GI bleed", "lower GI bleed", "haematemesis", "melaena"],
     "Bleeding from any segment of GI tract. Discharge summary typically describes endoscopic findings (peptic ulcer, varices, Mallory-Weiss tear) and treatment (clipping, band ligation, sclerotherapy)."),
    ("K29.70", "Gastritis, unspecified, without bleeding", ["gastritis", "antral gastritis"],
     "Inflammation of gastric mucosa. Diagnosed endoscopically. Often co-exists with H. pylori infection."),
    ("K70.30", "Alcoholic cirrhosis of liver without ascites", ["alcoholic cirrhosis", "ALD"],
     "End-stage alcoholic liver disease. Discharge summary lists Child-Pugh score, MELD score, signs of portal hypertension."),

    # ---- Cardiology ----
    ("I21.09", "ST elevation (STEMI) myocardial infarction involving other coronary artery of anterior wall", ["anterior wall STEMI", "anterior MI", "AWMI"],
     "Acute ST-elevation myocardial infarction in the territory supplied by the left anterior descending (LAD) artery. ECG: ST elevation in V1-V4 with reciprocal changes inferiorly. Cardiac biomarkers (Troponin I/T, CK-MB) elevated. Typically managed with primary PCI (PPN-CARD-0218 - Primary PCI with drug-eluting stent) within door-to-balloon target of 90 minutes. Door-to-balloon time, Killip class, and ejection fraction are commonly documented."),
    ("I21.4", "Non-ST elevation (NSTEMI) myocardial infarction", ["NSTEMI", "non-ST elevation MI"],
     "Acute MI without ST elevation. Diagnosis based on troponin rise plus typical symptoms or ischaemic ECG changes (T inversion, ST depression). Often managed with risk-stratified PCI."),
    ("I20.0", "Unstable angina", ["unstable angina", "USAP", "ACS-USAP"],
     "Acute coronary syndrome without troponin rise. New-onset or crescendo angina. Discharge summary commonly describes coronary angiogram findings."),
    ("I25.10", "Atherosclerotic heart disease of native coronary artery without angina pectoris", ["coronary artery disease", "CAD", "atherosclerotic CAD", "ASCAD", "double vessel disease", "triple vessel disease", "TVD"],
     "Chronic atherosclerotic narrowing of one or more native coronary arteries. Often quoted as 'single-vessel disease (SVD)', 'double-vessel disease (DVD)', or 'triple-vessel disease (TVD)' on coronary angiogram. Frequently coexists with diagnoses I21.09 (STEMI), I20.0 (unstable angina) or as background to PCI/CABG procedures."),
    ("I50.20", "Heart failure with reduced ejection fraction (HFrEF), unspecified", ["HFrEF", "systolic heart failure", "low EF heart failure"],
     "Heart failure with ejection fraction below 40%. Echo shows reduced LV systolic function. Symptoms: dyspnoea, orthopnoea, oedema."),
    ("I10", "Essential (primary) hypertension", ["hypertension", "HTN", "essential hypertension"],
     "Chronic elevation of arterial blood pressure without identified secondary cause. Most common cardiovascular co-morbidity in Indian inpatient setting. Routinely listed alongside diabetes (E11.x), CAD (I25.x), CKD (N18.x)."),
    ("I48.91", "Atrial fibrillation, unspecified", ["atrial fibrillation", "AF", "AFib"],
     "Irregular irregularly rhythm with absent P waves. Risk-stratified by CHA2DS2-VASc for stroke prevention; HAS-BLED for bleeding risk."),
    ("I63.9", "Cerebral infarction, unspecified", ["ischaemic stroke", "CVA - infarct", "stroke"],
     "Ischaemic cerebrovascular accident. Discharge summary documents NIHSS, time of onset, thrombolysis or thrombectomy if performed."),
    ("E78.5", "Hyperlipidaemia, unspecified", ["dyslipidaemia", "hyperlipidaemia", "high cholesterol"],
     "Elevated serum lipids. Often coexists with diabetes (E11.x) and CAD (I25.x). Routinely documented with LDL, HDL, triglyceride values."),

    # ---- Endocrine ----
    ("E11.9", "Type 2 diabetes mellitus without complications", ["type 2 diabetes mellitus", "T2DM", "diabetes mellitus", "non-insulin dependent diabetes"],
     "Adult-onset diabetes mellitus without documented complications. Discharge summary typically lists HbA1c, fasting and post-prandial glucose values, current oral antidiabetic regimen (metformin, sulfonylureas, DPP4 inhibitors, SGLT2 inhibitors)."),
    ("E11.65", "Type 2 diabetes mellitus with hyperglycaemia (poor control)", ["uncontrolled type 2 diabetes", "T2DM uncontrolled"],
     "T2DM with HbA1c above 7.5%. Common in Indian inpatient setting. May trigger temporary insulin therapy during hospitalisation."),
    ("E10.9", "Type 1 diabetes mellitus without complications", ["type 1 diabetes mellitus", "T1DM", "insulin-dependent diabetes"],
     "Insulin-dependent diabetes, typically childhood/adolescent onset. C-peptide low, GAD antibodies positive."),
    ("E03.9", "Hypothyroidism, unspecified", ["hypothyroidism", "primary hypothyroidism"],
     "Underactive thyroid. Elevated TSH, low fT4. Common in middle-aged Indian women. Treated with levothyroxine."),
    ("E66.9", "Obesity, unspecified", ["obesity", "morbid obesity"],
     "BMI 30 or above. Discharge summary documents BMI, waist circumference."),
    ("E78.0", "Pure hypercholesterolaemia", ["hypercholesterolaemia"],
     "Elevated total and LDL cholesterol with normal triglycerides."),

    # ---- Obstetrics & Gynaecology ----
    ("O34.21", "Maternal care due to scar from previous caesarean delivery", ["previous LSCS", "previous caesarean", "scarred uterus"],
     "Antenatal or intrapartum care of a pregnant woman with a uterine scar from a prior lower segment caesarean section (LSCS). The single most common indication for elective repeat LSCS in Indian practice. Discharge summary phrasing: 'G2 P1 L1 with previous LSCS', 'previous caesarean section in 2023'. Associated procedure PPN-OBG-0067 (LSCS - Lower Segment Caesarean Section)."),
    ("O80", "Encounter for full-term uncomplicated delivery", ["normal delivery", "vaginal delivery", "spontaneous vaginal delivery", "SVD"],
     "Spontaneous vaginal delivery at term without complications. Always paired with Z37.0 (single live birth) or Z37.1 / Z37.2 etc."),
    ("O82", "Encounter for caesarean delivery without indication", ["LSCS", "caesarean section", "C-section", "lower segment caesarean section"],
     "Operative delivery via caesarean section. Indication coded separately (e.g., O34.21 for previous LSCS, O64.0 for malpresentation, O14.x for pre-eclampsia)."),
    ("O14.0", "Mild to moderate pre-eclampsia", ["pre-eclampsia", "PIH"],
     "Pregnancy-induced hypertension with proteinuria after 20 weeks gestation. Mild: BP 140-159/90-109. Moderate-severe forms may necessitate early delivery."),
    ("O24.4", "Gestational diabetes mellitus", ["GDM", "gestational diabetes"],
     "Diabetes first detected in pregnancy. OGTT-positive. Managed with diet/insulin during pregnancy."),
    ("Z37.0", "Single live birth", ["live birth", "single live baby", "outcome single live birth"],
     "Outcome code paired with delivery codes (O80 for vaginal, O82 / O34.21 for caesarean). Indicates one live-born baby. Use Z37.2 for twins live birth, Z37.4 for triplets live birth."),
    ("Z37.4", "Twins, both liveborn", ["twin live birth", "twins liveborn"],
     "Outcome code for twin live birth. Always paired with delivery code."),
    ("N91.2", "Secondary amenorrhoea", ["amenorrhoea"],
     "Cessation of menstruation in a previously menstruating woman."),
    ("N92.0", "Excessive and frequent menstruation with regular cycle", ["menorrhagia"],
     "Heavy menstrual bleeding with regular cycle. Often associated with fibroid uterus (D25.9)."),
    ("D25.9", "Leiomyoma of uterus, unspecified", ["fibroid", "uterine fibroid", "leiomyoma"],
     "Benign smooth muscle tumour of uterus. Common indication for myomectomy or hysterectomy."),

    # ---- Respiratory ----
    ("J18.9", "Pneumonia, unspecified organism", ["community acquired pneumonia", "CAP", "pneumonia"],
     "Acute infection of lung parenchyma. Discharge summary documents organism (if isolated), CURB-65 score, antibiotic course."),
    ("J44.1", "COPD with acute lower respiratory infection", ["COPD exacerbation", "AECOPD", "COPD with acute exacerbation"],
     "Acute exacerbation of chronic obstructive pulmonary disease. Common emergency admission. Treated with bronchodilators, steroids, antibiotics, oxygen."),
    ("J45.901", "Unspecified asthma with (acute) exacerbation", ["asthma exacerbation", "acute asthma"],
     "Acute worsening of asthma. Documented PEFR pre/post bronchodilator, oxygen saturation, severity classification."),
    ("J20.9", "Acute bronchitis, unspecified", ["acute bronchitis"],
     "Acute inflammation of the bronchi, often viral. Self-limiting."),
    ("J96.00", "Acute respiratory failure, unspecified type", ["acute respiratory failure", "Type I respiratory failure", "Type II respiratory failure"],
     "Failure of gas exchange. Type I: hypoxaemia. Type II: hypoxaemia + hypercapnia. Often requires non-invasive or invasive ventilation."),

    # ---- Renal / Urology ----
    ("N17.9", "Acute kidney injury, unspecified", ["AKI", "acute renal failure", "ARF"],
     "Acute deterioration of renal function. Staged by KDIGO criteria (stages 1-3). Aetiology: pre-renal, intrinsic, post-renal."),
    ("N18.6", "End stage renal disease", ["CKD stage 5", "ESRD", "end-stage renal disease"],
     "eGFR less than 15 ml/min/1.73 m2. Requires renal replacement therapy (haemodialysis, peritoneal dialysis, transplant)."),
    ("N18.3", "Chronic kidney disease, stage 3 (moderate)", ["CKD stage 3"],
     "eGFR 30-59. Common in patients with longstanding diabetes or hypertension."),
    ("N20.0", "Calculus of kidney", ["renal stone", "kidney stone", "nephrolithiasis"],
     "Stones in the renal collecting system. Common indication for ESWL, URSL, PCNL procedures."),
    ("N39.0", "Urinary tract infection, site not specified", ["UTI", "urinary tract infection", "cystitis"],
     "Bacterial infection of urinary tract. Diagnosed by urine culture. Treated with appropriate antibiotics."),

    # ---- Orthopaedics ----
    ("M17.11", "Unilateral primary osteoarthritis, right knee", ["right knee OA", "right knee osteoarthritis"],
     "Degenerative arthritis of right knee. Common indication for total knee replacement (TKR)."),
    ("M17.12", "Unilateral primary osteoarthritis, left knee", ["left knee OA", "left knee osteoarthritis"],
     "Degenerative arthritis of left knee."),
    ("M16.11", "Unilateral primary osteoarthritis, right hip", ["right hip OA"],
     "Degenerative arthritis of right hip. Common indication for total hip replacement (THR)."),
    ("M51.16", "Lumbar disc disorders with radiculopathy", ["lumbar disc prolapse", "PIVD", "L4-L5 disc prolapse", "L5-S1 disc prolapse"],
     "Prolapsed lumbar intervertebral disc with nerve root compression. Discharge summary documents MRI findings, level affected, neurological deficit."),
    ("M54.5", "Low back pain", ["low back pain", "LBP", "lumbago"],
     "Mechanical lower back pain without radiculopathy."),
    ("S72.001A", "Fracture of unspecified part of neck of femur, initial encounter", ["femur neck fracture", "NOF fracture", "neck of femur fracture", "hip fracture"],
     "Fracture of femoral neck, common in elderly after fall. Treated with hemiarthroplasty or total hip replacement."),
    ("S82.6", "Fracture of lateral malleolus", ["ankle fracture", "lateral malleolar fracture"],
     "Fracture of the lateral malleolus of the fibula. Treated with ORIF or conservatively depending on displacement."),

    # ---- Neuro ----
    ("G40.909", "Epilepsy, unspecified, not intractable, without status epilepticus", ["epilepsy", "seizure disorder"],
     "Recurrent seizure disorder. Discharge summary documents seizure type, EEG findings, current AEDs."),
    ("G45.9", "Transient cerebral ischaemic attack, unspecified", ["TIA", "transient ischaemic attack"],
     "Brief episode of neurological dysfunction lasting less than 24 hours. Workup includes carotid Doppler, echo, MRI brain."),
    ("G35", "Multiple sclerosis", ["multiple sclerosis", "MS"],
     "Chronic demyelinating disease of CNS. Diagnosed by MRI brain (Dawson's fingers), CSF oligoclonal bands."),
    ("G93.41", "Metabolic encephalopathy", ["hepatic encephalopathy", "metabolic encephalopathy", "uraemic encephalopathy"],
     "Altered mental state due to metabolic derangement (hepatic, uraemic, electrolyte)."),

    # ---- Oncology ----
    ("C50.911", "Malignant neoplasm of unspecified site of right female breast", ["right breast carcinoma", "right breast cancer", "Ca breast"],
     "Breast cancer of right breast. Discharge summary lists histopathology, receptor status (ER/PR/HER2), TNM staging."),
    ("C18.7", "Malignant neoplasm of sigmoid colon", ["sigmoid colon cancer", "Ca sigmoid"],
     "Adenocarcinoma of sigmoid colon. Treated with hemicolectomy, chemotherapy."),
    ("C34.90", "Malignant neoplasm of unspecified part of unspecified bronchus or lung", ["lung cancer", "Ca lung", "bronchogenic carcinoma"],
     "Lung cancer of unspecified part. Histopathology determines NSCLC vs SCLC."),
    ("C61", "Malignant neoplasm of prostate", ["prostate cancer", "Ca prostate"],
     "Prostate cancer. Diagnosed by elevated PSA and TRUS-guided biopsy. Gleason score documented."),

    # ---- Infectious / General medicine ----
    ("A09", "Infectious gastroenteritis and colitis, unspecified", ["acute gastroenteritis", "AGE", "gastroenteritis"],
     "Acute infective diarrhoea with vomiting. Common cause of admission, especially in monsoons."),
    ("A41.9", "Sepsis, unspecified organism", ["sepsis", "septicaemia"],
     "Life-threatening organ dysfunction caused by dysregulated host response to infection. Discharge summary uses qSOFA, SOFA scores. Source of infection coded separately."),
    ("B20", "Human immunodeficiency virus (HIV) disease", ["HIV", "AIDS"],
     "HIV infection. Discharge summary lists CD4 count, viral load, current ART regimen, opportunistic infections."),
    ("J11.1", "Influenza due to unidentified influenza virus with other respiratory manifestations", ["influenza", "viral influenza"],
     "Acute viral respiratory illness."),
    ("U07.1", "COVID-19, virus identified", ["COVID-19", "SARS-CoV-2 infection", "COVID pneumonia"],
     "Confirmed SARS-CoV-2 infection. Discharge summary documents severity, oxygen requirement, treatment given."),
    ("B16.9", "Acute hepatitis B without delta-agent and without hepatic coma", ["acute hepatitis B"],
     "Acute hepatitis B virus infection."),
    ("E86.0", "Dehydration", ["dehydration"],
     "Volume depletion. Common in patients with AGE or prolonged vomiting."),
    ("D50.9", "Iron deficiency anaemia, unspecified", ["iron deficiency anaemia", "IDA"],
     "Microcytic hypochromic anaemia due to iron deficiency. Iron studies low."),
    ("D62", "Acute posthaemorrhagic anaemia", ["acute blood loss anaemia"],
     "Anaemia following acute blood loss. Often post-operative or post-trauma."),

    # ---- Trauma ----
    ("S06.0X0A", "Concussion without loss of consciousness, initial encounter", ["concussion", "head injury - mild"],
     "Mild traumatic brain injury without LOC. GCS 15."),
    ("S06.5X0A", "Traumatic subdural haemorrhage without loss of consciousness, initial encounter", ["subdural haemorrhage", "SDH", "acute SDH"],
     "Subdural blood collection following head trauma. Often requires craniotomy and evacuation."),
    ("S22.20XA", "Unspecified fracture of sternum, initial encounter", ["sternum fracture", "chest injury"],
     "Fracture of sternum, often from blunt chest trauma."),
    ("T07", "Unspecified multiple injuries", ["polytrauma", "multiple injuries"],
     "Patient with multiple injuries from a single event (e.g., RTA - road traffic accident)."),

    # ---- ENT ----
    ("J32.9", "Chronic sinusitis, unspecified", ["chronic sinusitis", "CRS"],
     "Persistent sinus inflammation. Indication for FESS (Functional Endoscopic Sinus Surgery)."),
    ("J35.01", "Chronic adenoiditis", ["chronic adenoiditis", "adenoid hypertrophy"],
     "Common paediatric indication for adenoidectomy."),
    ("J35.1", "Hypertrophy of tonsils", ["tonsillar hypertrophy", "tonsillitis"],
     "Recurrent tonsillitis or tonsillar hypertrophy. Indication for tonsillectomy."),
    ("H66.90", "Otitis media, unspecified, unspecified ear", ["otitis media", "ear infection"],
     "Middle ear infection."),
    ("H25.9", "Unspecified age-related cataract", ["senile cataract", "age-related cataract", "cataract"],
     "Age-related lens opacification. Common day-care indication for phacoemulsification with IOL."),

    # ---- Mental health ----
    ("F41.1", "Generalised anxiety disorder", ["GAD", "anxiety disorder"],
     "Persistent excessive worry. SSRI/SNRI typically prescribed."),
    ("F32.9", "Major depressive disorder, unspecified", ["depression", "MDD"],
     "Depressive disorder."),

    # ---- Skin ----
    ("L03.119", "Cellulitis of unspecified part of limb", ["cellulitis"],
     "Bacterial skin infection. Often Staph or Strep aetiology. IV antibiotics commonly given."),

    # ---- Haematology ----
    ("D64.9", "Anaemia, unspecified", ["anaemia"],
     "Anaemia of unspecified cause."),
    ("D69.6", "Thrombocytopenia, unspecified", ["thrombocytopenia", "low platelets"],
     "Reduced platelet count."),

    # ---- Codes used in DEMO cases (also covered above where applicable) ----
    # K35.80 above (Case 1)
    # I21.09, I25.10, E11.9, I10, E78.5 above (Case 2)
    # O34.21, Z37.0 above (Case 3)
]


# -----------------------------------------------------------------------------
# PPN (Procedure Package Name) DATA
# Indian insurers use Procedure Package Name codes to map procedures to package
# rates. Format below is synthetic but consistent with how Indian TPAs structure
# their package lists.
# Each entry: (code, name, [synonyms], description, typical_inclusions)
# -----------------------------------------------------------------------------

PPN = [
    # ---- General Surgery ----
    ("PPN-GS-0142", "Laparoscopic Appendectomy",
     ["lap appy", "laparoscopic appendicectomy", "lap appendectomy"],
     "Three-port or single-incision laparoscopic removal of the inflamed vermiform appendix. Indicated for acute appendicitis (ICD-10 K35.80), perforated appendicitis (K35.32), or chronic appendicitis. Standard length of stay: 1-2 nights.",
     "Includes: OT charges, surgeon fee, anaesthetist fee, standard endoloops/ligaclips, harmonic blade, OT consumables, peri-operative IV antibiotics for 24-48 hours, pre-anaesthetic check, ward bed (semi-private) for stay duration. Excludes: histopathology, take-home medications, cosmetic skin closure."),
    ("PPN-GS-0141", "Open Appendectomy",
     ["open appendicectomy", "appendix surgery"],
     "Open surgical removal of appendix via grid-iron or McBurney's incision. Indicated when laparoscopic approach contraindicated or for complicated appendicitis with abscess/peritonitis. Length of stay 2-4 nights.",
     "Includes: OT charges, surgeon, anaesthetist, antibiotics, suture material, dressing material, ward bed."),
    ("PPN-GS-0210", "Laparoscopic Cholecystectomy",
     ["lap chole", "laparoscopic cholecystectomy", "gallbladder removal"],
     "Laparoscopic removal of the gallbladder. Indicated for symptomatic cholelithiasis (K80.10/K80.20), acute cholecystitis. Standard length of stay 1-2 nights.",
     "Includes: OT, surgeon, anaesthetist, ports, harmonic/clips, peri-operative antibiotics, semi-private ward stay, pre-op investigations bundle."),
    ("PPN-GS-0156", "Open Inguinal Hernia Repair (Mesh Hernioplasty)",
     ["mesh hernioplasty", "Lichtenstein repair", "open hernia repair"],
     "Open mesh repair (Lichtenstein) for unilateral inguinal hernia (K40.90). Length of stay 1 night.",
     "Includes: OT, surgeon, anaesthetist, prolene mesh, sutures, semi-private ward stay."),
    ("PPN-GS-0157", "Laparoscopic Inguinal Hernia Repair (TEP/TAPP)",
     ["lap hernia", "TEP repair", "TAPP repair", "laparoscopic hernioplasty"],
     "Laparoscopic total extraperitoneal (TEP) or trans-abdominal preperitoneal (TAPP) hernia repair. Length of stay 1-2 nights.",
     "Includes: OT, surgeon, anaesthetist, mesh, tackers, ports, antibiotics, ward stay."),
    ("PPN-GS-0260", "Haemorrhoidectomy (open or stapled)",
     ["MIPH", "haemorrhoidectomy", "stapled haemorrhoidopexy"],
     "Surgical treatment of grade III/IV haemorrhoids. Length of stay 1 night.",
     "Includes: OT, surgeon, anaesthetist, stapler (if used), antibiotics."),

    # ---- Cardiology / Interventional ----
    ("PPN-CARD-0218", "Primary Percutaneous Coronary Intervention (PCI) with Drug-Eluting Stent",
     ["primary PCI", "primary angioplasty", "PCI with DES", "coronary stenting"],
     "Emergent percutaneous coronary intervention with deployment of drug-eluting stent (DES) for acute ST-elevation myocardial infarction (I21.x). Performed in cardiac catheterisation laboratory typically with radial access. Door-to-balloon time target less than 90 minutes. Includes pre-loading with dual antiplatelet therapy.",
     "Includes: cath lab charges, interventionalist fee, anaesthesia/cath lab support, one drug-eluting stent, guide wires, balloons (predilatation/postdilatation), guide catheter, contrast, vascular access set, IV heparin, CICU stay 24 hours. Excludes: additional stents (chargeable separately), IABP, temporary pacemaker."),
    ("PPN-CARD-0219", "Elective PCI with Drug-Eluting Stent",
     ["elective PCI", "elective angioplasty", "elective coronary stenting"],
     "Planned PCI for chronic stable CAD. Single-stent package.",
     "Same inclusions as PPN-CARD-0218 minus emergent CICU bed surcharge."),
    ("PPN-CARD-0301", "Coronary Artery Bypass Grafting (CABG)",
     ["CABG", "coronary bypass surgery", "off-pump CABG"],
     "Open-heart surgical revascularisation of coronary arteries. Length of stay 7-10 days including ICU 3-4 days.",
     "Includes: OT, surgeon, anaesthetist, perfusionist, CT-ICU stay, ventilator, all standard grafts, cell saver, post-op physiotherapy, cardiac rehab Phase 1. Excludes: IABP, ECMO, redo charges."),
    ("PPN-CARD-0150", "Diagnostic Coronary Angiography",
     ["coronary angiogram", "CAG", "diagnostic angiography"],
     "Diagnostic study of coronary anatomy via radial or femoral access. Day-care procedure.",
     "Includes: cath lab, cardiologist, contrast, vascular access set, observation 4-6 hours."),
    ("PPN-CARD-0420", "Permanent Pacemaker Implantation (Single chamber)",
     ["PPM single chamber", "VVI pacemaker"],
     "Implantation of single-chamber permanent pacemaker.",
     "Includes: pacemaker generator, lead, OT, surgeon, anaesthetist, ward stay 1-2 days."),

    # ---- Obstetrics & Gynaecology ----
    ("PPN-OBG-0067", "Lower Segment Caesarean Section (LSCS)",
     ["LSCS", "C-section", "caesarean section", "elective LSCS", "repeat LSCS", "emergency LSCS"],
     "Surgical delivery of baby through incision in lower uterine segment. Indicated for previous LSCS (O34.21), foetal distress, malpresentation, failure to progress, etc. Length of stay: 3-4 nights.",
     "Includes: OT charges, obstetrician fee, anaesthetist fee, paediatrician fee for delivery and routine baby check, spinal anaesthesia drugs, oxytocics, IV fluids, semi-private/private maternity ward stay, baby's routine vitamin K + immunisation, basic newborn screening. Excludes: NICU charges (if required), maternal blood transfusion, lactation consultant beyond 1 visit."),
    ("PPN-OBG-0070", "Normal Vaginal Delivery (NVD)",
     ["NVD", "SVD", "normal delivery", "vaginal delivery"],
     "Spontaneous vaginal delivery (O80) at term. Length of stay 1-2 nights.",
     "Includes: labour room, obstetrician/gynaecologist fee, paediatrician for delivery, episiotomy repair, ward stay."),
    ("PPN-OBG-0210", "Total Abdominal Hysterectomy (TAH)",
     ["TAH", "abdominal hysterectomy", "open hysterectomy"],
     "Open removal of uterus through abdominal incision. Length of stay 4-5 nights.",
     "Includes: OT, surgeon, anaesthetist, antibiotics, ward stay, post-op physiotherapy."),
    ("PPN-OBG-0212", "Total Laparoscopic Hysterectomy (TLH)",
     ["TLH", "laparoscopic hysterectomy"],
     "Laparoscopic removal of uterus. Length of stay 2-3 nights.",
     "Includes: OT, surgeon, anaesthetist, ports, harmonic, ward stay."),
    ("PPN-OBG-0140", "Dilatation and Curettage (D&C) / MTP",
     ["D&C", "dilatation and curettage", "suction evacuation"],
     "Day-care procedure for missed abortion, incomplete abortion or MTP.",
     "Includes: OT, surgeon, anaesthetist, day-care bed."),

    # ---- Orthopaedics ----
    ("PPN-ORTHO-0118", "Total Knee Replacement (TKR), Unilateral",
     ["TKR", "total knee arthroplasty", "TKA", "knee replacement"],
     "Replacement of knee joint with prosthetic implant. Indicated for advanced osteoarthritis (M17.x). Length of stay 4-5 nights.",
     "Includes: OT, surgeon, anaesthetist, standard knee implant (CR or PS, cobalt-chrome), bone cement, antibiotics, physiotherapy Phase 1, ward stay. Excludes: high-flex / oxinium / ceramic implants (chargeable separately)."),
    ("PPN-ORTHO-0125", "Total Hip Replacement (THR), Unilateral",
     ["THR", "total hip arthroplasty", "THA", "hip replacement"],
     "Replacement of hip joint with prosthesis. Indicated for advanced hip osteoarthritis (M16.11) or femoral neck fracture (S72.x).",
     "Includes: OT, surgeon, anaesthetist, standard cementless hip implant (cup + stem + head), bone cement (if used), ward stay."),
    ("PPN-ORTHO-0210", "ORIF Femur (Open Reduction Internal Fixation)",
     ["ORIF femur", "femur fracture fixation", "femur intramedullary nailing"],
     "Surgical fixation of femoral fracture with intramedullary nail or plate. Length of stay 4-5 nights.",
     "Includes: OT, surgeon, anaesthetist, IM nail or plate + screws, antibiotics, ward stay."),
    ("PPN-ORTHO-0150", "Lumbar Spine Discectomy / Microdiscectomy",
     ["lumbar discectomy", "L5-S1 discectomy", "microdiscectomy"],
     "Removal of prolapsed lumbar disc material. Indicated for PIVD with radiculopathy (M51.16).",
     "Includes: OT, surgeon, anaesthetist, ward stay."),

    # ---- ENT / Ophthalmology ----
    ("PPN-ENT-0050", "Tonsillectomy with or without Adenoidectomy",
     ["tonsillectomy", "T&A", "adenotonsillectomy"],
     "Day-care or 1-night-stay procedure for chronic tonsillitis (J35.1) or adenoid hypertrophy (J35.01).",
     "Includes: OT, surgeon, anaesthetist, day-care bed."),
    ("PPN-ENT-0080", "Functional Endoscopic Sinus Surgery (FESS)",
     ["FESS", "endoscopic sinus surgery"],
     "Endoscopic removal of nasal polyps and sinus drainage. Indicated for chronic sinusitis (J32.9). Day-care or 1-night.",
     "Includes: OT, surgeon, anaesthetist, day-care bed."),
    ("PPN-OPH-0010", "Phacoemulsification with Intraocular Lens Implantation",
     ["phaco IOL", "cataract surgery", "phacoemulsification"],
     "Day-care cataract surgery (H25.9) with foldable monofocal IOL.",
     "Includes: OT, ophthalmologist, viscoelastic, monofocal IOL, day-care. Excludes: toric/multifocal IOL (separate charge)."),

    # ---- Urology ----
    ("PPN-URO-0040", "Ureteroscopic Lithotripsy (URSL)",
     ["URSL", "ureteroscopy"],
     "Endoscopic removal/fragmentation of ureteric stone. Day-care or 1-night.",
     "Includes: OT, urologist, anaesthetist, holmium laser fibre (if used), DJ stent, day-care."),
    ("PPN-URO-0050", "Percutaneous Nephrolithotomy (PCNL)",
     ["PCNL", "percutaneous nephrolithotomy"],
     "Minimally invasive removal of large renal stones (N20.0). 2-3 nights stay.",
     "Includes: OT, urologist, anaesthetist, nephroscope, lithotripter, ward stay."),
    ("PPN-URO-0150", "Transurethral Resection of Prostate (TURP)",
     ["TURP", "transurethral resection of prostate"],
     "Endoscopic prostate resection for BPH. 2-3 nights.",
     "Includes: OT, urologist, anaesthetist, irrigation fluid, foley catheter, ward stay."),

    # ---- Neurosurgery ----
    ("PPN-NS-0210", "Burr-Hole Evacuation of Subdural Haematoma",
     ["burr hole drainage", "SDH evacuation"],
     "Surgical evacuation of subdural haemorrhage (S06.5XXA) via burr-hole approach. ICU stay 1-2 days.",
     "Includes: OT, neurosurgeon, anaesthetist, ICU stay, drains, ward stay."),
    ("PPN-NS-0250", "Craniotomy and Decompression",
     ["craniotomy", "decompressive craniotomy"],
     "Open craniotomy for evacuation of haematoma or decompression. ICU + ward 5-7 days.",
     "Includes: OT, neurosurgeon, anaesthetist, ICU, ward stay, drains."),

    # ---- Oncology ----
    ("PPN-ONCO-0410", "Modified Radical Mastectomy (MRM)",
     ["MRM", "modified radical mastectomy"],
     "Surgical removal of breast and axillary lymph nodes for breast cancer (C50.x). 4-5 nights.",
     "Includes: OT, surgeon, anaesthetist, drains, ward stay."),
    ("PPN-ONCO-0510", "Chemotherapy - Day Care Cycle",
     ["chemotherapy", "day care chemotherapy", "infusion"],
     "Single cycle of intravenous chemotherapy in day-care setting.",
     "Includes: day-care bed, infusion charges, anti-emetics, basic monitoring. Excludes: chemotherapeutic drugs themselves (charged separately)."),

    # ---- Other commonly billed ----
    ("PPN-MED-0010", "Medical Management - Type 2 Diabetes Acute Decompensation",
     ["DKA management", "diabetes acute care", "diabetic ketoacidosis"],
     "Inpatient management of diabetic emergencies (E11.65, E10.10) including IV insulin, fluids, electrolyte correction. 2-3 nights.",
     "Includes: ward bed, physician fee, IV fluids, IV insulin, electrolyte monitoring."),
    ("PPN-MED-0020", "Medical Management - Hypertensive Emergency",
     ["hypertensive emergency", "hypertensive urgency", "accelerated hypertension"],
     "ICU/HDU management of severe hypertension with end-organ damage. 1-2 days ICU.",
     "Includes: ICU, IV antihypertensives, monitoring."),
    ("PPN-MED-0030", "Medical Management - Acute Gastroenteritis with Dehydration",
     ["AGE management", "dehydration treatment", "gastroenteritis with dehydration"],
     "Inpatient management of A09 + E86.0 with IV rehydration and antibiotics. 2-3 nights.",
     "Includes: ward, IV fluids, antibiotics, anti-emetics."),
    ("PPN-MED-0040", "Dengue / Viral Fever Inpatient Management",
     ["dengue management", "viral fever inpatient"],
     "Inpatient management of dengue fever with monitoring of platelets, hydration. 3-5 nights.",
     "Includes: ward, physician, monitoring, supportive care."),
    ("PPN-PULM-0010", "AECOPD Inpatient Management",
     ["COPD exacerbation management", "AECOPD"],
     "Inpatient management of acute COPD exacerbation (J44.1) with bronchodilators, steroids, antibiotics, oxygen. 3-5 nights.",
     "Includes: ward, physician, nebulisations, oxygen."),
    ("PPN-DIAL-0010", "Maintenance Haemodialysis - Single Session",
     ["haemodialysis", "HD session", "MHD"],
     "Single session of maintenance haemodialysis for ESRD (N18.6). Day-care.",
     "Includes: dialyser, tubings, anticoagulant, dialysis station, nursing."),
]


# -----------------------------------------------------------------------------
# Generators
# -----------------------------------------------------------------------------

def make_icd10_pdf():
    s = make_styles()
    story = []
    story.append(Paragraph("ICD-10 Diagnosis Code Reference", s["Title"]))
    story.append(Paragraph(
        "International Classification of Diseases, 10th Revision - Curated Reference for Indian Hospital Health-Insurance Claims",
        s["SubTitle"],
    ))
    story.append(Paragraph(
        "Each entry below contains the ICD-10 code, official description, common synonyms used in "
        "Indian discharge summaries, and clinical retrieval notes useful for medical-necessity "
        "documentation. This document is intended for use by claims processing agents in mapping "
        "discharge-summary diagnoses to coded entries.",
        s["Body"],
    ))
    story.append(small_spacer(8))

    # Group by chapter prefix
    grouped = {}
    for code, title, syns, desc in ICD10:
        # Use first letter as group key
        prefix = code[0]
        grouped.setdefault(prefix, []).append((code, title, syns, desc))

    chapter_names = {
        "A": "A - Certain Infectious and Parasitic Diseases",
        "B": "B - Infectious Diseases (continued)",
        "C": "C - Neoplasms",
        "D": "D - Diseases of Blood and Blood-forming Organs",
        "E": "E - Endocrine, Nutritional and Metabolic Diseases",
        "F": "F - Mental and Behavioural Disorders",
        "G": "G - Diseases of the Nervous System",
        "H": "H - Diseases of the Eye, Ear",
        "I": "I - Diseases of the Circulatory System",
        "J": "J - Diseases of the Respiratory System",
        "K": "K - Diseases of the Digestive System",
        "L": "L - Diseases of the Skin",
        "M": "M - Diseases of the Musculoskeletal System",
        "N": "N - Diseases of the Genitourinary System",
        "O": "O - Pregnancy, Childbirth and the Puerperium",
        "S": "S - Injury, Poisoning and Trauma",
        "T": "T - Multiple Injuries / Other External Causes",
        "U": "U - Codes for Special Purposes (incl. COVID-19)",
        "Z": "Z - Factors Influencing Health Status / Outcome Codes",
    }

    for prefix in sorted(grouped.keys()):
        story.append(Paragraph(chapter_names.get(prefix, f"Chapter {prefix}"), s["H2"]))
        for code, title, syns, desc in grouped[prefix]:
            entry = (
                f"<b>{code} - {title}</b><br/>"
                f"<i>Common synonyms in Indian discharge summaries:</i> {', '.join(syns)}<br/>"
                f"{desc}"
            )
            story.append(Paragraph(entry, s["Body"]))
            story.append(small_spacer(2))

    out = os.path.join(OUT_DIR, "icd10_diagnosis_codes.pdf")
    build_pdf(out, story, title="ICD-10 Diagnosis Codes Reference")
    print(f"  -> {out}")


def make_ppn_pdf():
    s = make_styles()
    story = []
    story.append(Paragraph("PPN Procedure Package Code Reference", s["Title"]))
    story.append(Paragraph(
        "Procedure Package Names - Curated Reference for Indian Hospital Health-Insurance Claims",
        s["SubTitle"],
    ))
    story.append(Paragraph(
        "Procedure Package Name (PPN) codes map a billed procedure to a package rate that bundles "
        "operating theatre, surgeon and anaesthetist fees, standard implants and consumables. "
        "Indian TPAs use these codes during pre-authorisation, reimbursement and claims audit. "
        "Each entry below describes the procedure, common synonyms, typical clinical indications "
        "and what is included or excluded from the package.",
        s["Body"],
    ))
    story.append(small_spacer(8))

    grouped = {}
    for code, name, syns, desc, incl in PPN:
        # Group key from PPN-{XX}-...
        try:
            spec = code.split("-")[1]
        except Exception:
            spec = "OTHER"
        grouped.setdefault(spec, []).append((code, name, syns, desc, incl))

    spec_names = {
        "GS": "General Surgery",
        "CARD": "Cardiology / Interventional Cardiology",
        "OBG": "Obstetrics and Gynaecology",
        "ORTHO": "Orthopaedics and Joint Replacement",
        "ENT": "Ear, Nose and Throat (ENT)",
        "OPH": "Ophthalmology",
        "URO": "Urology",
        "NS": "Neurosurgery",
        "ONCO": "Oncology Procedures",
        "MED": "General / Internal Medicine - Inpatient Management",
        "PULM": "Pulmonology / Respiratory",
        "DIAL": "Dialysis Services",
    }

    for spec in sorted(grouped.keys()):
        story.append(Paragraph(spec_names.get(spec, spec), s["H2"]))
        for code, name, syns, desc, incl in grouped[spec]:
            entry = (
                f"<b>{code} - {name}</b><br/>"
                f"<i>Common synonyms / billing aliases:</i> {', '.join(syns)}<br/>"
                f"<i>Description:</i> {desc}<br/>"
                f"<i>Package inclusions / exclusions:</i> {incl}"
            )
            story.append(Paragraph(entry, s["Body"]))
            story.append(small_spacer(3))

    out = os.path.join(OUT_DIR, "ppn_procedure_codes.pdf")
    build_pdf(out, story, title="PPN Procedure Codes Reference")
    print(f"  -> {out}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    make_icd10_pdf()
    make_ppn_pdf()
    print("Done.")


if __name__ == "__main__":
    main()
