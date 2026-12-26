# Resume Matcher AI

A beginner-friendly AI-powered resume matching project.

## Project Overview

This project generates synthetic candidate profiles, job postings, and application outcomes for developing and testing a resume matching system.

## Project Structure

```text
resume-matcher-ai/
├── src/matcher/
│   ├── __init__.py
│   ├── data_gen.py
│   ├── taxonomy/
│   ├── ranking/
│   ├── safety/
│   └── api/
├── tests/
│   └── test_data_gen.py
├── data/synthetic/
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### Step 1: Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd resume-matcher-ai
```

### Step 2: Create and activate virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies and run

```bash
pip install -r requirements.txt
python src/matcher/data_gen.py
python -m pytest -v
```

## Generated Data

The generator creates:

- 300 synthetic candidates
- 60 job postings
- 1,200 application outcomes

All data is generated using a fixed random seed (42) for reproducibility.

## Testing

Run the tests using:

```bash
python -m pytest -v
```

## Note

This project uses synthetic data only. No paid API keys are required.