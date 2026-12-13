from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs' / 'BUILDATHON_DOCUMENTATION.docx'

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def set_cell_text(cell, text, bold=False, color='283550', size=9):
    cell.text = ''
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(str(text)); r.bold = bold; r.font.name = 'Aptos'; r.font.size = Pt(size); r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def add_table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = 'Table Grid'
    for i,h in enumerate(headers):
        set_cell_text(t.rows[0].cells[i], h, True, 'FFFFFF', 9); shade(t.rows[0].cells[i], '27345A')
    for ridx,row in enumerate(rows):
        cells=t.add_row().cells
        for i,val in enumerate(row):
            set_cell_text(cells[i], val, False, '43506A', 8.5)
            if ridx%2==1: shade(cells[i], 'F4F5FA')
    doc.add_paragraph().paragraph_format.space_after = Pt(1)
    return t

def add_bullets(doc, items):
    for item in items:
        p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(3); p.paragraph_format.left_indent=Inches(.22)
        p.add_run(item)

def add_num(doc, items):
    for item in items:
        p=doc.add_paragraph(style='List Number'); p.paragraph_format.space_after=Pt(3); p.add_run(item)

def heading(doc, title, level=1):
    p=doc.add_heading(title,level=level); p.paragraph_format.keep_with_next=True
    return p

doc=Document()
sec=doc.sections[0]
sec.top_margin=Inches(.68); sec.bottom_margin=Inches(.65); sec.left_margin=Inches(.78); sec.right_margin=Inches(.78)
styles=doc.styles
styles['Normal'].font.name='Aptos'; styles['Normal'].font.size=Pt(9.5); styles['Normal'].font.color.rgb=RGBColor(55,66,88)
styles['Normal'].paragraph_format.space_after=Pt(6); styles['Normal'].paragraph_format.line_spacing=1.12
for sty,sz,col in [('Title',34,'202B49'),('Heading 1',17,'26345A'),('Heading 2',12,'655BC6'),('Heading 3',10,'40516C')]:
    s=styles[sty]; s.font.name='Aptos Display'; s.font.size=Pt(sz); s.font.bold=True; s.font.color.rgb=RGBColor.from_string(col)
    s.paragraph_format.space_before=Pt(12 if sty!='Title' else 0); s.paragraph_format.space_after=Pt(5)

# Header / footer
header=sec.header.paragraphs[0]; header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
r=header.add_run('PATHPILOT AI  /  AIML BUILDATHON 2026'); r.bold=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor(127,130,160)
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
rr=footer.add_run('PathPilot AI  |  Project documentation  |  '); rr.font.size=Pt(8); rr.font.color.rgb=RGBColor(130,138,154)
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); footer._p.append(fld)

# Title page
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(80)
r=p.add_run('AIML BUILDATHON 2026'); r.bold=True; r.font.size=Pt(10); r.font.color.rgb=RGBColor(117,105,218)
p=doc.add_paragraph(style='Title'); p.paragraph_format.space_before=Pt(17); p.add_run('PathPilot AI')
p=doc.add_paragraph(); r=p.add_run('Your next step, made clear.'); r.font.size=Pt(17); r.font.color.rgb=RGBColor(104,95,197)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(11); r=p.add_run('AI-Powered Education and Career Intelligence Platform'); r.bold=True; r.font.size=Pt(12); r.font.color.rgb=RGBColor(48,61,86)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(28)
for label,value in [('Selected challenge','Problem Statement 1'),('Host','SVC Tech AI Solutions'),('Participant / Team','[Enter official participant or team name]'),('Public GitHub URL','[Add after repository creation]'),('Documentation version','1.0 - December 2026')]:
    r=p.add_run(label+'  '); r.bold=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor(79,88,113)
    r=p.add_run(value+'\n'); r.font.size=Pt(9); r.font.color.rgb=RGBColor(107,116,137)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(44)
