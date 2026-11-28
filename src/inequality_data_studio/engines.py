"""Analytical engines bundled in Inequality & Data Studio.

Every engine is deterministic, offline and auditable.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any

def engine_gini_inequality(data: dict[str, Any]) -> dict[str, Any]:
    """Gini coefficient, top income shares and poverty headcount."""
    incomes = sorted(float(v) for v in data["incomes"])
    n = len(incomes)
    if n < 2:
        raise ValueError("at least two incomes are required")
    total = sum(incomes)
    cumulative = 0.0
    weighted = 0.0
    for i, value in enumerate(incomes, 1):
        cumulative += value
        weighted += i * value
    gini = (2 * weighted) / (n * total) - (n + 1) / n
    top_share = sum(incomes[-max(1, n // 5):]) / total
    poverty = float(data.get("poverty_line", 0.0))
    headcount = sum(1 for v in incomes if v < poverty) / n
    return {"gini": round(gini, 4), "top_quintile_share": round(top_share, 4),
            "poverty_headcount": round(headcount, 4), "n": n}

def insight_gini_inequality(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: Gini is {result['gini']}, with the top quintile taking "
            f"{result['top_quintile_share']:.1%} of income.")

def engine_poverty_profile(data: dict[str, Any]) -> dict[str, Any]:
    """Headcount, poverty gap and squared gap from household incomes."""
    incomes = [float(v) for v in data["incomes"]]
    line = float(data["poverty_line"])
    if not incomes:
        raise ValueError("at least one income is required")
    poor = [v for v in incomes if v < line]
    headcount = len(poor) / len(incomes)
    gap = sum((line - v) / line for v in poor) / len(incomes)
    squared = sum(((line - v) / line) ** 2 for v in poor) / len(incomes)
    return {"headcount": round(headcount, 4), "poverty_gap": round(gap, 4),
            "squared_gap": round(squared, 4), "poverty_line": line}

def insight_poverty_profile(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: {result['headcount']:.1%} of households are poor; the poverty gap is "
            f"{result['poverty_gap']:.3f}.")

def engine_hdi_calculator(data: dict[str, Any]) -> dict[str, Any]:
    """Human development index from life expectancy, education and income."""
    life = float(data["life_expectancy"])
    edu = float(data["education_years"])
    income = float(data["gnis"])
    health = min(1.0, max(0.0, (life - 20) / 65))
    education = min(1.0, max(0.0, edu / 15))
    log_income = (math.log(income) - math.log(1000)) / (math.log(75000) - math.log(1000))
    income_index = min(1.0, max(0.0, log_income))
    hdi = (health * education * income_index) ** (1 / 3)
    return {"health_index": round(health, 4), "education_index": round(education, 4),
            "income_index": round(income_index, 4), "hdi": round(hdi, 4)}

def insight_hdi_calculator(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: the human development index is {result['hdi']}, driven by "
            f"health {result['health_index']} and education {result['education_index']}.")

def engine_econ_data_cleaner(data: dict[str, Any]) -> dict[str, Any]:
    """Detect missing values, outliers and implausible economic observations."""
    records = data["records"]
    if not records:
        raise ValueError("records must not be empty")
    values = [float(r["value"]) for r in records if r.get("value") is not None]
    missing = sum(1 for r in records if r.get("value") is None)
    if not values:
        raise ValueError("no usable numeric values")
    mean = statistics.fmean(values)
    sd = statistics.pstdev(values) or 1.0
    outliers = [r.get("id", str(i)) for i, r in enumerate(records)
                if r.get("value") is not None and abs(float(r["value"]) - mean) > 3 * sd]
    negative = [r.get("id", str(i)) for i, r in enumerate(records)
                if r.get("value") is not None and float(r["value"]) < 0]
    return {"records": len(records), "missing": missing, "mean": round(mean, 4),
            "outliers": outliers, "negative_observations": negative,
            "quality_pct": round((len(records) - missing - len(outliers)) / len(records) * 100, 2)}

def insight_econ_data_cleaner(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: {result['quality_pct']}% of records pass quality checks; "
            f"{len(result['outliers'])} outliers and {result['missing']} missing values found.")

ENGINES: dict[str, dict[str, Any]] = {
    "gini_inequality": {"title": 'Gini Inequality', "desc": 'Gini coefficient, top income shares and poverty headcount.', "analyze": engine_gini_inequality, "insight": insight_gini_inequality, "sample": {'incomes': [10, 20, 30, 40, 50, 60, 200], 'poverty_line': 25}},
    "poverty_profile": {"title": 'Poverty Profile', "desc": 'Headcount, poverty gap and squared gap from household incomes.', "analyze": engine_poverty_profile, "insight": insight_poverty_profile, "sample": {'incomes': [10, 20, 30, 40, 50], 'poverty_line': 25}},
    "hdi_calculator": {"title": 'HDI Calculator', "desc": 'Human development index from life expectancy, education and income.', "analyze": engine_hdi_calculator, "insight": insight_hdi_calculator, "sample": {'life_expectancy': 72, 'education_years': 11, 'gnis': 18000}},
    "econ_data_cleaner": {"title": 'Econ Data Cleaner', "desc": 'Detect missing values, outliers and implausible economic observations.', "analyze": engine_econ_data_cleaner, "insight": insight_econ_data_cleaner, "sample": {'records': [{'id': 'a', 'value': 10}, {'id': 'b', 'value': 11}, {'id': 'c', 'value': None}, {'id': 'd', 'value': 500}]}},
}
