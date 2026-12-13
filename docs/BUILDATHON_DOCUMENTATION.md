# PathPilot AI - Buildathon Project Documentation

**Event:** AIML Buildathon 2026 - SVC Tech AI Solutions  
**Selected problem statement:** Problem Statement 1 - AI-Powered Education and Career Intelligence Platform  
**Project title:** PathPilot AI - Your next step, made clear  
**Participant/team:** Add the official participant or team names before submission  
**Repository:** Add the final public GitHub URL after repository creation  

> **Prototype disclosure:** The application is a working-source prototype. The performance estimator is trained on synthetic data, the admission assistant retrieves from a small built-in guidance library, career matches are explainable catalogue scores, and resume review is heuristic. None of these outputs should be treated as a high-stakes academic, admission or hiring decision.

## 1. Project overview

PathPilot AI is a student-focused education and career intelligence workspace. It brings frequently separated student workflows into one interface: admission guidance, learning analytics, career exploration, resume review and personal goal tracking. The aim is to help a student move from uncertainty to an actionable next step.

The prototype is designed for individual students and small teams. Its demo profile, dashboard values and initial assessment rows are fictional sample data. SQLite stores goals and assessment entries locally; the demo does not require a paid AI service or an API key.

## 2. Problem statement and user need

The selected buildathon challenge asks for an AI-powered education and career intelligence platform. Students commonly need to search separate sources for admission eligibility, scholarship documents, language tests, study progress, internship preparation and career requirements. This fragmented process makes it difficult to see what to do next.

PathPilot AI addresses this by presenting a single student workspace with clear actions and explanations. It deliberately avoids claiming to replace counsellors, university admissions offices, teachers or career professionals.

## 3. Proposed solution and objectives

The proposed solution is a responsive web application connected to a Python API.

Objectives:
- Make common admission and scholarship guidance easier to discover.
- Turn study habits and assessment history into transparent learning insights.
- Recommend career directions using explainable skills and interests matching.
- Review resume text for skills, common sections and practical improvement opportunities.
- Help students convert broad ambitions into trackable learning and project goals.
- Keep the default build free to run locally without paid API credentials.

## 4. Features and end-to-end user workflow

1. A student opens the dashboard and reviews the sample learning snapshot, weekly focus and goals.
2. In Admission Assistant, the student asks about eligibility, application documents, scholarships, language tests or career planning. The backend retrieves a relevant entry from its local guidance library and returns a source-verification reminder.
3. In Performance Lab, the student enters study hours, attendance, assignment completion, a previous score and sleep hours. The backend returns a synthetic-data regression estimate, a broad risk band and suggested habits.
4. In Career Compass, the student selects skills and interests. A weighted matching algorithm ranks six example career paths and displays matched skills, gaps and a starter roadmap.
5. In Resume Analyzer, the student uploads a PDF, DOCX or TXT file. Text is extracted in memory and reviewed for technical skills, common sections and action verbs.
6. In My Goals, the student adds learning, project or career targets and marks them completed. These records persist in the local SQLite database.

## 5. System architecture

The frontend is a React single-page application. It sends JSON requests and a multipart resume upload to the FastAPI backend. The backend validates requests with Pydantic, calls the local intelligence services and stores assessment/goal records through SQLite. The synthetic CSV is read by the regression training routine at backend startup.

```text
Student / Browser
       |
       v
React + Vite UI (Dashboard, Assistant, Performance, Careers, Resume, Goals)
       |
       | HTTP / JSON + multipart/form-data
       v
FastAPI routes + Pydantic validation
       |                 |                    |
       v                 v                    v
SQLite store       Intelligence layer     Resume parsers
(goals, results)   - regression           - pypdf
                   - retrieval            - python-docx
                   - career matching
       |                 |
       v                 v
Dashboard data     Recommendations + explanations
```

The prototype has no authentication or multi-user tenancy. The seeded `Alex Morgan` profile is demo-only and must be replaced with a properly authenticated profile system before production use.

## 6. Technology stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | React, Vite, JavaScript | Interactive, component-based browser UI |
| Design | CSS, responsive layout | Desktop and mobile layout |
| Backend | Python, FastAPI | REST endpoints and request validation |
| Validation | Pydantic | Input constraints and error responses |
| Persistence | SQLite, Python `sqlite3` | Local goal and assessment storage |
| ML | Pure-Python linear regression / gradient descent | Demonstration performance estimation |
| NLP/retrieval | Token overlap and normalized scoring | Admission FAQ retrieval |
| Career logic | Weighted skill and interest matching | Explainable recommendations |
| File processing | pypdf, python-docx, python-multipart | Text extraction from uploaded resumes |
| Testing | unittest, compile checks, GitHub Actions | Regression checks and CI workflow |

## 7. AI/ML models and algorithms used

**Student performance estimation:** multivariable linear regression trained at backend startup with batch gradient descent. Inputs are study hours, attendance, assignment completion rate, previous score and sleep hours. Features are standardized before fitting. The output is clamped to 0-100 and mapped to a broad `On track`, `Needs attention` or `At risk` band. The fitted model uses the included synthetic data only; no real predictive accuracy is claimed.

**Admission assistant:** retrieval-based question answering over a small curated set of admissions guidance entries. Query/document tokens are counted and the overlap is normalized by document lengths. The best matching entry is returned with a topic and confidence-like retrieval score. This is retrieval, not a generative LLM and not a live university database.

