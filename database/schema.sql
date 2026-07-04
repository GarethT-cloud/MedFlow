--Patients
CREATE TABLE IF NOT EXISTS Patients(
    PatientID INTEGER PRIMARY KEY,
    FirstName VARCHAR(255) NOT NULL,
    LastName VARCHAR(255) NOT NULL,
    DateOfBirth DATE NOT NULL,
    Gender VARCHAR(20) NOT NULL,
    HeightCM DECIMAL(5,2),
    WeightKG DECIMAL(5,2),
    BloodType VARCHAR(3)
);


-- Admissions
CREATE TABLE IF NOT EXISTS Admissions(
    AdmissionID INTEGER PRIMARY KEY,
    PatientID INTEGER NOT NULL REFERENCES Patients(PatientID),
    AdmissionDate DATETIME NOT NULL,
    DischargeDate DATETIME,
    Department VARCHAR(50) NOT NULL,
    ReasonForVisit VARCHAR(255) NOT NULL,
    Outcome VARCHAR(30) NOT NULL
);


-- Diagnoses
CREATE TABLE IF NOT EXISTS Diagnoses(
    DiagnosisID INTEGER PRIMARY KEY,
    AdmissionID INTEGER NOT NULL REFERENCES Admissions(AdmissionID),
    DiagnosisCode VARCHAR(10),
    DiagnosisName VARCHAR(100),
    DiagnosisDate DATETIME
);


-- Vitals
CREATE TABLE IF NOT EXISTS Vitals(
    VitalID INTEGER PRIMARY KEY,
    AdmissionID INTEGER NOT NULL REFERENCES Admissions(AdmissionID),
    RecordedAt DATETIME NOT NULL,
    HeartRate INTEGER,
    SystolicBP INTEGER,
    DiastolicBP INTEGER,
    TemperatureC DECIMAL(4,1),
    RespiratoryRate INTEGER,
    OxygenSaturation INTEGER
);


-- Treatments
CREATE TABLE IF NOT EXISTS Treatments(
    TreatmentID INTEGER PRIMARY KEY,
    AdmissionID INTEGER NOT NULL REFERENCES Admissions(AdmissionID),
    TreatmentDate DATETIME NOT NULL,
    TreatmentType VARCHAR(50) NOT NULL,
    MedicationName VARCHAR(100),
    Dosage VARCHAR(50),
    ProcedureName VARCHAR(100),
    DoctorName VARCHAR(100)
);



-- Admissions
CREATE INDEX IF NOT EXISTS idx_admissions_patientid
ON Admissions (PatientID);

CREATE INDEX IF NOT EXISTS idx_admissions_date
ON Admissions (AdmissionDate);

CREATE INDEX IF NOT EXISTS idx_department_date
ON Admissions (Department, AdmissionDate);


-- Diagnoses
CREATE INDEX IF NOT EXISTS idx_diagnoses_admissionid
ON Diagnoses (AdmissionID);

CREATE INDEX IF NOT EXISTS idx_diagnoses_name
ON Diagnoses (DiagnosisName);


-- Vitals
CREATE INDEX IF NOT EXISTS idx_vitals_admission_recorded
ON Vitals (AdmissionID, RecordedAt);


-- Treatments
CREATE INDEX IF NOT EXISTS idx_treatments_admissionid
ON Treatments (AdmissionID);

CREATE INDEX IF NOT EXISTS idx_treatments_type
ON Treatments (TreatmentType);

CREATE INDEX IF NOT EXISTS idx_treatments_medication
ON Treatments (MedicationName);