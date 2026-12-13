from __future__ import annotations
import io
import os
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from .database import get_db, init_db
from .intelligence import answer_admission_question, analyze_resume_text, predict_performance, recommend_careers

app = FastAPI(title="PathPilot AI API", version="1.0.0", description="Student education and career intelligence API")
origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
app.add_middleware(CORSMiddleware, allow_origins=[o.strip() for o in origins], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def startup():
    init_db()

class PredictionInput(BaseModel):
    study_hours: float = Field(ge=0, le=10)
    attendance: float = Field(ge=0, le=100)
    assignment_rate: float = Field(ge=0, le=1)
    previous_score: float = Field(ge=0, le=100)
    sleep_hours: float = Field(default=7, ge=0, le=12)

class AdmissionInput(BaseModel):
    question: str = Field(min_length=3, max_length=1000)

class CareerInput(BaseModel):
    skills: list[str] = Field(default_factory=list, max_length=50)
    interests: list[str] = Field(default_factory=list, max_length=20)

class AssessmentInput(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    subject: str = Field(min_length=2, max_length=80)
    score: float = Field(ge=0)
    max_score: float = Field(gt=0)
    study_hours: float = Field(ge=0, le=10)
    attendance: float = Field(ge=0, le=100)
    assignment_rate: float = Field(ge=0, le=1)

class GoalInput(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    category: str = Field(default="Learning", max_length=40)

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "PathPilot AI", "version": "1.0.0"}

@app.get("/api/dashboard")
def dashboard():
    with get_db() as conn:
        assessments = [dict(r) for r in conn.execute("SELECT * FROM assessments ORDER BY id DESC LIMIT 6").fetchall()]
        goals = [dict(r) for r in conn.execute("SELECT * FROM goals ORDER BY id DESC").fetchall()]
        all_scores = conn.execute("SELECT score, max_score FROM assessments").fetchall()
    average = round(sum((r["score"] / r["max_score"])*100 for r in all_scores) / max(1, len(all_scores)))
    completed = sum(g["completed"] for g in goals)
    return {
        "student": {"name": "Alex Morgan", "program": "Computer Science", "semester": "Semester 3", "avatar": "AM"},
        "summary": {"average_score": average, "assessments": len(all_scores), "goals_completed": completed, "goals_total": len(goals), "weekly_study_hours": 18.5},
        "recent_assessments": assessments, "goals": goals,
        "weekly_activity": [{"day": d, "hours": h} for d, h in zip(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],[2.2,3.1,1.4,3.8,2.6,3.4,2.0])],
    }

@app.get("/api/assessments")
def get_assessments():
    with get_db() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM assessments ORDER BY id DESC").fetchall()]

@app.post("/api/assessments")
def add_assessment(body: AssessmentInput):
    if body.score > body.max_score:
        raise HTTPException(status_code=422, detail="Score cannot be greater than maximum score.")
    with get_db() as conn:
        cur = conn.execute("INSERT INTO assessments(title,subject,score,max_score,study_hours,attendance,assignment_rate) VALUES(?,?,?,?,?,?,?)", (body.title, body.subject, body.score, body.max_score, body.study_hours, body.attendance, body.assignment_rate))
        row = conn.execute("SELECT * FROM assessments WHERE id=?", (cur.lastrowid,)).fetchone()
    return dict(row)

@app.post("/api/predict")
def predict(body: PredictionInput):
    return predict_performance(body.model_dump())

@app.post("/api/admission-assistant")
def admission_assistant(body: AdmissionInput):
    return answer_admission_question(body.question)

@app.post("/api/career-recommendations")
def careers(body: CareerInput):
    return {"recommendations": recommend_careers(body.skills, body.interests)}

@app.post("/api/resume/analyze")
async def resume_analyze(file: UploadFile = File(...)):
    name = (file.filename or "").lower()
    raw = await file.read()
    if len(raw) > 5 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File is larger than 5 MB.")
    try:
        if name.endswith(".txt"):
            text = raw.decode("utf-8", errors="ignore")
        elif name.endswith(".pdf"):
            from pypdf import PdfReader
            reader = PdfReader(io.BytesIO(raw))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
        elif name.endswith(".docx"):
            from docx import Document
            doc = Document(io.BytesIO(raw))
            text = "\n".join(p.text for p in doc.paragraphs)
        else:
            raise HTTPException(status_code=415, detail="Upload a PDF, DOCX or TXT resume.")
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Could not read the resume: {exc}") from exc
    if not text.strip():
        raise HTTPException(status_code=400, detail="No selectable text found. Try exporting the resume as a text-based PDF or DOCX.")
    return analyze_resume_text(text)

@app.get("/api/goals")
def get_goals():
    with get_db() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM goals ORDER BY id DESC").fetchall()]

@app.post("/api/goals")
def add_goal(body: GoalInput):
    with get_db() as conn:
        cur = conn.execute("INSERT INTO goals(title,category) VALUES(?,?)", (body.title, body.category))
        row = conn.execute("SELECT * FROM goals WHERE id=?", (cur.lastrowid,)).fetchone()
    return dict(row)

@app.patch("/api/goals/{goal_id}")
def toggle_goal(goal_id: int):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM goals WHERE id=?", (goal_id,)).fetchone()
        if not row: raise HTTPException(status_code=404, detail="Goal not found")
        conn.execute("UPDATE goals SET completed=? WHERE id=?", (0 if row["completed"] else 1, goal_id))
        updated = conn.execute("SELECT * FROM goals WHERE id=?", (goal_id,)).fetchone()
    return dict(updated)
