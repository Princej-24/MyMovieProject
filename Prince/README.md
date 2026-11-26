# CINEMA INTELLIGENCE: Movie Ratings and Box-Office Analysis Platform
### Complete Data Analytics Project | Python + SQL + Power BI + Excel + Streamlit

**Project Number:** 22  
**Developer:** Prince  
**Institution:** ABES Engineering College  
**Degree:** B.Tech Computer Science and Engineering (CSE)  
**Operating System:** Windows 11 (64-bit)  
**Academic Session:** 2025–2026  

---

## 1. Executive Summary

**CINEMA INTELLIGENCE** is an end-to-end business intelligence and data engineering platform studying the relationships between motion picture budgets, global box-office revenues, IMDb user ratings, release timelines, genres, directors, and production companies across 1972–2025.

The platform processes **10,250 production movie records** (combining 50 verified historical benchmark blockbusters with 10,200 reproducible synthetic films). It incorporates an automated ETL cleaning pipeline resolving 14 real-world data quality anomalies, a relational Star Schema database on SQLite with Oracle SQL enterprise mirrors, an automated 12-sheet Excel analytics workbook, complete Power BI data modeling assets, an 18-case automated test suite (`pytest`), and a modern 12-page interactive web dashboard built with Streamlit and Plotly.

---

## 2. Key Architecture & Features

```
[Raw Corrupted Data] ──> [Python ETL & Cleaning Pipeline] ──> [Reconciled Master Dataset]
                                                                        │
        ┌───────────────────────────────────────────────────────────────┴──────────────────────────────┐
        ▼                                                               ▼                              ▼
[SQLite Star Schema DB]                                     [Streamlit Interactive App]     [12-Sheet Excel Workbook]
(FACT_MOVIE + 6 Dimensions)                                 (12 Pages + 4 Drill-Downs)      (openpyxl Automated Model)
        │                                                               │                              │
        ▼                                                               ▼                              ▼
[Oracle 19c/21c DDL Scripts]                                [Power BI Model & DAX Guide]    [Pytest QA Suite (18 Tests)]
```

### Core Deliverables
- **Data Engineering:** Automated remediation of 14 controlled data flaws (negative financials, out-of-bounds ratings, unparseable dates, revenue discrepancies, and duplicate keys).
- **Relational Star Schema:** Central `FACT_MOVIE_PERFORMANCE` table joined to 6 dimensions (`DIM_MOVIE`, `DIM_DATE`, `DIM_GENRE`, `DIM_DIRECTOR`, `DIM_PRODUCTION_COMPANY`, `DIM_COUNTRY`) with 4 pre-built analytical views.
- **Enterprise SQL:** 11 standalone SQL scripts covering data quality, ratings, box-office, and revenue reconciliation in both SQLite and Oracle SQL (19c/21c).
- **Interactive Web Platform:** 12-page Streamlit application with custom CSS styling, dynamic sliders, multi-select filters, and 4 multi-tier drill-down paths.
- **Automated Spreadsheet Model:** 12-sheet formatted Excel workbook (`Movie_Analytics_Dashboard.xlsx`) built via OpenPyXL with formulas, currency styles, and executive dashboard canvas.
- **Power BI Assets:** Star Schema CSV feeds, complete DAX calculation scripts (`powerbi/dax_measures.dax`), Power Query M code, and visual build guides.
- **Quality Assurance:** 18 automated unit and integration tests executed with 100% pass rate in Pytest.
- **Cross-Tool Metric Reconciliation:** Verified exact match across Python, SQL, and Excel for all macro metrics.

---

## 3. Technology Stack

| Layer | Technologies Used |
|---|---|
| **Programming Language** | Python 3.15.1 (64-bit) |
| **Data Manipulation & ETL** | Pandas 3.1.1, NumPy 2.5.5 |
| **Data Visualization** | Plotly 7.2.0, Matplotlib 3.11.2, Seaborn 0.13.2 |
| **Web Dashboard Framework** | Streamlit 1.67.0 |
| **Relational Databases** | SQLite 3.53.4 (Local live engine), Oracle Database 19c/21c (Enterprise DDL) |
| **Spreadsheet Engine** | Microsoft Excel via OpenPyXL 3.1.5 |
| **Business Intelligence** | Microsoft Power BI (Star Schema Model, DAX Measures, Power Query M) |
| **Testing Harness** | Pytest 9.2.0 |

---

## 4. Dataset Specification & Provenance

The project utilizes a reconciled dataset of **10,250 records** spanning 1972 to 2025:
1. **Public Reference Benchmark (50 records):** Verified historical blockbusters (*Avatar*, *Titanic*, *Avengers: Endgame*, *The Dark Knight*, *Oppenheimer*, *Spirited Away*, *The Godfather*) sourced from IMDb and Box Office Mojo public box-office records (`data_source = 'Public Benchmark'`).
2. **Synthetic Cohort (10,200 records):** Statistically sound simulated features generated with a fixed seed (`42`) following realistic lognormal budget distributions, realistic ratings, and studio associations (`data_source = 'Synthetic'`).
3. **Controlled Corrupted Raw Data (10,300 records):** Injected with 14 controlled quality anomalies to test and prove data cleaning efficacy.

