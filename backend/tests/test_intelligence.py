import unittest
from app.intelligence import answer_admission_question, analyze_resume_text, predict_performance, recommend_careers

class IntelligenceTests(unittest.TestCase):
    def test_prediction_returns_bounded_score_and_risk(self):
        result = predict_performance({"study_hours": 4, "attendance": 90, "assignment_rate": .9, "previous_score": 75, "sleep_hours": 7})
        self.assertGreaterEqual(result["predicted_score"], 0)
        self.assertLessEqual(result["predicted_score"], 100)
        self.assertIn(result["risk_level"], ["On track", "Needs attention", "At risk"])
        self.assertTrue(result["recommendations"])

    def test_career_recommendations_are_explainable(self):
        results = recommend_careers(["python", "sql"], ["data"])
        self.assertGreaterEqual(len(results), 1)
        self.assertIn("matched_skills", results[0])
        self.assertIn("skill_gaps", results[0])

    def test_admission_assistant_finds_scholarship_guidance(self):
        result = answer_admission_question("How do I apply for scholarships?")
        self.assertIn("scholarship", result["answer"].lower())
        self.assertIn("topic", result)

    def test_resume_review_detects_skills(self):
        text = "Education\nProjects\nSkills: Python, React, SQL. Developed a web application and deployed it."
        result = analyze_resume_text(text)
        self.assertIn("python", result["detected_skills"])
        self.assertGreaterEqual(result["ats_readiness_score"], 25)

if __name__ == "__main__":
    unittest.main()
