"""Explainable, API-key-free intelligence services for PathPilot AI.

The performance estimator is trained with deterministic synthetic data. It is a
learning/demo model, not a validated education assessment instrument.
"""
from __future__ import annotations

import csv
import math
import re
from pathlib import Path
from collections import Counter
from typing import Any

# A compact, deterministic synthetic dataset generator and gradient-descent model.
_FEATURES = ["study_hours", "attendance", "assignment_rate", "previous_score", "sleep_hours"]
_MEAN = [3.2, 82.0, 0.78, 66.0, 7.0]
_SCALE = [1.8, 15.0, 0.22, 18.0, 1.5]


def _synthetic_rows(n: int = 420) -> list[tuple[list[float], float]]:
    dataset = Path(__file__).resolve().parents[1] / "data" / "student_performance_synthetic.csv"
    if dataset.exists():
        with dataset.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            rows = []
            for row in reader:
                features = [float(row[name]) for name in _FEATURES]
                rows.append((features, float(row["target_score"])))
            if rows:
                return rows
    # Deterministic fallback for source-only deployments where the CSV is absent.
    import random
    rng = random.Random(2026)
    rows = []
    for _ in range(n):
        h, attendance, assignment, previous, sleep = rng.uniform(0, 8), rng.uniform(35, 100), rng.uniform(.15, 1), rng.uniform(25, 98), rng.uniform(4, 9)
        score = max(0.0, min(100.0, 7 + 3.8*h + .22*attendance + 20*assignment + .34*previous + 1.05*sleep - 11.5 + rng.gauss(0, 5)))
        rows.append(([h, attendance, assignment, previous, sleep], score))
    return rows


def _train_linear_model() -> tuple[float, list[float]]:
    rows = _synthetic_rows()
    weights = [0.0] * (len(_FEATURES) + 1)  # bias + standardized features
    learning_rate = 0.035
    for _ in range(1800):
        gradients = [0.0] * len(weights)
        for raw, target in rows:
            x = [1.0] + [(v - m) / s for v, m, s in zip(raw, _MEAN, _SCALE)]
            prediction = sum(w * v for w, v in zip(weights, x))
            error = prediction - target
            for j, value in enumerate(x):
                gradients[j] += (2.0 / len(rows)) * error * value
        weights = [w - learning_rate*g for w, g in zip(weights, gradients)]
    return weights[0], weights[1:]


_MODEL_BIAS, _MODEL_WEIGHTS = _train_linear_model()


def predict_performance(payload: dict[str, float]) -> dict[str, Any]:
    values = [
        max(0, min(10, float(payload.get("study_hours", 0)))),
        max(0, min(100, float(payload.get("attendance", 0)))),
        max(0, min(1, float(payload.get("assignment_rate", 0)))),
        max(0, min(100, float(payload.get("previous_score", 0)))),
        max(0, min(12, float(payload.get("sleep_hours", 7)))),
    ]
    z = [(v-m)/s for v, m, s in zip(values, _MEAN, _SCALE)]
    score = max(0.0, min(100.0, _MODEL_BIAS + sum(w*x for w, x in zip(_MODEL_WEIGHTS, z))))
    risk = "On track" if score >= 72 else "Needs attention" if score >= 55 else "At risk"
    tips = []
    if values[0] < 2.5: tips.append("Build a consistent 2-3 hour focused study routine.")
    if values[1] < 75: tips.append("Improve class attendance and review missed topics weekly.")
    if values[2] < 0.8: tips.append("Complete pending assignments before starting new topics.")
    if values[3] < 60: tips.append("Use short practice tests to strengthen prerequisite concepts.")
    if values[4] < 6.5: tips.append("Protect a regular sleep schedule to support learning.")
    if not tips: tips.append("Maintain your current routine and use weekly practice tests to verify progress.")
    return {
        "predicted_score": round(score, 1),
        "risk_level": risk,
        "recommendations": tips[:4],
        "model": "Synthetic-data linear regression (gradient descent)",
        "disclaimer": "Demonstration estimate trained on synthetic data; not a real academic grade prediction.",
    }


