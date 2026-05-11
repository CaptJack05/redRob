"""
utils.py
========
Core utility functions for the Redrob Resume Matching Engine.

Functions
---------
normalize_skill(skill, alias_dict)
    Clean and canonicalise a single skill token.

normalize_skills_string(raw, alias_dict)
    Normalize a full comma-separated skill string into a single document
    string ready for TF-IDF.

build_tfidf_matrix(documents)
    Fit a TF-IDF vectorizer on a list of document strings and return
    (vectorizer, sparse_matrix).

cosine_similarity_score(vec_a, vec_b)
    Compute cosine similarity between two dense or sparse 1-D vectors.

rank_candidates(resume_vectors, jd_vector, resume_data, top_n)
    Return candidates sorted by descending cosine similarity against a
    single JD vector.
"""

from __future__ import annotations

import re
import math
from typing import Any, List, Dict

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity as sk_cosine


# ───────────────────────────────────────────────────────────────────────────
# 1. Skill Normalisation
# ───────────────────────────────────────────────────────────────────────────

def normalize_skill(skill: str, alias_dict: Dict[str, str]) -> str:
    """
    Clean a single raw skill token and map it to its canonical name.

    Steps
    -----
    1. Strip leading/trailing whitespace.
    2. Convert to lowercase.
    3. Remove all characters that are NOT alphanumeric, space, or '+'.
       (We keep '+' so that "c++" stays meaningful before alias lookup.)
    4. Collapse multiple spaces to one.
    5. Look up the cleaned token in *alias_dict*; if found, return the
       canonical value, otherwise return the cleaned token as-is.

    Parameters
    ----------
    skill : str
        Raw skill string (e.g. ``"React.JS"`` or ``"  PY  "``).
    alias_dict : dict[str, str]
        Mapping of lowercase cleaned aliases → canonical skill name.

    Returns
    -------
    str
        Canonical, lowercase skill name.

    Examples
    --------
    >>> normalize_skill("React.JS", SKILL_ALIASES)
    'react'
    >>> normalize_skill("  PY  ", SKILL_ALIASES)
    'python'
    >>> normalize_skill("PyTorch", SKILL_ALIASES)
    'pytorch'
    """
    if not skill:
        return ""

    cleaned = skill.strip().lower()
    # Remove everything except letters, digits, spaces, and '+'
    cleaned = re.sub(r"[^a-z0-9\s\+]", " ", cleaned)
    # Collapse whitespace
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    return alias_dict.get(cleaned, cleaned)


def normalize_skills_string(raw: str, alias_dict: Dict[str, str]) -> str:
    """
    Normalize an entire comma-separated skill string into a single
    space-joined document string suitable for TF-IDF vectorisation.

    Multi-word canonical skills (e.g. ``"machine learning"``) are joined
    with an underscore so the vectoriser treats them as a single token
    (``"machine_learning"``).

    Parameters
    ----------
    raw : str
        Raw skills string, e.g. ``"Python, ML, React.js, Node JS"``.
    alias_dict : dict[str, str]
        Alias → canonical mapping from :mod:`skill_aliases`.

    Returns
    -------
    str
        Space-separated token string, e.g.
        ``"python machine_learning react nodejs"``.
    """
    tokens: List[str] = []
    for skill in raw.split(","):
        canonical = normalize_skill(skill, alias_dict)
        if canonical:
            # Join multi-word skills with underscore → single TF-IDF token
            tokens.append(canonical.replace(" ", "_"))
    return " ".join(tokens)


# ───────────────────────────────────────────────────────────────────────────
# 2. TF-IDF Vectorisation
# ───────────────────────────────────────────────────────────────────────────

def build_tfidf_matrix(documents: List[str]):
    """
    Fit a TF-IDF vectoriser on *documents* and return the sparse matrix.

    Parameters
    ----------
    documents : list[str]
        List of pre-normalised document strings (one per resume / JD).

    Returns
    -------
    tuple[TfidfVectorizer, scipy.sparse.csr_matrix]
        ``(fitted_vectorizer, tfidf_matrix)`` where ``tfidf_matrix`` has
        shape ``(n_documents, n_features)``.
    """
    vectorizer = TfidfVectorizer(
        analyzer="word",
        token_pattern=r"[^\s]+",   # treat each whitespace-delimited token as a term
        sublinear_tf=True,          # apply 1 + log(tf) smoothing
    )
    matrix = vectorizer.fit_transform(documents)
    return vectorizer, matrix


