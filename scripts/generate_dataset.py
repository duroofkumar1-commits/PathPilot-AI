"""Generate the reproducible synthetic dataset used by the demo regressor."""
import csv
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "backend" / "data" / "student_performance_synthetic.csv"

def main():
    rng = random.Random(2026)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["study_hours", "attendance", "assignment_rate", "previous_score", "sleep_hours", "target_score"])
        for _ in range(420):
            h = rng.uniform(0, 8)
            attendance = rng.uniform(35, 100)
            assignment = rng.uniform(0.15, 1.0)
            previous = rng.uniform(25, 98)
            sleep = rng.uniform(4, 9)
            score = 7.0 + 3.8*h + 0.22*attendance + 20*assignment + 0.34*previous + 1.05*sleep - 11.5
            score += rng.gauss(0, 5.0)
            score = max(0.0, min(100.0, score))
            writer.writerow([round(h, 3), round(attendance, 3), round(assignment, 4), round(previous, 3), round(sleep, 3), round(score, 3)])
    print(f"Wrote {OUT}")

if __name__ == "__main__":
    main()
