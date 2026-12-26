# Engineering RFC: Smart Resume-to-Job Matching Assistant

**Project:** Resume Matcher AI  
**Milestone:** Week 1 – Task 2 of 3  
**Status:** Proposed Design

## 1. Two-Stage Architecture Flow

The system will match candidates with suitable jobs using a two-stage architecture. This approach keeps matching fast while providing understandable results.

### Stage 1: Fast Candidate Retrieval

The first stage retrieves the top 100 potentially relevant candidate-job matches from the available dataset of 50,000 candidates and 5,000 active jobs.

- Each job's skills will be normalized using a canonical skill taxonomy.
- An inverted index will map each skill to the jobs that require or prefer it.
- When a candidate searches for jobs, the system will use their normalized skills to find relevant jobs quickly.
- Vector search may also be used to identify semantically similar skills when exact skill names do not match.
- The system will combine retrieval results and select the top 100 candidates for the next stage.

**Performance target:** Less than 25 milliseconds for retrieval.

### Stage 2: Explainable Re-Ranking

The second stage evaluates the retrieved matches in more detail and assigns each candidate-job pair a score between 0 and 100.

The re-ranker will consider:

- Required skill coverage.
- Preferred skill coverage.
- Relevant experience, where the job specifies an experience requirement.
- Missing mandatory skills.

The system will not simply return a percentage. It will also explain why the candidate received that score by showing matched skills, missing skills, and a score breakdown.

**Performance target:** Less than 125 milliseconds for re-ranking.

These are engineering targets that will be measured through performance testing. The system will use efficient data structures and precomputed skill mappings to help meet them.

## 2. Canonical Skill Taxonomy Design

Different people may write the same skill in different ways. For example, one resume may mention `Postgres`, while another mentions `PostgreSQL`.

To solve this problem, the system will maintain a canonical skill taxonomy. It will convert different spellings and aliases into one standard skill name before matching.

### Example Alias Mappings

| Original Skill / Alias | Canonical Skill |
|---|---|
| Vue3 | vue |
| Vue.js | vue |
| scikit-learn | scikit-learn |
| sklearn | scikit-learn |
| Postgres | postgresql |
| PostgreSQL | postgresql |
| NodeJS | node.js |
| Node.js | node.js |
| ReactJS | react |
| React.js | react |
| Py | python |
| JS | javascript |

The taxonomy will also handle differences in capitalization, extra spaces, and common spelling variations.

### Mandatory vs. Nice-to-Have Skills

Every job will have two separate skill categories:

**Mandatory Skills (`required_skills`):**
- These are essential skills needed for the position.
- They receive a higher weight in the matching score.
- Missing mandatory skills will be clearly displayed in the API response.

**Nice-to-Have Skills (`preferred_skills`):**
- These skills are beneficial but not essential.
- They receive a lower weight than mandatory skills.
- Candidates can still receive a good match score without having every preferred skill.

This separation prevents optional skills from being treated as strict requirements.

## 3. Explainable API JSON Contract

In Week 3, the FastAPI endpoint will return a structured JSON response for every candidate-job match.

The response will include the overall score, matched and missing skills, score breakdown, model version, and an upskilling suggestion.

### Example JSON Response

```json
{
  "candidate_id": "CAND-0001",
  "job_id": "JOB-0001",
  "score": 78,
  "matched_required": [
    "python",
    "sql"
  ],
  "missing_required": [
    "fastapi"
  ],
  "matched_preferred": [
    "git",
    "javascript"
  ],
  "score_breakdown": {
    "required_skills": 60,
    "preferred_skills": 12,
    "experience": 6,
    "total": 78
  },
  "model_version": "skill-matcher-v1.0",
  "upskilling_tip": "Consider learning FastAPI to improve your match for this position."
}
```

### Explanation of Response Fields

- `candidate_id`: Identifies the candidate.
- `job_id`: Identifies the job.
- `score`: Overall match score from 0 to 100.
- `matched_required`: Mandatory skills found in the candidate's profile.
- `missing_required`: Mandatory skills not found in the profile.
- `matched_preferred`: Optional skills found in the profile.
- `score_breakdown`: Shows how different factors contributed to the total score.
- `model_version`: Identifies the version of the matching system.
- `upskilling_tip`: Suggests a relevant skill the candidate can learn.

The score breakdown values are illustrative. The final scoring weights will be defined, documented, and tested before implementation. The API will validate that the total score remains between 0 and 100.

## 4. Anti-Leakage Split, Fairness & Fallback Policy

### Chronological Data Splitting

Historical application data will be divided chronologically rather than randomly.

The planned split is:

- **January–April:** Training data.
- **May:** Validation data.
- **June:** Testing data.

A chronological split is important because it simulates how the system will work in the real world: it learns from past applications and is evaluated on later applications.

A random split could place older and newer applications from similar time periods into both training and testing sets. This may cause data leakage and produce overly optimistic evaluation results.

Features used for prediction must also be limited to information available at the time of the application.

### Fairness and Excluded Features

The matching score will focus on job-related qualifications rather than personal background.

The following features will be excluded from scoring:

- **City:** A candidate's city should not determine their professional ability.
- **Gender:** Gender must not influence the matching score.
- **Age:** Age is not a measure of technical ability.
- **University Name:** The system should evaluate relevant skills and qualifications instead of favouring particular institutions.

The system will focus on skills, relevant experience, and job requirements. Fairness checks will be performed to identify unexpected differences in matching outcomes across groups where appropriate data and lawful evaluation methods are available.

### Embedding Model Fallback

The system may use an embedding model to identify semantically similar skills. However, if the embedding model fails to load or becomes unavailable, the system must continue working.

The fallback policy will be:

1. Use the canonical skill taxonomy to normalize skill names.
2. Use the skill inverted index for exact and alias-based matching.
3. Continue scoring using required skills, preferred skills, and relevant experience.
4. Return the same explainable API response format.
5. Record the embedding failure in system logs for troubleshooting.

This fallback ensures that the core matching functionality remains available even when the embedding model is unavailable.

---

**Conclusion**

The proposed architecture combines fast retrieval, explainable scoring, standardized skill names, and fairness-focused evaluation. It is designed to support 50,000 candidates and 5,000 active jobs while aiming for low response times and transparent matching results. The system will help both employers and candidates understand not only the match score but also the reasons behind it.