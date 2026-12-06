# IPL Performance Analytics – Exploratory Data Analysis (CSB314 CA04)

## Dataset
This project uses the two Kaggle CSV files supplied for the IPL Complete Dataset:
- `data/matches.csv` – one row per match (match-level grain).
- `data/deliveries.csv` – one row per recorded delivery (ball-by-ball grain).

The notebook expects these exact relative paths. The uploaded files were inspected:
- matches.csv: 1,095 rows and 20 columns
- deliveries.csv: 260,920 rows and 17 columns

The dataset's exact version/coverage should be confirmed on the Kaggle source page before submission:
https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020

## Setup (Windows PowerShell)
```powershell
cd path\to\IPL_EDA_Project
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m notebook
```
Open `IPL_EDA_Major_Project.ipynb` and select the `.venv` Python kernel. Run **Kernel > Restart Kernel and Run All Cells**.

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

## Project files
- `IPL_EDA_Major_Project.ipynb` – primary documented assignment.
- `eda_utils.py` – reusable helper functions.
- `requirements.txt` – Python dependencies.
- `data/` – the two supplied CSV files.

## Important analytical cautions
- Ball-by-ball data has a different grain from match data. Aggregate deliveries before joining to match-level records.
- A legal-ball denominator excludes wides and no-balls for bowling economy/overs.
- A batter's strike rate is runs per 100 balls faced; balls faced exclude wides (and should be treated consistently).
- Team names and franchise identities change across seasons. Harmonisation is documented and is an analytical assumption.
- This is observational historical data. Association does not establish causation.
- The supplied data may contain incomplete/ambiguous records; inspect notebook outputs rather than assuming all rows are valid.
- Simulations for the empirical rule/CLT are clearly labelled as simulations, not IPL observations.

## Submission reminder
The notebook is the primary submission artifact. Save it with all outputs after a successful Restart & Run All. Review every interpretation and replace any generic observation prompt with your own evidence-based explanation if your instructor expects individually written commentary. Confirm dataset licence and current Kaggle file list.