# ───────────────────────────────────────────────────────────────────────────
# 3. Cosine Similarity
# ───────────────────────────────────────────────────────────────────────────

def cosine_similarity_score(vec_a: Any, vec_b: Any) -> float:
    """
    Compute the cosine similarity between two vectors.

    Accepts both sparse (scipy) and dense (list / numpy) inputs.
    Delegates to ``sklearn.metrics.pairwise.cosine_similarity`` for
    sparse inputs; falls back to a pure-Python implementation otherwise.

    Parameters
    ----------
    vec_a, vec_b : array-like or sparse matrix
        Two 1-D or row vectors to compare.

    Returns
    -------
    float
        Cosine similarity in [0, 1].
    """
    try:
        # sklearn cosine_similarity expects 2-D inputs
        score = sk_cosine(vec_a, vec_b)[0][0]
        return float(score)
    except Exception:
        # Pure-Python fallback for dense list / tuple inputs
        dot = sum(a * b for a, b in zip(vec_a, vec_b))
        norm_a = math.sqrt(sum(a * a for a in vec_a))
        norm_b = math.sqrt(sum(b * b for b in vec_b))
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)


# ───────────────────────────────────────────────────────────────────────────
# 4. Ranking
# ───────────────────────────────────────────────────────────────────────────

def rank_candidates(
    resume_vectors,
    jd_vector,
    resume_data: List[dict],
    top_n: int = 5,
) -> list[dict]:
    """
    Rank all candidates by their cosine similarity to a single JD vector.

    Parameters
    ----------
    resume_vectors : scipy.sparse.csr_matrix
        Sparse TF-IDF matrix for all resumes, shape ``(n_resumes, n_features)``.
    jd_vector : scipy.sparse.csr_matrix
        Sparse TF-IDF row vector for a single JD, shape ``(1, n_features)``.
    resume_data : list[dict]
        Original resume dicts (from :mod:`data`) in the same order as rows
        of *resume_vectors*.
    top_n : int, optional
        Number of top candidates to return (default: 5).

    Returns
    -------
    list[dict]
        Sorted list of ``{"rank", "id", "name", "score"}`` dicts,
        highest score first, truncated to *top_n*.
    """
    # Compute similarity of every resume against this one JD
    scores = sk_cosine(resume_vectors, jd_vector).flatten()

    # Build result list and sort descending
    ranked = sorted(
        [
            {
                "rank": 0,
                "id": resume_data[i]["id"],
                "name": resume_data[i]["name"],
                "score": round(float(scores[i]), 4),
            }
            for i in range(len(resume_data))
        ],
        key=lambda x: x["score"],
        reverse=True,
    )

    # Assign rank numbers and slice
    for rank, candidate in enumerate(ranked[:top_n], start=1):
        candidate["rank"] = rank

    return ranked[:top_n]


# ───────────────────────────────────────────────────────────────────────────
# 5. Pretty-print helper
# ───────────────────────────────────────────────────────────────────────────

def format_results(jd: dict, ranked: List[dict]) -> str:
    """
    Format the ranked results for a single JD into a human-readable string.

    Parameters
    ----------
    jd : dict
        Job description dict (from :mod:`data`).
    ranked : list[dict]
        Output of :func:`rank_candidates`.

    Returns
    -------
    str
        Multi-line formatted result block.
    """
    lines: List[str] = [
        "=" * 60,
        f"{jd['id']}: {jd['title']}  |  {jd['company']}",
        "=" * 60,
    ]
    for candidate in ranked:
        lines.append(
            f"  {candidate['rank']}. {candidate['name']} (ID: {candidate['id']}) "
            f"— Score: {candidate['score']:.4f}"
        )
    lines.append("")
    return "\n".join(lines)
