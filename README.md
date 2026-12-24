# Digital Services Data Analysis and Visualization

A Python project for exploring digital connectivity and selected e-governance indicators in India.

## Project contents
- `data/telecom_data.csv` — annual internet subscriptions per 100 inhabitants (2015–2025), split into total, urban and rural.
- `data/uidai_snapshot.csv` — example UIDAI dashboard snapshot indicators. **Verify the dashboard date, period and values before formal submission.**
- `src/visualization.py` — loads the CSV files, performs basic checks, calculates summary insights and creates charts.
- `charts/` — generated chart images.
- `notebooks/analysis.ipynb` — a starter Jupyter notebook.
- `report/` — place the final internship report PDF here.

## Important data notes
1. The telecom values are subscriptions per 100 inhabitants, not the percentage of unique people using the internet. Values can exceed 100 because one person may have multiple subscriptions.
2. UIDAI figures are carried forward from a previous working draft and are not presented as live-verified values. The dashboard snapshot's refresh date and aggregation period were not established. Confirm them from the official UIDAI dashboard before submission.
3. `registered devices` is a stock/capacity-type indicator and should not be compared directly with cumulative transaction volumes.
4. This repository is an educational analysis, not an official government assessment.

## Setup
Use Python 3.10 or newer.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run
From the repository root:

```bash
python src/visualization.py
```

The script creates PNG charts in `charts/` and prints a short summary in the terminal.

## Data sources to verify
- Department of Telecommunications, *Telecom Statistics India-2025*, Table 1.10: https://www.dot.gov.in/static/uploads/2026/05/038a71bdf5ba23941aa784d94113ac9a.pdf
- UIDAI Aadhaar Dashboard: https://uidai.gov.in/hi/aadhaar-dashboard
- Press Information Bureau: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2129658&lang=2&reg=48
- Open Government Data Platform India: https://www.data.gov.in/

## Suggested GitHub submission checklist
- Replace the sample UIDAI snapshot with verified values and record the retrieval date/period.
- Add your name, institute, internship provider and submission date to the report.
- Run the script and commit the generated charts.
- Keep source data attribution in the report and README.
