# FilmCondensation

Numerical simulation and post-processing toolkit for modeling **film condensation on a vertical wall**.

## 📌 Overview
This repository contains a computational solver written in **Fortran**, automated build/execution workflows in **Shell**, and data analysis/visualization tools in **Python**. The project simulates the hydrodynamics and heat transfer of a condensate film flowing down a vertical wall.

> 📊 A detailed overview of the physical model, governing equations, and validation results can be found in [`Presentation.pdf`](./Presentation.pdf).

## 🗂 Repository Structure
```text
FilmCondensation/
├── src/              # Fortran source code (core numerical solver)
├── scripts/          # Build/run automation (compile_run.sh) & Python post-processing
├── input/            # Configuration files and initial/boundary conditions
├── output/ tests/    # Simulation results, benchmarks, and test cases
├── Presentation.pdf  # Project presentation with physical model & results
└── LICENSE           # Intellectual property and usage terms
```

## 🚀 Quick Start (Linux)

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd FilmCondensation
   ```

2. **Compile and run the simulation:**
   ```bash
   cd scripts
   chmod +x compile_run.sh
   ./compile_run.sh
   ```

## 📄 License & Contact
All rights reserved. See [`LICENSE`](./LICENSE) for details.  
For academic collaboration or inquiries: **vnika.soft@gmail.com**