r=p.add_run('PROTOTYPE DISCLOSURE'); r.bold=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor(173,132,67)
p=doc.add_paragraph('The included performance model uses synthetic data, the admission guide retrieves from a small local knowledge base, career scores are explainable catalogue matches, and resume review is heuristic. These outputs are not intended for high-stakes academic, admission or hiring decisions.')
p.paragraph_format.left_indent=Inches(.1); p.paragraph_format.right_indent=Inches(.1)
for r in p.runs: r.font.size=Pt(9); r.font.color.rgb=RGBColor(115,120,137)
doc.add_page_break()

heading(doc,'1. Project overview')
doc.add_paragraph('PathPilot AI is a student-focused education and career intelligence workspace. It brings frequently separated student workflows into one interface: admission guidance, learning analytics, career exploration, resume review and personal goal tracking. The aim is to help a student move from uncertainty to an actionable next step.')
doc.add_paragraph('The prototype is designed for individual students and small teams. Its demo profile, dashboard values and initial assessment rows are fictional sample data. SQLite stores goals and assessment entries locally; the demo does not require a paid AI service or an API key.')
heading(doc,'2. Problem statement and user need')
doc.add_paragraph('The selected buildathon challenge asks for an AI-powered education and career intelligence platform. Students commonly need to search separate sources for admission eligibility, scholarship documents, language tests, study progress, internship preparation and career requirements. This fragmented process makes it difficult to see what to do next.')
doc.add_paragraph('PathPilot AI addresses this by presenting a single student workspace with clear actions and explanations. It does not replace counsellors, university admissions offices, teachers or career professionals.')
heading(doc,'3. Proposed solution and objectives')
doc.add_paragraph('The proposed solution is a responsive web application connected to a Python API. Its objectives are to:')
add_bullets(doc,[
'Make common admission and scholarship guidance easier to discover.',
'Turn study habits and assessment history into transparent learning insights.',
'Recommend career directions using explainable skills and interests matching.',
'Review resume text for skills, common sections and practical improvement opportunities.',
'Help students convert broad ambitions into trackable learning and project goals.',
'Keep the default build free to run locally without paid API credentials.'
])
heading(doc,'4. Features and end-to-end user workflow')
add_num(doc,[
'A student opens the dashboard and reviews the sample learning snapshot, weekly focus and goals.',
'Admission Assistant retrieves general guidance about eligibility, documents, scholarships, language tests or career planning and reminds the user to verify official sources.',
'Performance Lab accepts study hours, attendance, assignment completion, previous score and sleep hours; it returns a synthetic-data regression estimate, risk band and study suggestions.',
'Career Compass ranks six example career paths based on selected skills and interests and displays matched skills, gaps and a starter roadmap.',
'Resume Analyzer extracts text from PDF, DOCX or TXT in memory and checks technical skills, common sections and action verbs.',
'My Goals lets the student create learning, project or career targets and mark them complete. Records persist in local SQLite.'
])
heading(doc,'5. System architecture')
doc.add_paragraph('The frontend is a React single-page application. It sends JSON requests and a multipart resume upload to the FastAPI backend. The backend validates requests with Pydantic, calls local intelligence services and stores assessment/goal records through SQLite. The synthetic CSV is read by the regression training routine at backend startup.')
arch=doc.add_table(rows=1,cols=1); arch.style='Table Grid'; arch.alignment=WD_TABLE_ALIGNMENT.CENTER
cell=arch.cell(0,0); shade(cell,'F1F2FA'); cell.text='''STUDENT / BROWSER\n        |\n        v\nREACT + VITE UI\n(Dashboard | Admission | Performance | Careers | Resume | Goals)\n        |  HTTP / JSON + multipart upload\n        v\nFASTAPI ROUTES + PYDANTIC VALIDATION\n        |\n        +-------------------+-------------------+\n        v                   v                   v\n    SQLITE STORE       INTELLIGENCE LAYER    RESUME PARSERS\n    (goals, scores)    regression / FAQ /    pypdf / python-docx\n                       career matching\n        |                   |\n        v                   v\nDASHBOARD DATA       EXPLAINABLE INSIGHTS'''
r=cell.paragraphs[0].runs[0]; r.font.name='Consolas'; r.font.size=Pt(8); r.font.color.rgb=RGBColor(61,70,105)
doc.add_paragraph('The prototype has no authentication or multi-user tenancy. The seeded Alex Morgan profile is demo-only and must be replaced with a properly authenticated profile system before production use.')
heading(doc,'6. Technology stack')
add_table(doc,['Layer','Technology','Purpose'],[
('Frontend','React, Vite, JavaScript','Interactive component-based browser UI'),('Design','CSS, responsive layout','Desktop and mobile experience'),('Backend','Python, FastAPI','REST endpoints and request validation'),('Validation','Pydantic','Input constraints and error responses'),('Persistence','SQLite, sqlite3','Local goal and assessment storage'),('ML','Linear regression / gradient descent','Demonstration performance estimation'),('NLP / recommendations','Token overlap, skill taxonomy','Admission FAQ retrieval and career matching'),('Document parsing','pypdf, python-docx, python-multipart','Resume text extraction'),('Testing','unittest, compile checks, GitHub Actions','Regression checks and CI')])
heading(doc,'7. AI/ML models and algorithms used')
heading(doc,'7.1 Student performance estimation',2)
doc.add_paragraph('A multivariable linear regression model is trained at backend startup with batch gradient descent. Inputs are study hours, attendance, assignment completion rate, previous score and sleep hours. Features are standardized before fitting. The output is clamped to 0-100 and mapped to On track, Needs attention or At risk. The fitted model uses the included synthetic data only; no real predictive accuracy is claimed.')
heading(doc,'7.2 Admission assistant',2)
doc.add_paragraph('This is retrieval-based question answering over a small curated guidance library. Query and document tokens are counted and overlap is normalized by document length. The best matching entry is returned with a topic and retrieval score. It is not a generative LLM and not a live university database.')
heading(doc,'7.3 Career recommendation engine',2)
doc.add_paragraph('An explainable weighted score combines skill coverage (80%) and interest overlap (20%). Each result also includes matched skills, missing skills and a three-step starter roadmap. The score is not an employability probability.')
heading(doc,'7.4 Resume analyzer',2)
doc.add_paragraph('A deterministic heuristic uses a curated skill dictionary, common section names and action-verb counts to produce a readiness checklist. It is not connected to a commercial ATS.')
heading(doc,'8. Dataset information')
doc.add_paragraph('The training file `backend/data/student_performance_synthetic.csv` contains 420 deterministic generated rows: five input features and one synthetic target score. `scripts/generate_dataset.py` regenerates it with a fixed random seed (2026). The target uses a simple illustrative formula plus random noise.')
doc.add_paragraph('No real student records, personally identifiable data, institutional records or proprietary third-party datasets are included. This dataset is not representative of student populations. Real-world use would require consent, lawful data access, governance review, representative data, bias/error analysis and independent validation.')
heading(doc,'9. API integrations and endpoint summary')
doc.add_paragraph('The prototype does not call paid external AI services. Its API is local and documented by FastAPI at `/docs`.')
add_table(doc,['Method','Endpoint','Purpose'],[
('GET','/api/health','Service health'),('GET','/api/dashboard','Demo profile, summary, activity, assessments and goals'),('GET / POST','/api/assessments','Read or add an assessment'),('POST','/api/predict','Performance estimate and study recommendations'),('POST','/api/admission-assistant','Retrieve admissions guidance'),('POST','/api/career-recommendations','Rank paths for selected skills and interests'),('POST','/api/resume/analyze','Parse and review PDF, DOCX or TXT resume'),('GET / POST','/api/goals','Read or create goals'),('PATCH','/api/goals/{goal_id}','Toggle goal completion')])
doc.add_paragraph('The frontend uses VITE_API_URL to configure the backend URL. The backend uses CORS_ORIGINS for allowed browser origins. Do not commit secrets or private API keys; none are required for the included version.')
heading(doc,'10. Engineering challenges, constraints and limitations')
add_bullets(doc,[
'Trust and explainability: the app identifies whether a feature is retrieval, regression or heuristic rather than making vague AI claims.',
'Data scarcity: an approved real student dataset is not available; a deterministic synthetic dataset enables a reproducible demo only.',
'Changing admission information: university deadlines, fees and eligibility change; official institution pages remain authoritative.',
'Resume extraction: scanned PDFs may not contain selectable text. OCR is not included.',
'Coverage: the career catalogue and admissions content are intentionally small and English-language.',
'Production readiness: authentication, multi-tenant access controls, rate limiting, privacy controls, stronger audit logging, database migrations and deployment hardening remain future work.',
'Evaluation: unit tests check code behaviour and output constraints; external predictive performance, fairness and live admissions correctness are not established.'
])
heading(doc,'11. Testing and validation')
doc.add_paragraph('Backend unit tests cover bounded performance output, career result explainability, scholarship guidance retrieval and resume skill detection. Python compile checks validate backend source. The repository includes a GitHub Actions workflow for backend checks and a frontend production build on push and pull request.')
heading(doc,'Manual acceptance test checklist',2)
add_bullets(doc,[
'Open dashboard and confirm seeded sample data is displayed.',
'Add an assessment and verify it appears in dashboard data.',
'Ask the admission assistant a scholarship question and check the official-source reminder.',
'Change performance inputs and confirm output remains between 0 and 100.',
'Select skills/interests and verify matched skills and gaps are returned.',
'Upload a text-based PDF, DOCX or TXT resume and verify text extraction.',
'Add a goal, refresh, confirm persistence and toggle its completion.',
'Try unsupported and oversized uploads and confirm readable errors.'
])
heading(doc,'12. Deployment, security, screenshots and future work')
heading(doc,'Local deployment',2)
doc.add_paragraph('Run the FastAPI backend with `uvicorn app.main:app --reload --port 8000` from `backend/`, then run `npm install` and `npm run dev` from `frontend/`. Full commands for Windows, macOS and Linux are in the root README.')
heading(doc,'Security and privacy',2)
doc.add_paragraph('No secrets are required. Keep `.env` out of Git, configure CORS to the exact deployed origin, use HTTPS, validate uploads and implement authentication/authorization before enabling multiple real users. The current resume parser processes files in memory and does not write them to permanent storage.')
heading(doc,'Screenshots',2)
doc.add_paragraph('The images below are static UI preview captures rendered from the project CSS and representative HTML content. They are not browser captures of the React application running. Replace them with fresh screenshots from the running application before final hackathon submission.')
for fname,cap in [('dashboard-preview.png','Figure 1. PathPilot AI dashboard - static UI preview.'),('career-compass-preview.png','Figure 2. Career Compass - static UI preview.')]:
    path=ROOT/'submission'/'screenshots'/fname
    if path.exists():
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path),width=Inches(6.55))
        cp=doc.add_paragraph(cap); cp.alignment=WD_ALIGN_PARAGRAPH.CENTER
        for r in cp.runs: r.italic=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor(125,130,150)