### Financial Assumptions
- **Direct Theatrical Profit:** $\text{Worldwide Revenue} - \text{Budget}$ (excludes downstream marketing, theatrical splits, streaming rights, and taxes).
- **Safe ROI Calculation:** $\left(\frac{\text{Profit}}{\text{Budget}}\right) \times 100$ protected against zero and missing budgets.
- **Revenue Reconciliation Law:** $\text{Worldwide Revenue} = \text{Domestic Revenue} + \text{International Revenue}$.
- **Rating Leadership Threshold:** All top-rated rankings enforce a minimum filter of $\ge 1,000$ IMDb votes to eliminate sample-size distortion.

---

## 5. Quick Start Instructions (Windows 11)

### Option A: One-Click Launch (Recommended)
Double-click `run_project.bat` in the project root directory.

### Option B: Terminal Command Launch
1. Open PowerShell inside the project directory:
   ```powershell
   cd "c:\Users\rahul\Desktop\Prince"
   ```
2. Run the end-to-end Python pipeline (ETL, charts, and SQLite database):
   ```powershell
   python src/main.py
   ```
3. Launch the Streamlit interactive dashboard:
   ```powershell
   streamlit run app.py
   ```
4. Open your browser at:
   ```
   http://localhost:8501
   ```

---

## 6. Project Directory Map

```
Prince/
│
├── app.py                                # Streamlit CINEMA INTELLIGENCE entry point
├── run_project.bat                       # One-click Windows launch script
├── requirements.txt                      # Package dependencies
├── README.md                             # Project overview and instructions
├── PROJECT_REPORT.md                     # Academic Report (21 Chapters)
├── .gitignore                            # Git exclusion rules
│
├── data/
│   ├── raw/                              # Public benchmarks & corrupted raw data
│   ├── synthetic/                        # 10,200 synthetic records (Seed 42)
│   └── processed/                        # Reconciled production datasets
│
├── src/                                  # Modular analytics package
│   ├── data_loader.py                    # Multi-source loader
│   ├── data_cleaning.py                  # 14-anomaly cleaning pipeline
│   ├── data_validation.py                # Schema & anomaly validator
│   ├── eda.py                            # Static chart rendering engine
│   ├── financial_analysis.py             # Profit & ROI logic
│   ├── genre_analysis.py                 # Genre performance analytics
│   ├── director_analysis.py              # Director career metrics
│   ├── production_analysis.py            # Studio analytics
│   └── main.py                           # Master pipeline orchestrator
│
├── database/
│   ├── sqlite/movie_analytics.db         # Live SQLite Star Schema Database
│   ├── oracle/                           # Oracle 19c/21c DDL and views
│   └── sql/                              # 11 standalone SQL analytical scripts
│
├── dashboard/
│   └── styles/custom.css                 # Custom CSS styling
│
├── powerbi/
│   ├── datasets/                         # Clean CSV dimensional feeds
│   ├── dax_measures.dax                  # Complete DAX formula library
│   ├── power_query.m                     # Power Query M transformation script
│   └── POWER_BI_GUIDE.md                 # Step-by-step visual build guide
│
├── excel/
│   └── Movie_Analytics_Dashboard.xlsx    # 12-sheet formatted workbook
│
├── visualizations/                       # 15 high-res analytical charts (PNG)
├── reports/                              # Automated audit & reconciliation logs
├── documentation/                        # Comprehensive technical documentation
├── presentation/                         # 5-minute demo script & 35 viva Q&As
└── tests/                                # 18-case automated pytest suite
```

---

## 7. Automated Testing & Cross-Tool Reconciliation

Run all 18 automated test cases:
```powershell
python -m pytest -v
```

### Verified Cross-Tool Macro Metrics
| Metric | Python | SQLite Database | Excel Workbook | Power BI Status |
|---|---|---|---|---|
| **Total Movie Count** | 10,250 | 10,250 | 10,250 | Pending Manual Verification |
| **Worldwide Revenue** | $2,359,172,746,707 | $2,359,172,746,707 | $2,359,172,746,707 | Pending Manual Verification |
| **Domestic Revenue** | $788,202,494,697 | $788,202,494,697 | $788,202,494,697 | Pending Manual Verification |
| **International Revenue** | $1,570,970,252,010 | $1,570,970,252,010 | $1,570,970,252,010 | Pending Manual Verification |
| **Average IMDb Rating** | 6.50 | 6.50 | 6.50 | Pending Manual Verification |
| **Total Simplified Profit** | $1,621,766,551,707 | $1,621,766,551,707 | $1,621,766,551,707 | Pending Manual Verification |
| **Average ROI Percentage** | 221.49% | 221.49% | 221.49% | Pending Manual Verification |

---

## 8. Author & Academic Submission

- **Student Developer:** Prince
- **College:** ABES Engineering College
- **Degree:** B.Tech Computer Science and Engineering
- **Project Number:** 22
- **Academic Year:** 2025–2026
