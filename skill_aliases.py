"""
skill_aliases.py
================
Provided alias mapping for the Redrob AI Campus Hackathon.

Maps noisy / abbreviated skill names that candidates write on their resumes
to a single canonical (standard) term used during vectorisation.

Source: Redrob_Hackathon_Problem_Sheet.pdf — Page 6
"""

# ---------------------------------------------------------------------------
# Master alias dictionary
# key   → the raw / noisy string (already lowercased, special-chars stripped)
# value → the canonical skill name (lowercase, used everywhere in the engine)
# ---------------------------------------------------------------------------

SKILL_ALIASES = {
    # ── Python ──────────────────────────────────────────────────────────────
    "py":             "python",
    "python3":        "python",
    "python 3":       "python",

    # ── JavaScript ──────────────────────────────────────────────────────────
    "js":             "javascript",
    "java script":    "javascript",
    "javascript":     "javascript",

    # ── Machine Learning ────────────────────────────────────────────────────
    "ml":             "machine learning",
    "machinelearning":"machine learning",
    "machine learning":"machine learning",

    # ── Deep Learning ───────────────────────────────────────────────────────
    "dl":             "deep learning",
    "deeplearning":   "deep learning",
    "deep learning":  "deep learning",

    # ── Natural Language Processing ─────────────────────────────────────────
    "nlp":            "nlp",
    "natural language processing": "nlp",

    # ── Data Science ────────────────────────────────────────────────────────
    "datascience":    "data science",
    "data science":   "data science",

    # ── C++ ─────────────────────────────────────────────────────────────────
    "cpp":            "c++",
    "c plus plus":    "c++",
    "cplusplus":      "c++",

    # ── React ───────────────────────────────────────────────────────────────
    "reactjs":        "react",
    "react js":       "react",
    "react.js":       "react",

    # ── Node.js ─────────────────────────────────────────────────────────────
    "node":           "nodejs",
    "node js":        "nodejs",
    "node.js":        "nodejs",
    "nodejs":         "nodejs",

    # ── PostgreSQL ──────────────────────────────────────────────────────────
    "postgre":        "postgresql",
    "postgres":       "postgresql",
    "postgresql":     "postgresql",

    # ── MongoDB ─────────────────────────────────────────────────────────────
    "mongo":          "mongodb",
    "mongodb":        "mongodb",

    # ── Kubernetes ──────────────────────────────────────────────────────────
    "k8s":            "kubernetes",
    "kubernetes":     "kubernetes",

    # ── Cloud Platforms ─────────────────────────────────────────────────────
    "gcloud":         "gcp",
    "google cloud":   "gcp",
    "gcp":            "gcp",
    "aws":            "aws",
    "amazon web services": "aws",

    # ── Scikit-learn ────────────────────────────────────────────────────────
    "sklearn":        "scikit-learn",
    "scikit learn":   "scikit-learn",
    "scikit-learn":   "scikit-learn",

    # ── TypeScript ──────────────────────────────────────────────────────────
    "ts":             "typescript",
    "typescript":     "typescript",

    # ── Docker ──────────────────────────────────────────────────────────────
    "docker":         "docker",

    # ── REST API ────────────────────────────────────────────────────────────
    "rest api":       "rest api",
    "restapi":        "rest api",
    "rest":           "rest api",

    # ── Redux ───────────────────────────────────────────────────────────────
    "redux":          "redux",

    # ── Django ──────────────────────────────────────────────────────────────
    "django":         "django",

    # ── Spring Boot ─────────────────────────────────────────────────────────
    "spring boot":    "spring boot",
    "springboot":     "spring boot",
    "spring":         "spring boot",

    # ── MySQL ───────────────────────────────────────────────────────────────
    "mysql":          "mysql",

    # ── Redis ───────────────────────────────────────────────────────────────
    "redis":          "redis",

    # ── Data Structures & Algorithms ────────────────────────────────────────
    "dsa":            "data structures",
    "data structures and algorithms": "data structures",

    # ── Git ─────────────────────────────────────────────────────────────────
    "git":            "git",

    # ── PyTorch ─────────────────────────────────────────────────────────────
    "pytorch":        "pytorch",

    # ── Pandas / NumPy ──────────────────────────────────────────────────────
    "pandas":         "pandas",
    "numpy":          "numpy",
    "np":             "numpy",

    # ── SQL (generic) ───────────────────────────────────────────────────────
    "sql":            "sql",
}