heading(doc,'Future improvements',2)
add_bullets(doc,[
'Secure student accounts and role-based access; migrate to a managed database.',
'Add university-specific admission records with source URLs, retrieval dates and update workflows.',
'Use a consented, representative dataset and perform formal validation and subgroup error analysis.',
'Expand career paths, multilingual content, downloadable study plans and accessible UI patterns.',
'Add explainable resume-to-role matching and independent security, accessibility and fairness reviews.'
])
heading(doc,'Final submission checklist',2)
add_bullets(doc,[
'Add official participant/team details and the final public GitHub URL.',
'Create a public repository and push the source code.',
'Replace static preview images with screenshots from the running application.',
'Confirm no `.env`, private API keys, passwords or personal records are committed.',
'Test the public repository from a fresh clone and submit the documentation and screenshots.'
])

# Prevent rows from splitting across pages when possible
for table in doc.tables:
    for row in table.rows:
        trPr=row._tr.get_or_add_trPr(); cant=OxmlElement('w:cantSplit'); trPr.append(cant)

doc.core_properties.title='PathPilot AI - AIML Buildathon 2026 Documentation'
doc.core_properties.subject='AI-Powered Education and Career Intelligence Platform'
doc.core_properties.author='PathPilot AI project team'
doc.save(OUT)
print(OUT)
