from __future__ import annotations
from typing import Dict, List, Sequence


def analyze_gap(resume_skills: Sequence[str], jd_skills: Sequence[str]) -> Dict[str, object]:
    r_set = {s.strip().lower(): s.strip() for s in resume_skills if s.strip()}
    matched = [s for s in jd_skills if s.strip().lower() in r_set]
    missing = [s for s in jd_skills if s.strip().lower() not in r_set]
    coverage = round((len(matched) / len(jd_skills)) * 100.0, 2) if jd_skills else 0.0
    return {"coverage_pct": coverage, "matched": matched, "missing": missing}