CAREERS = [
    {"title": "AI / Machine Learning Engineer", "category": "AI & Data", "skills": ["python", "machine learning", "statistics", "numpy", "pandas", "scikit-learn", "deep learning"], "interests": ["ai", "research", "data", "automation"], "description": "Build predictive models and intelligent applications.", "roadmap": ["Strengthen Python, probability and linear algebra", "Build a scikit-learn prediction project", "Learn model evaluation and deployment"]},
    {"title": "Full-Stack Developer", "category": "Software", "skills": ["javascript", "react", "html", "css", "node", "api", "sql", "git"], "interests": ["web", "building", "product", "design"], "description": "Develop complete web products from interface to database.", "roadmap": ["Build responsive React interfaces", "Create REST APIs and database schemas", "Deploy a tested end-to-end application"]},
    {"title": "Data Analyst", "category": "AI & Data", "skills": ["python", "sql", "excel", "statistics", "pandas", "visualization", "power bi"], "interests": ["data", "business", "research", "insights"], "description": "Turn structured data into useful decisions and reports.", "roadmap": ["Practice SQL joins and aggregations", "Clean and explore a public dataset", "Build a dashboard with a written insight report"]},
    {"title": "Cybersecurity Analyst", "category": "Security", "skills": ["networking", "linux", "security", "python", "cryptography", "wireshark", "risk assessment"], "interests": ["security", "systems", "investigation", "problem solving"], "description": "Identify security weaknesses and help protect systems.", "roadmap": ["Learn networking, Linux and security fundamentals", "Practice in legal lab environments", "Document a vulnerability assessment"]},
    {"title": "Cloud / DevOps Engineer", "category": "Infrastructure", "skills": ["linux", "docker", "cloud", "ci/cd", "git", "python", "monitoring"], "interests": ["systems", "automation", "infrastructure", "reliability"], "description": "Automate deployment and operate reliable cloud services.", "roadmap": ["Learn Linux and shell scripting", "Containerize an application with Docker", "Create a CI pipeline and deploy a demo"]},
    {"title": "UI/UX Product Designer", "category": "Product", "skills": ["figma", "wireframing", "prototyping", "accessibility", "css", "user research"], "interests": ["design", "people", "creativity", "product"], "description": "Design accessible products around real user needs.", "roadmap": ["Conduct 3 user interviews", "Create wireframes and a clickable prototype", "Run a usability test and improve the design"]},
]


def recommend_careers(skills: list[str], interests: list[str]) -> list[dict[str, Any]]:
    user_skills = {s.strip().lower() for s in skills if s.strip()}
    user_interests = {s.strip().lower() for s in interests if s.strip()}
    results = []
    for career in CAREERS:
        required = set(career["skills"])
        matched = sorted(required & user_skills)
        missing = sorted(required - user_skills)
        skill_score = len(matched) / max(1, len(required))
        interest_score = len(set(career["interests"]) & user_interests) / max(1, len(career["interests"]))
        score = min(100, round(skill_score * 80 + interest_score * 20))
        results.append({**career, "match_score": score, "matched_skills": matched, "skill_gaps": missing[:5]})
    return sorted(results, key=lambda item: item["match_score"], reverse=True)


