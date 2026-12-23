# HLTH-20133: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20133: Computational Medicine and Personalized Learning Health Systems

[![Verify Lean 4](https://github.com/sntntHb/hlth-20133-computational-medicine-healthcare-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20133-computational-medicine-healthcare-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25519552.svg)](https://doi.org/10.5281/zenodo.25519552)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20133** (Georgia Tourassi, *"Computational medicine: Grand challenges and opportunities for revolutionizing personalized healthcare"*, *Frontiers in Medical Engineering*, 2023, `doi:10.3389/fmede.2022.1112763`).

## Verification
```bash
lean -o ComputationalMedicineHealthcareResolution.olean ComputationalMedicineHealthcareResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25519552`](https://doi.org/10.5281/zenodo.25519552)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25519551`](https://doi.org/10.5281/zenodo.25519551)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
