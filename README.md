============================================================
ENVIRONMENTAL DATA SCIENCE — FINAL PROJECT
============================================================

Student Name: Lloyd Ezekiel H. Pascual
Student Number: TUPM-26-4321
Project Title: Analysis of pH Buffering Capacity and Total 
Dissolved Solids in Surface Water Sources
Course / Section: EDS 4321 — Environmental Data Science
Submission Date: December 6, 2026

============================================================
📦 PROJECT OVERVIEW
============================================================

This project investigates whether sulfate concentration acts 
as a natural pH buffering agent in surface water sources. 
Water quality data from 2,011 samples were analyzed and 
presented through a web-based dashboard.

============================================================
📁 FOLDER & FILE STRUCTURE
============================================================

EDS_4321_Pascual/
├── app.py                  ← Main Flask web application
├── models.py               ← Database & User model
├── forms.py                ← Login / Registration forms
├── requirements.txt        ← Required Python packages
├── README.txt              ← This file
│
├── data/
│   └── water_potability.csv   ← Source dataset
│
├── analysis/
│   └── pipeline.py            ← Data cleaning & statistics
│
├── templates/                 ← Web page templates
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── methodology.html
│   └── logout.html
│
└── static/                    ← Images, charts, assets
    ├── chart1_ph_vs_tds.png
    ├── chart2_ph_boxplot.png
    ├── chart3_correlation.png
    ├── animation1.gif        ← Placeholder
    └── animation2.gif        ← Placeholder

============================================================
🔧 HOW TO RUN THE APPLICATION
============================================================

STEP 1 — Open Terminal and navigate to the project folder:
    cd C:\Users\YourName\Desktop\EDS_4321_Pascual

STEP 2 — Create a virtual environment (first time only):
    python -m venv venv

STEP 3 — Activate the virtual environment:
    venv\Scripts\activate

STEP 4 — Install dependencies:
    pip install -r requirements.txt

STEP 5 — Run the application:
    python app.py

STEP 6 — Open in your web browser:
    http://127.0.0.1:5000

============================================================
📊 DATASET INFORMATION
============================================================

Source: Kaggle — Water Potability Dataset
URL: https://www.kaggle.com/datasets/adityakadiwal/water-potability
Original Records: 3,276
Cleaned Records Used: 2,011
Key Variables: pH, Hardness, Solids (TDS), Sulfate, Potability

============================================================
🔬 METHODOLOGY SUMMARY
============================================================

1. Data Import — Load CSV file into Pandas DataFrame
2. Data Cleaning — Remove missing values & duplicates
3. Grouping — Split at Sulfate = 300 mg/L threshold
   • Buffered Group: Sulfate ≥ 300 mg/L  (n = 1,523)
   • Unbuffered Group: Sulfate < 300 mg/L (n =   488)
4. Statistics — Mean, standard deviation, correlation
5. Visualization — Scatter plot, box plot, heatmap

============================================================
📈 KEY FINDINGS
============================================================

• Buffered Group (≥300 mg/L Sulfate):
  - Mean pH: 7.08  |  Std Dev: 0.52  → ✅ More stable

• Unbuffered Group (<300 mg/L Sulfate):
  - Mean pH: 6.99  |  Std Dev: 0.85  → ⚠️ More variable

• Conclusion: Higher sulfate levels correlate with 
  significantly more stable pH readings, suggesting 
  sulfate functions as a natural buffering agent.

============================================================
📝 NOTES
============================================================

• Files animation1.gif and animation2.gif in the static/
  folder are placeholders. Full animated visualizations 
  are reserved for future development.

• All charts, statistical analysis, and web pages are 
  fully functional and complete.

============================================================
