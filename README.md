# Redrob AI Campus Hackathon — Resume Matching Engine

## Problem Statement

Build a program that:
- **Normalises** noisy resume skill data (lowercase, special-char removal, alias mapping)
- **Matches** each resume against 3 Job Descriptions using TF-IDF + Cosine Similarity
- **Ranks** candidates by suitability score
- **Outputs** the top-5 candidates per JD in a structured format

---

## Project Structure

```
project/
├── main.py           ← Complete end-to-end solution (entry point)
├── skill_aliases.py  ← Provided alias mapping dictionary
├── data.py           ← 10 Resumes + 3 JD datasets
├── utils.py          ← Normalization · TF-IDF · Cosine · Ranking helpers
├── output.txt        ← Final ranked results (auto-generated on run)
└── README.md         ← This file
```

---

## How to Run

```bash
# 1. Install dependencies (one-time)
pip install scikit-learn

# 2. Run the matching engine
python main.py
```

Results are printed to the console **and** saved to `output.txt`.

---

## Approach & Prompt Strategy

### 1 — Data Normalisation (`utils.normalize_skill`)

Raw resume skills contain noise: mixed case, punctuation, abbreviations.

```
"React.JS"  →  "react"
"  PY  "    →  "python"
"ML"        →  "machine_learning"
"Node JS"   →  "nodejs"
```

**Algorithm:**
1. Strip whitespace → lowercase
2. Remove characters outside `[a-z0-9 +]`
3. Collapse multiple spaces
4. Look up in `SKILL_ALIASES`; if found → canonical name, else keep as-is
5. Replace inner spaces with `_` so multi-word skills become single TF-IDF tokens

### 2 — Alias Mapping (`skill_aliases.py`)

A hand-crafted dictionary (sourced directly from the hackathon PDF) maps every
known noisy variant to a canonical term:

| Raw variant | Canonical |
|-------------|-----------|
| `py`, `python3`, `Python 3` | `python` |
| `js`, `Java Script` | `javascript` |
| `ML`, `MachineLearning` | `machine learning` |
| `k8s` | `kubernetes` |
| `Postgre`, `Postgres` | `postgresql` |
| … | … |

### 3 — TF-IDF Vectorisation (`utils.build_tfidf_matrix`)

All normalised skill strings (resumes **+** JDs) are fed into a single
`TfidfVectorizer` with `sublinear_tf=True` (log smoothing).  
This produces a sparse `(13 × V)` matrix where `V` is the vocabulary size.

- Resume rows: indices 0–9  
- JD rows:     indices 10–12  

### 4 — Cosine Similarity (`utils.cosine_similarity_score`)

For each JD row vector, cosine similarity is computed against every resume
row vector:

```
similarity(A, B) = (A · B) / (‖A‖ · ‖B‖)
```

`sklearn.metrics.pairwise.cosine_similarity` is used for efficiency on
sparse matrices; a pure-Python fallback handles edge cases.

### 5 — Ranking (`utils.rank_candidates`)

Candidates are sorted by descending score. The top `N=5` are selected and
formatted with `utils.format_results`.

---

## Dataset Summary

### Resumes (10 Candidates)

| ID | Skills |
|----|--------|
| R01 | Python, SQL, JavaScript, HTML, CSS, React |
| R02 | Java, Spring Boot, MySQL, AWS, Docker |
| R03 | Python, Django, PostgreSQL, Redis, Kubernetes |
| R04 | JavaScript, Node.js, Express, MongoDB, TypeScript |
| R05 | C++, Data Structures, Algorithms, SQL, Git |
| R06 | Python, Machine Learning, NLP, PyTorch, Scikit-learn |
| R07 | Java, Hibernate, Spring, Oracle DB, Jenkins |
| R08 | Swift, iOS Development, Firebase, Xcode, Git |
| R09 | Go, Microservices, gRPC, Docker, PostgreSQL |
| R10 | Kotlin, Android SDK, Jetpack Compose, Retrofit |

### Job Descriptions (3 Korean Companies)

| ID | Role | Company | Key Skills |
|----|------|---------|------------|
| JD1 | Frontend Developer | Kakao (Seoul) | JS, React, HTML, CSS, TypeScript, Redux |
| JD2 | Backend Developer | Naver (Seongnam) | Python, Django, PostgreSQL, Docker, Redis |
| JD3 | Data Scientist | Line (Seoul) | Python, ML, Scikit-learn, Pandas, NumPy, SQL |

---

## Expected Output (Sample)

```
============================================================
JD1: Frontend Developer  |  Kakao (Seoul)
============================================================
  1. Candidate 1 (ID: R01) — Score: 0.6124
  2. Candidate 4 (ID: R04) — Score: 0.5477
  ...

============================================================
JD2: Backend Developer  |  Naver (Seongnam)
============================================================
  1. Candidate 3 (ID: R03) — Score: 0.7071
  ...
```

---

## Dependencies

```
scikit-learn>=1.3.0
```

Install with:
```bash
pip install scikit-learn
```

---

## Author

Built using **Redrob AI** as the coding assistant for the Redrob AI Campus Hackathon.
