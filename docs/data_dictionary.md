Hospital Intelligence Platform – Data Dictionary (Version 1.0)

Overview

This document defines the standard database schema for the Hospital
Intelligence Platform. It serves as the single source of truth for
database design, ETL, validation, analytics, machine learning, and
dashboard development.

All incoming data (CSV, Excel, JSON, API) must be transformed to match
this specification before being inserted into the database.

============================================================ TABLE:
Patients ============================================================

Purpose: Stores permanent patient demographic information. Each patient
appears once.

Field | Description | Type | Required | Example | Validation

PatientID | Unique patient identifier | INTEGER | Yes | 100245 | Primary
Key, unique, positive FirstName | Patient first name | VARCHAR(50) | Yes
| John | 1–50 alphabetic characters LastName | Patient last name |
VARCHAR(50) | Yes | Smith | 1–50 alphabetic characters DateOfBirth |
Date of birth | DATE | Yes | 1998-03-17 | Cannot be in the future Gender
| Patient gender | VARCHAR(20) | Yes | Male | Male/Female/Other/Unknown
HeightCM | Height in cm | DECIMAL(5,2) | No | 178.5 | 30–300 WeightKG |
Weight in kg | DECIMAL(5,2) | No | 72.3 | 0.5–500 BloodType | Blood
group | VARCHAR(3) | No | O+ | Valid blood type

============================================================ TABLE:
Admissions ============================================================

Purpose: Stores every hospital admission.

AdmissionID | Unique admission ID | INTEGER | Yes | 45891 | Primary Key
PatientID | Patient reference | INTEGER | Yes | 100245 | FK -> Patients
AdmissionDate | Admission datetime | DATETIME | Yes | 2026-06-25 13:42 |
Valid datetime DischargeDate | Discharge datetime | DATETIME | No |
2026-06-28 10:30 | After AdmissionDate Department | Department |
VARCHAR(50) | Yes | Emergency | Approved department ReasonForVisit |
Initial complaint | VARCHAR(255) | Yes | Chest Pain | Max 255 chars
Outcome | Final outcome | VARCHAR(30) | Yes | Discharged | Approved
outcome

============================================================ TABLE:
Diagnoses ============================================================

DiagnosisID | INTEGER | PK AdmissionID | INTEGER | FK -> Admissions
DiagnosisCode | VARCHAR(10) | Optional ICD-10 code DiagnosisName |
VARCHAR(100) | Required DiagnosisDate | DATETIME | Must not be before
AdmissionDate

============================================================ TABLE:
Vitals ============================================================

VitalID | INTEGER | PK AdmissionID | INTEGER | FK -> Admissions
RecordedAt | DATETIME HeartRate | INTEGER | 20–250 bpm SystolicBP |
INTEGER | 50–300 DiastolicBP | INTEGER | 30–200 TemperatureC |
DECIMAL(4,1) | 25.0–45.0 °C RespiratoryRate | INTEGER | 5–80
OxygenSaturation | INTEGER | 0–100%

============================================================ TABLE:
Treatments ============================================================

TreatmentID | INTEGER | PK AdmissionID | INTEGER | FK -> Admissions
TreatmentDate | DATETIME TreatmentType |
Medication/Procedure/Therapy/Observation/Surgery MedicationName |
Optional Dosage | Optional ProcedureName | Optional DoctorName |
Optional

============================================================ APPROVED
VALUES ============================================================

Gender: - Male - Female - Other - Unknown

Blood Types: - A+, A-, B+, B-, AB+, AB-, O+, O-

Departments: - Emergency - ICU - General Medicine - Cardiology -
Neurology - Orthopedics - Pediatrics - Oncology - Radiology - Surgery

Outcomes: - Admitted - Discharged - Transferred - Deceased - Left
Against Medical Advice

Treatment Types: - Medication - Procedure - Therapy - Observation -
Surgery

============================================================ DATA
VALIDATION RULES
============================================================

Required: PatientID, AdmissionID, AdmissionDate, Department, Outcome,
DiagnosisName, DiagnosisDate, RecordedAt, TreatmentType, TreatmentDate.

Reject duplicate primary keys.

Date Rules: - DateOfBirth cannot be in the future. - DischargeDate must
be after AdmissionDate. - DiagnosisDate, TreatmentDate and RecordedAt
cannot be before AdmissionDate.

Physiological Limits: Height: 30–300 cm Weight: 0.5–500 kg Heart Rate:
20–250 bpm Systolic BP: 50–300 mmHg Diastolic BP: 30–200 mmHg
Temperature: 25.0–45.0 °C Respiratory Rate: 5–80 breaths/min Oxygen
Saturation: 0–100%

============================================================
RELATIONSHIPS
============================================================

Patients | +–< Admissions | +–< Diagnoses +–< Vitals +–< Treatments

============================================================ ETL
WORKFLOW ============================================================

1.  Extract data.
2.  Standardize field names and values.
3.  Validate records.
4.  Reject or flag invalid records.
5.  Load clean data into SQL database.
