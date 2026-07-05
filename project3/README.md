# Project 3 - Mathematical Software

Three numerical computing tasks: interpolation, spreadsheet data analysis, and
numerical integration.

## Structure

- `src/interpolation.py` - Part 1: Lagrange and cubic spline interpolation
- `src/excel_analysis.py` - Part 2: reading the spreadsheet and plotting
- `src/integration.py` - Part 3: numerical integration
- `figures/` - generated plots
- `report/report.tex` - report (Persian, LaTeX)
- `project3.xlsx` - algorithm runtime data
- `requirements.txt` - Python dependencies

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python src/interpolation.py
python src/excel_analysis.py
python src/integration.py
```

## Build the report

```bash
cd report
xelatex report.tex
```
