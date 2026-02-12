# 6BER03 Scripts

## Introduction
These are scripts for the course 6BER03 Numerical Methods for Engineers at TU Eindhoven. They are meant to be used as a reference and starting point for students in the course, especially during the lectures. 
The scripts are written in Python and use NumPy for numerical operations.


## Structure 
We keep the following structure:

```
class-demos/          # Scripts used for demonstrations, as created during lectures, organized by topic/week
lectures/             # Slides for the lectures, organized by topic, and scripts used in the slides (both also on Canvas)
src/
    nm/               # The main source code for the course, organized by topic (2025/2026: under construction)
        linear/
        nonlinear/
        ode/
        integration/
tests/                # Testcases for the nm package (2025/2026: under construction)

```

## Getting started

1. Clone the repository to your local machine (you only need to do this once):

```
git clone https://gitlab.tue.nl/iroghair/6BER03-scripts
cd 6BER03-scripts
```

2. Create a virtual environment

   * macOS / Linux

     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   * Windows (PowerShell)

     ```powershell
     py -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

3. Install the package (editable mode)

   ```bash
   pip install -e .
   ```

4. Verify installation

   ```bash
   python -c "from nm.linear import gauss_elim; print('OK')"
   ```
