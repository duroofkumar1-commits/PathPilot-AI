# PathPilot AI - Model and data card

## Intended use
Educational demonstration of an explainable student-performance estimation workflow and simple career exploration. It is intended for a hackathon prototype, classroom demonstration and local experimentation.

## Not intended for
Grading, admissions, scholarship allocation, employment screening, diagnosis, discipline, ranking students, or other high-impact decisions.

## Performance model
- Type: multivariable linear regression, trained with batch gradient descent.
- Inputs: focused study hours, attendance percentage, assignment completion ratio, previous score and sleep hours.
- Target: synthetic demonstration score from a generated mathematical rule plus random noise.
- Training data: 420 deterministic synthetic rows in `backend/data/student_performance_synthetic.csv`.
- Reproducibility: generator seed is fixed at 2026.
- Output: score clipped to [0, 100], risk band and rule-based study recommendations.
- Validation: unit tests verify output bounds and response shape. No claim of external predictive performance is made.

## Career matching
Career paths are curated examples. Ranking combines skill coverage (80%) and interest overlap (20%). Every result exposes detected matches and missing skills. The score is not a probability of employability.

## Admission assistant
A small static guidance library is searched using token overlap normalized by document length. It does not browse current university data and must point users to institution-controlled sources for final rules.

## Resume analyzer
Text is extracted from user-selected PDF/DOCX/TXT files in memory. A curated skill dictionary, common section words and action verb counts produce a rough readiness checklist. There is no proprietary ATS integration and no file retention by the application code.

## Known limitations and risks
- Synthetic training data does not represent real educational populations or causal relationships.
- Features such as sleep or study time may reflect personal circumstances and must not be used to judge a student.
- Dataset distributions and generated target formula are simplistic and may embed unrealistic assumptions.
- Career catalogue is small, English-only and not localized to every labor market.
- Admission advice may become outdated; official institution pages are authoritative.
- Scanned/image-only PDF resumes may not yield selectable text.
- The prototype lacks authentication and production-grade multi-tenant data isolation.

## Responsible next steps
Use opt-in, consented, anonymized institutional data only after governance review; evaluate subgroup error and calibration; publish a datasheet; include human review; support correction and deletion; and run a security and privacy assessment before real deployment.
