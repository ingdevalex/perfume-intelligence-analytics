
# Data Profile Report

## Dataset Overview

| Metric | Value |
|----------|----------|
| Rows | 42,095 |
| Columns | 18 |
| Brands | 1,408 |
| Perfumes | 39,783 |

---

## Data Quality

| Column | Missing Values |
|----------|----------|
| release_year | 11,551 |
| rating | 12,774 |
| concentration | 32,300 |

---

## Temporal Coverage

| Metric | Value |
|----------|----------|
| First Year | 1709 |
| Last Year | 2024 |

---

## Rating Coverage

| Metric | Value |
|----------|----------|
| Coverage | 69.65% |

---

## Notes Structure

Notes columns are stored as NumPy arrays.

This allows direct usage of:

- explode()
- frequency analysis
- note network generation

---

## Key Findings

1. Dataset contains more than 42,000 perfume records.
2. More than 1,400 brands are represented.
3. Historical coverage spans over 300 years.
4. Rating availability exceeds 69%.
5. Concentration data presents significant missing values.
6. Olfactory information is stored in structured array format.