**Career recommendation engine:** a weighted, explainable similarity score. Skill coverage contributes 80% and interest overlap contributes 20%. The interface also returns matched skills, missing skills and a three-step starter roadmap. The score is not an employability probability.

**Resume analyzer:** deterministic text heuristics. A curated skill dictionary detects relevant terms; common section names and action verbs contribute to a readiness checklist score. It is not connected to a commercial ATS.

## 8. Dataset information

The model training file is `backend/data/student_performance_synthetic.csv` with 420 deterministic generated rows. It contains five input columns and one synthetic target score. `scripts/generate_dataset.py` regenerates the file using a fixed random seed (2026). The target was generated from a simple illustrative formula plus random noise.

No real student records, personally identifiable data, institutional records or third-party proprietary datasets are included. The dataset is intentionally synthetic for reproducible development and should not be interpreted as representative of student populations. Before any real-world use, the project would require consent, lawful data access, an appropriate governance review, a representative dataset, bias/error analysis and an independently evaluated model.

## 9. API integrations and endpoint summary

The prototype does not call paid external AI services. Its API surface is local and documented by FastAPI at `/docs`.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Service health |
| GET | `/api/dashboard` | Demo profile, summary, activity, assessments and goals |
| GET / POST | `/api/assessments` | Read or add an assessment |
| POST | `/api/predict` | Performance estimate and study recommendations |
| POST | `/api/admission-assistant` | Retrieve admissions guidance |
| POST | `/api/career-recommendations` | Rank paths for selected skills and interests |
| POST | `/api/resume/analyze` | Parse and review PDF, DOCX or TXT resume |
| GET / POST | `/api/goals` | Read or create goals |
| PATCH | `/api/goals/{goal_id}` | Toggle goal completion |

The frontend uses `VITE_API_URL` to configure the backend URL. The backend uses `CORS_ORIGINS` for allowed browser origins. Do not commit secrets or private API keys. None are required for the included version.

## 10. Engineering challenges, constraints and limitations

- **Trust and explainability:** each intelligence feature exposes the type of method it uses and its limits rather than describing a heuristic as a powerful general AI model.
- **Data scarcity:** the project has no approved real student dataset. A deterministic synthetic dataset is included for a reproducible ML workflow, with clear warnings.
- **Changing admission information:** university deadlines, fees and eligibility change frequently. The built-in library provides general checklists and directs students to official institution pages.
- **Resume extraction:** scanned PDFs may not contain selectable text. OCR is not included; the user should upload a text-based file.
- **Coverage:** the career catalogue and admissions content are intentionally small and English-language.
- **Production readiness:** authentication, multi-tenant access controls, rate limiting, privacy controls, stronger audit logging, database migrations and deployment hardening are still required.
- **Evaluation:** unit tests check function behaviour and output constraints; external predictive performance, demographic fairness and live admissions correctness have not been established.

## 11. Testing and validation

The backend unit tests cover bounded performance output, career result explainability, scholarship guidance retrieval and resume skill detection. Python compile checks validate the backend source. The repository includes a GitHub Actions workflow to run backend checks and a frontend production build on push and pull request.

Recommended manual acceptance tests:
- Open the dashboard and confirm seeded sample data is displayed.
- Add an assessment and verify it appears in the dashboard/assessment list.
- Ask the admission assistant a scholarship question and check for an official-source reminder.
- Change performance inputs and confirm output remains between 0 and 100.
- Select skills/interests and verify matched skills and gaps are returned.
- Upload a text-based PDF, DOCX or TXT resume and verify text is extracted.
- Add a goal, refresh, and confirm the SQLite record remains; toggle completion.
- Try unsupported file types and oversized uploads and confirm a readable error.

## 12. Deployment, security, screenshots and future work

**Local deployment:** run the FastAPI backend with `uvicorn app.main:app --reload --port 8000` from `backend/`, then run `npm install` and `npm run dev` from `frontend/`. See the root README for complete Windows/macOS/Linux commands.

**Security:** no secrets are required. Keep `.env` out of Git, configure CORS to the exact deployed origin, use HTTPS, validate uploads, and apply authentication/authorization before enabling multiple real users. The prototype parses uploaded resume files in memory and does not write them to permanent storage.

**Screenshots:** the `submission/screenshots/` folder contains two static UI preview captures rendered from the project's CSS and representative HTML content. They are visual previews, not browser captures of the React app running. Replace them with fresh screenshots from the running application before final hackathon submission.

**Future improvements:** secure student accounts; use a managed database; add university-specific admissions records with source URLs and update dates; add a consented, representative performance dataset and formal validation; expand careers and multilingual support; provide downloadable study plans; add explainable resume-role matching; and run accessibility, security and fairness reviews.

---

## Submission checklist

- [ ] Add official participant/team details to the application form.
- [ ] Create a **public** GitHub repository and place the source code in it.
- [ ] Replace the preview images with real screenshots of the running app.
- [ ] Review the documentation and remove any information that is not accurate for the final build.
- [ ] Confirm no `.env`, private API keys, passwords or personal records are committed.
- [ ] Test the public repository from a fresh clone.
- [ ] Submit the public repository URL, screenshots and this DOCX/PDF documentation through the official form.
