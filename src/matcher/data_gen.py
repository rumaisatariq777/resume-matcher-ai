
import random
import json
from pathlib import Path
from datetime import date, timedelta


# Project folder location
BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = BASE_DIR / "data" / "synthetic"


# Available cities
CITIES = [
    "Lahore",
    "Faisalabad",
    "Islamabad",
    "Karachi",
    "Rawalpindi",
    "Multan",
    "Peshawar"
]


# Skills with different spellings and aliases
SKILLS = [
    ["Python", "python ", "PYTHON"],
    ["JavaScript", "javascript ", "JS"],
    ["Node.js", "NodeJS", "node.js "],
    ["React", "react ", "REACT"],
    ["HTML", "html ", "HTML5"],
    ["CSS", "css ", "CSS3"],
    ["SQL", "sql ", "MySQL"],
    ["Machine Learning", "machine learning ", "ML"],
    ["Java", "java ", "JAVA"],
    ["C++", "c++ ", "CPP"],
    ["Git", "git ", "GIT"],
    ["FastAPI", "fastapi ", "Fast API"],
    ["Django", "django ", "DJANGO"],
    ["Excel", "excel ", "MS Excel"],
    ["Power BI", "power bi ", "PowerBI"]
]


JOB_TITLES = [
    "Python Developer",
    "Frontend Developer",
    "Backend Developer",
    "Data Analyst",
    "Machine Learning Engineer",
    "Full Stack Developer",
    "Software Engineer",
    "Web Developer",
    "AI Engineer",
    "Business Analyst"
]


def random_date(rng):
    """Generate a date within six months."""

    start_date = date(2025, 1, 1)
    end_date = date(2025, 6, 30)

    total_days = (end_date - start_date).days

    generated_date = start_date + timedelta(
        days=rng.randint(0, total_days)
    )

    return generated_date.isoformat()


def generate_candidates(rng):
    """Generate 300 synthetic candidates."""

    candidates = []

    for i in range(1, 301):

        years_exp = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 8, 10],
            weights=[30, 15, 12, 10, 8, 8, 7, 6, 4]
        )[0]

        number_of_skills = rng.choices(
            [0, 1, 2, 3, 4, 5, 6],
            weights=[5, 10, 15, 25, 25, 15, 5]
        )[0]

        selected_groups = rng.sample(
            SKILLS,
            number_of_skills
        )

        raw_skills = [
            rng.choice(group)
            for group in selected_groups
        ]

        resume_text = (
            f"Candidate has {years_exp} years of experience. "
            f"Skills include: {', '.join(raw_skills)}."
        )

        if years_exp == 0:
            resume_text = (
                "Fresh graduate with limited professional experience. "
                + resume_text
            )

        candidates.append({
            "candidate_id": f"CAND-{i:04d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text
        })

    return candidates


def generate_jobs(rng):
    """Generate 60 synthetic job postings."""

    jobs = []

    for i in range(1, 61):

        required_count = rng.randint(2, 4)
        preferred_count = rng.randint(1, 3)

        selected_groups = rng.sample(
            SKILLS,
            required_count + preferred_count
        )

        required_skills = [
            rng.choice(group)
            for group in selected_groups[:required_count]
        ]

        preferred_skills = [
            rng.choice(group)
            for group in selected_groups[required_count:]
        ]

        jobs.append({
            "job_id": f"JOB-{i:04d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_date(rng)
        })

    return jobs


def generate_outcomes(rng, candidates, jobs):
    """Generate 1200 application outcomes."""

    outcomes = []

    all_pairs = [
        (candidate, job)
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(all_pairs, 1200)

    for candidate, job in selected_pairs:

        candidate_skills = {
            skill.strip().lower()
            for skill in candidate["raw_skills"]
        }

        job_skills = {
            skill.strip().lower()
            for skill in (
                job["required_skills"]
                + job["preferred_skills"]
            )
        }

        common_skills = len(candidate_skills & job_skills)

        probability = min(0.10 + common_skills * 0.15, 0.85)

        shortlisted = 1 if rng.random() < probability else 0

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": random_date(rng),
            "shortlisted": shortlisted
        })

    return outcomes


def save_jsonl(filename, records, output_dir):
    """Save records in JSON Lines format."""

    file_path = output_dir / filename

    with file_path.open(
        "w",
        encoding="utf-8",
        newline="\n"
    ) as file:

        for record in records:
            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False,
                    sort_keys=True
                ) + "\n"
            )
      

def generate_dataset(seed=42, output_dir=None):
    """Generate the complete synthetic dataset."""

    rng = random.Random(seed)

    if output_dir is None:
        output_dir = OUTPUT_DIR

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    candidates = generate_candidates(rng)
    jobs = generate_jobs(rng)
    outcomes = generate_outcomes(rng, candidates, jobs)

    save_jsonl("candidates.jsonl", candidates, output_dir)
    save_jsonl("jobs.jsonl", jobs, output_dir)
    save_jsonl("outcomes.jsonl", outcomes, output_dir)

    print("Synthetic dataset generated successfully!")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Application outcomes: {len(outcomes)}")
    print(f"Output folder: {output_dir}")
    
    
if __name__ == "__main__":
    generate_dataset(seed=42)