ADMISSION_KB = [
    {"q": "How do I find admission requirements and eligibility?", "a": "Start from the official admissions page of the university and open the exact program page. Check minimum grades, subject prerequisites, accepted qualifications, language requirements, deadlines and required documents. Requirements vary by institution and intake, so verify each item on the official source.", "tag": "Eligibility"},
    {"q": "What documents are commonly needed for university admission?", "a": "Common documents include academic transcripts, certificates, identity document or passport, recent photograph, personal statement, recommendation letters and proof of language proficiency where required. Some programs request a portfolio, entrance test or financial documents. Use the institution's checklist as the final authority.", "tag": "Documents"},
    {"q": "How can I apply for scholarships and financial aid?", "a": "Search the university's official scholarship page and trusted government or foundation portals. Compare eligibility, covered costs, deadlines, required essays and renewal conditions. Prepare transcripts, a clear statement of purpose, references and a realistic budget before applying.", "tag": "Scholarships"},
    {"q": "How should I prepare for IELTS or other language tests?", "a": "Confirm which test and minimum score your target program accepts. Take a diagnostic test, practise listening, reading, writing and speaking on a weekly plan, review mistakes, and book the test early enough for score delivery. Some institutions accept alternatives; check the official program page.", "tag": "Language tests"},
    {"q": "How do I create a strong resume or CV as a student?", "a": "Keep it concise and evidence-based. Add education, technical skills, projects, internships, achievements and links to demonstrable work. For each project, explain the problem, your contribution, technologies and measurable outcome. Tailor the order and keywords to the opportunity.", "tag": "Resume"},
    {"q": "How do I choose a career or university major?", "a": "Combine three signals: subjects you enjoy, skills you can demonstrate, and the type of work you want to do. Compare course curricula, entry-level job descriptions and real projects. Try a small project or introductory course before committing to a path.", "tag": "Career planning"},
]


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9+#.]{2,}", text.lower())


def answer_admission_question(question: str) -> dict[str, Any]:
    q_tokens = Counter(_tokens(question))
    if not q_tokens:
        return {"answer": "Please enter a question about admissions, scholarships, documents, language tests, resumes or career planning.", "topic": "Getting started", "confidence": 0.0}
    ranked = []
    for item in ADMISSION_KB:
        doc_tokens = Counter(_tokens(item["q"] + " " + item["a"] + " " + item["tag"]))
        overlap = sum(min(count, doc_tokens[token]) for token, count in q_tokens.items())
        norm = overlap / math.sqrt(max(1, sum(q_tokens.values()) * sum(doc_tokens.values())))
        ranked.append((norm, item))
    score, best = max(ranked, key=lambda x: x[0])
    if score < 0.06:
        return {"answer": "I do not have a reliable answer in the current guidance library. Please share the country, university and program, or check that institution's official admissions page. I can help you make a checklist from the official requirements.", "topic": "Needs more context", "confidence": round(score, 2)}
    return {"answer": best["a"], "topic": best["tag"], "confidence": round(min(0.99, score * 2.4), 2), "source_note": "Retrieved from the built-in admissions guidance library; confirm institution-specific rules on official websites."}


SKILL_DICTIONARY = sorted({s for career in CAREERS for s in career["skills"]}, key=len, reverse=True)


def analyze_resume_text(text: str) -> dict[str, Any]:
    clean = re.sub(r"\s+", " ", text).strip()
    lower = clean.lower()
    detected = [skill for skill in SKILL_DICTIONARY if re.search(r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])", lower)]
    action_verbs = ["built", "developed", "implemented", "designed", "automated", "analysed", "analyzed", "created", "deployed", "improved", "led"]
    verb_count = sum(lower.count(v) for v in action_verbs)
    sections = ["education", "experience", "projects", "skills"]
    found_sections = [s for s in sections if s in lower]
    score = min(100, 25 + min(35, len(detected)*5) + min(20, len(found_sections)*5) + min(20, verb_count*4))
    suggestions = []
    if len(detected) < 4: suggestions.append("Add a focused technical-skills section using skills you can genuinely demonstrate.")
    if "projects" not in found_sections: suggestions.append("Add 2-3 projects describing the problem, your contribution, stack and outcome.")
    if verb_count < 3: suggestions.append("Start bullet points with clear action verbs and describe measurable results where possible.")
    if len(clean.split()) < 100: suggestions.append("The extracted resume text is short; check that all pages and sections were included.")
    if not suggestions: suggestions.append("Good structure signals detected. Tailor keywords to each role and verify all claims are accurate.")
    career_matches = recommend_careers(detected, [])[:3]
    return {"ats_readiness_score": score, "detected_skills": detected, "sections_found": found_sections, "suggestions": suggestions, "career_matches": career_matches, "word_count": len(clean.split()), "disclaimer": "Heuristic checklist only; not a proprietary ATS score or a hiring decision."}
