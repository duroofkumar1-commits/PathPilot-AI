# PathPilot AI

**Your next step, made clear.** An AI-assisted education and career intelligence workspace built for AIML Buildathon 2026 - Problem Statement 1.

PathPilot AI brings student planning into one practical workspace: an admission guidance assistant, a transparent performance-estimation demo, explainable career recommendations, a resume structure/skills review, and trackable learning goals.

> **Honesty note:** The app uses a small retrieval knowledge base and explainable local algorithms. Its performance model is trained on a clearly labeled synthetic dataset, not real student records. Resume scoring is a heuristic checklist, not a commercial ATS result. The product is a buildathon prototype and must not be used for high-stakes decisions.

## Features

- **Student dashboard:** progress snapshot, recent assessments, weekly study activity, goals and quick tools.
- **Admission assistant:** retrieves relevant guidance about eligibility, applications, documents, scholarships, language tests and career planning. No paid LLM/API key required.
- **Performance lab:** a linear-regression model (gradient descent) estimates a demonstration score from study hours, attendance, assignment completion, previous score and sleep. It returns a risk band and recommendations.
- **Career compass:** compares selected skills/interests with a curated career catalogue and explains matched skills, gaps and a three-step starter roadmap.
- **Resume analyzer:** extracts text from PDF/DOCX/TXT, detects known technical skills and common sections, and returns improvement suggestions.
- **Goals:** create and complete learning/project/career goals, persisted in SQLite.
- **Privacy-first prototype:** uploaded resumes are parsed in memory and are not written to permanent storage. No secret keys are required.

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, JavaScript, responsive CSS |
| Backend | Python, FastAPI, Pydantic |
| Persistence | SQLite (Python standard library) |
| ML | Synthetic-data linear regression trained with batch gradient descent |
| NLP / recommendations | Token overlap retrieval, curated skill taxonomy, explainable weighted matching |
| Document parsing | pypdf, python-docx, python-multipart |
| Tests | Python unittest + compile checks |

## Run locally

Requirements: Python 3.10+ and Node.js 20.19+ (or 22.12+).

### 1. Start the backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API health: `http://localhost:8000/api/health`  
Interactive API docs: `http://localhost:8000/docs`

### 2. Start the frontend in a second terminal

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

Optional frontend API override: copy `frontend/.env.example` to `frontend/.env` and set `VITE_API_URL`. Optional backend settings are documented in `backend/.env.example`.

### 3. Run checks

```bash
cd backend
python -m unittest discover -s tests -v
python -m compileall app
```

```bash
cd frontend
npm run build
```

## Repository map

```text
PathPilot-AI/
├── backend/
│   ├── app/                 # FastAPI routes, SQLite data access, ML/NLP services
│   ├── data/                # Reproducible synthetic demo dataset
│   └── tests/               # Unit tests
├── frontend/
│   └── src/                 # React app, API client and responsive styles
├── docs/                    # Buildathon technical documentation and model card
├── scripts/                 # Dataset generation helper
└── submission/              # Screenshot evidence placeholder / guidance
```

## Data and model transparency

- `backend/data/student_performance_synthetic.csv` contains 420 generated records. It is synthetic and reproducible with `python scripts/generate_dataset.py`.
- The regression is fitted at backend startup using batch gradient descent. The features are standardized using fixed demonstration means/scales. The returned score is clamped to 0-100.
- Career matching uses a weighted score: 80% skill coverage and 20% interest overlap. The score is an explainable compatibility indicator, not a hiring probability.
- Admission guidance is retrieved from a small built-in knowledge base. It is not a live search and does not replace official university information.
- Resume analysis uses keyword and section heuristics. It does not rank a candidate or guarantee an ATS outcome.

See [`docs/BUILDATHON_DOCUMENTATION.md`](docs/BUILDATHON_DOCUMENTATION.md) for the 12-part submission documentation and [`docs/MODEL_CARD.md`](docs/MODEL_CARD.md) for limitations.

## Security and deployment notes

- Do not commit `.env`, API keys, passwords, personal resumes, or real student records.
- The demo has no authentication. Add authentication, authorization, rate limiting, consent, retention controls and production database migrations before real multi-user deployment.
- Configure `CORS_ORIGINS` for the exact deployed frontend origin. Use HTTPS in production.
- Use institution-approved data sources and obtain permission before importing student or admissions data.

## Buildathon alignment

**Problem statement:** AI-Powered Education and Career Intelligence Platform.  
**Implemented areas:** admission guidance, performance estimation, career recommendations and resume analysis, with a student dashboard to connect the workflows.  
**Submission evidence:** provide screenshots from the running app and keep the repository public. The Word documentation accompanies this repository.

## License

MIT - see [`LICENSE`](LICENSE).

## Publish to GitHub

Create a new **public** repository named `PathPilot-AI` in your GitHub account (leave it empty; do not add a README or license in the GitHub form). From this project folder, run:

```bash
git init
git add .
git commit -m "Initial PathPilot AI buildathon project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/PathPilot-AI.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username. Do not add personal resumes, student records or secrets to the repository.
