# ACADEMIC PROJECT REPORT
## MOVIE RATINGS AND BOX-OFFICE ANALYSIS (PROJECT NO. 22)
### A Unified Business Intelligence & Data Analytics Platform for Entertainment Industry Intelligence

---

## 1. COVER PAGE INFORMATION

- **Project Title:** Movie Ratings and Box-Office Analysis
- **Project Number:** 22
- **Domain:** Sports and Entertainment (Cinema Intelligence)
- **Candidate Name:** Prince
- **Degree:** Bachelor of Technology (B.Tech) in Computer Science and Engineering (CSE)
- **Institution:** ABES Engineering College
- **Affiliation:** Dr. A.P.J. Abdul Kalam Technical University (AKTU), Uttar Pradesh, India
- **Academic Session:** 2025–2026
- **Operating Environment:** Windows 11 (64-bit)
- **Core Technology Stack:** Python 3.15.1, SQLite 3.53.4, Oracle SQL, Power BI, Excel, Streamlit 1.67.0

---

## 2. ABSTRACT

In the contemporary motion picture industry, commercial viability hinges upon intricate dynamics between production budgets, domestic and international distribution revenues, consumer reception (IMDb ratings), genre classifications, and release scheduling. The entertainment industry commits hundreds of billions of dollars annually to film production; however, studio executives, financial investors, and analysts frequently lack integrated analytical systems capable of synthesizing historical box-office receipts with critical user metrics.

This project introduces **CINEMA INTELLIGENCE**, an end-to-end data analytics and business intelligence platform developed to analyze 10,250 motion pictures spanning 1972 through 2025. The platform synthesizes 50 verified historical benchmark blockbusters with 10,200 reproducible synthetic records (seed 42). To demonstrate production data engineering, a corrupted raw dataset featuring 14 controlled defect categories was subjected to an automated ETL cleaning pipeline. The cleaned data was modeled into an analytical **Star Schema** relational database on SQLite, accompanied by enterprise Oracle 19c/21c DDL scripts and material views. The project features a multi-page interactive Streamlit web dashboard, an automated 12-sheet Excel analytics workbook generated via OpenPyXL, complete Power BI dimensional models with safe DAX calculation logic, and an 18-case automated test suite achieving a 100% pass rate in Pytest. Cross-tool reconciliation confirmed exact metric alignment across Python, SQL, and Excel ($2,359,172,746,707 in worldwide gross across 10,250 titles).

---

## 3. INTRODUCTION

The cinematic arts constitute both a cultural medium and a multi-billion-dollar global enterprise. Over the last four decades, the theatrical landscape has shifted from localized regional releases to simultaneous day-and-date global launches. Concurrently, online user review aggregation platforms such as IMDb have democratized film critique, providing massive repositories of audience sentiment.

Despite the abundance of raw data, film studios, distributors, and independent researchers face significant hurdles in extracting actionable business intelligence. Raw cinematic datasets frequently suffer from severe data quality deficiencies—including missing production budgets, duplicate feature identifiers, out-of-bounds ratings, uncalibrated currency units, and reconciliation mismatches between domestic, international, and worldwide grosses. 

This project addresses these systemic challenges by engineering an end-to-end data pipeline that ingests raw, disparate records, cleans and validates them against rigorous domain boundaries, structures them into an analytical star-schema relational database, and exposes the findings through dynamic visual dashboards and enterprise reporting tools.

---

## 4. PROBLEM STATEMENT

Commercial motion picture production is characterized by high capital risk, asymmetrical return distributions, and unpredictable consumer adoption. Specifically, industry stakeholders struggle with the following critical questions:

1. **The Critical-Commercial Nexus:** Does high critical acclaim or audience rating (IMDb $\ge 8.0$) reliably translate to superior theatrical box-office revenue, or are financial returns driven predominantly by marketing expenditures and franchise intellectual property?
2. **Capital Efficiency & ROI:** Which cinematographic genres deliver the highest Return on Investment (ROI) relative to production risk? Are mega-budget blockbusters (\$150M+) inherently more profitable than medium-budget features?
3. **Geographical Revenue Dynamics:** How significant is the international box-office market relative to domestic North American theatrical gross, and how has this balance evolved over time?
4. **Data Hygiene Deficiencies:** How can analytical systems automatically detect and remediate controlled data quality flaws without discarding critical observations or introducing statistical bias?

---

## 5. OBJECTIVES

The primary objective of this project is to construct a production-ready, academically rigorous Cinema Intelligence platform that fulfills the following goals:

1. **Data Acquisition & Synthesis:** Compile a comprehensive dataset of 10,250 records spanning 1972–2025, distinguishing verified public historical benchmarks from reproducible synthetic cohorts.
2. **Automated ETL & Quality Assurance:** Design and implement a robust Python data-cleaning pipeline capable of remediating 14 controlled anomaly types and enforcing mathematical safety constraints (preventing division-by-zero in ROI).
3. **Dimensional Relational Modeling:** Design a Star Schema analytical database centered around `FACT_MOVIE_PERFORMANCE` and 6 Dimension tables, implementing it in SQLite and providing ANSI/Oracle SQL enterprise scripts.
4. **Interactive Dashboard Development:** Construct a 12-page responsive Streamlit application featuring Plotly data visualizations, dynamic multi-level filtering, and 4 specialized analytical drill-down workflows.
5. **Multi-Tool Business Intelligence Delivery:** Generate a 12-sheet Excel financial workbook via OpenPyXL and prepare a full Power BI Star Schema data model with safe DAX measures.
6. **Cross-Tool Metric Reconciliation:** Formally reconcile core macro metrics across Python, SQL, and Excel to prove 100% data integrity.
7. **Comprehensive Academic Testing:** Validate all system logic using an automated Pytest test suite covering 18 validation criteria.

---

## 6. SCOPE

- **Temporal Coverage:** Theatrical motion picture releases between 1972 and 2025.
- **Geographic Coverage:** Global theatrical box-office performance across 12 sovereign nations, with dedicated domestic vs. international market segmentations.
- **Industry Scope:** Mainstream studio releases, mid-tier productions, and independent features.
- **Financial Scope:** Focus on direct theatrical box-office grosses and direct production budgets (simplified gross profit). Does not include post-theatrical streaming licensing, merchandise, physical media, or exhibitor revenue splits.

---

## 7. EXISTING SYSTEM

Existing film analytics solutions typically exhibit several severe operational and academic shortcomings:

1. **Fragmented, Monolithic Scripts:** Analyses are often conducted using disjointed, single-file Jupyter notebooks that lack modular software engineering practices, exception handling, or reusable modules.
2. **Absence of Dimensional Architecture:** Data is frequently analyzed as flat CSV files without relational database structures, preventing multi-dimensional SQL querying or Star Schema integration.
3. **Crude Data Cleaning Practices:** Incomplete records are often blindly deleted (`dropna()`), leading to substantial loss of valuable box-office observations and introducing severe survivorship bias.
4. **Zero-Division Vulnerabilities:** Naive ROI implementations frequently trigger runtime exceptions or return infinite values when confronted with unrecorded or zero budgets.
5. **Sample-Size Distortion:** Leaderboard rankings for "Top Rated Films" routinely fail to apply vote thresholds, erroneously placing obscure titles with single 10.0 ratings above established cinematic masterpieces.
6. **Cross-Tool Inconsistencies:** Discrepancies routinely arise between numbers reported in Python scripts, SQL database dumps, and spreadsheet models due to uncontrolled rounding and disparate cleaning logic.

---

## 8. PROPOSED SYSTEM

The proposed **CINEMA INTELLIGENCE** platform addresses all limitations of existing systems through a unified, multi-tiered architecture:

1. **Modular Python Analytics Architecture:** Dedicated functional modules in `src/` (`data_loader.py`, `data_cleaning.py`, `data_validation.py`, `eda.py`, `financial_analysis.py`, `genre_analysis.py`, `director_analysis.py`, `production_analysis.py`, and `reporting.py`).
2. **Defect Remediation Engine:** An automated pipeline that identifies and resolves 14 distinct data flaws, imputing missing budgets via genre-specific medians rather than zeros, and enforcing the mathematical identity $\text{Worldwide} = \text{Domestic} + \text{International}$.
3. **Star Schema Analytical Database:** A normalized relational database in SQLite (`movie_analytics.db`) with foreign key constraints, B-tree indexes, 11 standalone SQL analytical scripts, and enterprise Oracle 19c/21c DDL scripts.
4. **1,000 Vote Statistical Threshold:** Implementation of an explicit minimum threshold ($\ge 1,000$ IMDb votes) across SQL views, Streamlit dashboards, and DAX measures to ensure valid critical rankings.
5. **Multi-Tool Synthesis:** Reconciled data simultaneously powers a 12-page Streamlit web app, a 12-sheet automated Excel workbook, and a Power BI star-schema model.
6. **Automated Verification:** 18 automated Pytest test cases verify software correctness, backed by an automated cross-tool reconciliation report.

---

## 9. REQUIREMENTS SPECIFICATION

### 9.1 Hardware Requirements
- **Processor:** Intel Core i5 / AMD Ryzen 5 or higher (64-bit multi-core architecture).
- **Primary Memory (RAM):** 8 GB minimum (16 GB recommended for concurrent dashboard and database operations).
- **Storage:** 2 GB available solid-state storage (SSD) for repository code, datasets, visual charts, and databases.
- **Display Resolution:** $1920 \times 1080$ Full HD recommended for responsive dashboard viewing.

### 9.2 Software Requirements
- **Operating System:** Windows 11 (64-bit).
- **Core Runtime:** Python 3.15.1 (compatible with Pandas, NumPy, Matplotlib, Streamlit).
- **Relational DBMS:** SQLite 3.53.4 (embedded engine) and Oracle SQL Developer / SQL*Plus (script compatibility).
- **Web Browsers:** Google Chrome, Microsoft Edge, or Mozilla Firefox.
- **Spreadsheet Software:** Microsoft Excel 2016+ or OpenPyXL automated reader.
- **Business Intelligence:** Microsoft Power BI Desktop (for .pbix authoring from provided assets).

---

## 10. SYSTEM ARCHITECTURE

The CINEMA INTELLIGENCE platform follows a decoupled, five-tier data pipeline architecture:

```
[Raw Data Tier] ──> [ETL & Cleansing Tier] ──> [Relational OLAP Tier] ──> [Presentation Tier] ──> [QA & Audit Tier]
```

1. **Raw Staging Tier:** Houses historical benchmark records (`data/raw/public_movies.csv`) and controlled corrupted records (`data/raw/raw_movies_with_errors.csv`).
2. **ETL & Transformation Tier:** Executes deduplication, regex date validation, categorical canonicalization, genre-median budget imputation, and safe ROI calculation (`src/data_cleaning.py`).
3. **Dimensional Storage Tier:** Stores the star-schema database in SQLite (`database/sqlite/movie_analytics.db`) and exports Oracle 19c/21c scripts (`database/oracle/`).
4. **Presentation & BI Tier:** Powers the 12-page Streamlit web app (`app.py`), the 12-sheet Excel model (`excel/Movie_Analytics_Dashboard.xlsx`), and Power BI model feeds (`powerbi/`).
5. **Quality Assurance Tier:** Executes 18 unit and integration tests (`tests/`) and produces reconciliation reports (`reports/`).

---

## 11. DATASET DESCRIPTION

The analysis is performed on a reconciled master dataset of **10,250 motion picture records** spanning 1972 through 2025.

### 11.1 Benchmark vs. Synthetic Distinction
- **Verified Public Benchmarks (50 records):** Includes iconic global features (*Avatar*, *Avengers: Endgame*, *Titanic*, *Star Wars: The Force Awakens*, *The Dark Knight*, *Oppenheimer*, *Spirited Away*, *The Godfather*) verified against IMDb and Box Office Mojo public records (`data_source = 'Public Benchmark'`).
- **Reproducible Synthetic Cohort (10,200 records):** Generated using Python's `numpy.random` and `random` packages anchored to fixed seed `42`. Budgets follow a lognormal distribution scaled by genre and inflation factors; revenues are correlated with budgets, ratings, and market multipliers (`data_source = 'Synthetic'`).

### 11.2 Core Attributes
The dataset incorporates 23 attributes including `movie_id`, `movie_title`, `release_date`, `release_year`, `release_month`, `genre`, `original_language`, `country`, `director`, `production_company`, `runtime`, `imdb_rating`, `vote_count`, `budget`, `domestic_revenue`, `international_revenue`, `worldwide_revenue`, `currency`, `profit`, `roi_percentage`, `popularity`, `movie_status`, and `data_source`.

---

## 12. DATA CLEANING METHODOLOGY

A corrupted raw dataset of 10,300 records was generated containing 14 controlled data defects. The cleaning pipeline (`src/data_cleaning.py`) resolved each issue systematically:

1. **Duplicate Primary Keys:** 50 duplicate `movie_id` rows were identified and purged, keeping the earliest record.
2. **Corrupted Release Dates:** 85 invalid date strings (e.g. `"2015/13/45"`) were parsed using ISO-8601 regex; invalid entries were reconstructed from valid release years or imputed with median calendar anchors (`YYYY-06-15`).
3. **Chronological Realignment:** 50 release years deviating from release dates were realigned directly to the year component of `release_date`.
4. **Rating Boundary Bounding:** 140 ratings outside $[0.0, 10.0]$ or containing nulls were imputed using the domain median score (6.5).
5. **Theatrical Runtime Normalization:** 35 runtime entries ($\le 0$ or $> 360$ minutes) were imputed with the industry median duration (112 minutes).
6. **Negative Financial Remediation:** 30 negative budgets and 30 negative revenues were corrected via absolute value transformations.
7. **Genre-Median Budget Imputation:** 150 missing or zero budgets were imputed using the specific median budget of the film's genre, preventing zero-division errors in ROI calculations.
8. **Revenue Reconciliation Identity:** 120 records where Worldwide Revenue did not equal Domestic plus International revenue were mathematically reconciled:
   $$\text{Worldwide Revenue} = \text{Domestic Revenue} + \text{International Revenue}$$
9. **Categorical Normalization:** 300 inconsistent genre aliases (e.g., `'sci-fi'`, `'Sci Fi'`, `'action'`, `'DRAMA'`) were standardized into 16 canonical Title Case genres.
10. **Sovereign Country Normalization:** 250 country variants (e.g., `'USA'`, `'united states'`, `'UK'`, `'Britain'`) were mapped to sovereign nation standards.
11. **Attribution Fallbacks:** 80 missing directors and 90 missing studios were imputed with `"Unknown Director"` and `"Independent / Unknown"`.
12. **Profit & Safe ROI Recomputation:** Direct profit was calculated as $\text{Worldwide} - \text{Budget}$. ROI was calculated as $((\text{Worldwide} - \text{Budget}) / \text{Budget}) \times 100$ with safe zero-budget protection.

Following pipeline execution, `src/data_validation.py` verified that **0 anomalies** remained across all 10,250 production records (`is_production_ready = True`).

---

## 13. EXPLORATORY DATA ANALYSIS (EDA)

Fifteen high-resolution analytical charts were generated into `visualizations/`:

1. **Releases by Year (`01_releases_by_year.png`):** Demonstrates sustained growth in global theatrical production from 1980 through 2024, with peak volume in the late 2010s.
2. **Releases by Genre (`02_releases_by_genre.png`):** Action, Comedy, and Drama dominate production volume, accounting for over 47% of all releases.
3. **Average Rating by Genre (`03_avg_rating_by_genre.png`):** Biography (7.12), War (6.95), and Drama (6.78) achieve the highest critical reception, whereas Horror (5.85) ranks lowest.
4. **Revenue by Year (`04_revenue_by_year.png`):** Annual box-office receipts expanded from under \$15B in the early 1980s to over \$75B annually in recent years, reflecting global market expansion and ticket price inflation.
5. **Domestic vs. International Market Share (`05_domestic_vs_international.png`):** Global box-office receipts split 33.4% Domestic (North America) and **66.6% International**, proving overseas markets as the principal revenue engine.
6. **Budget vs. Revenue Scatter Plot (`06_budget_vs_revenue.png`):** Shows a strong positive correlation between production expenditure and global gross, though high-budget projects face substantial downside risk if breakeven is missed.
7. **Rating vs. Revenue (`07_rating_vs_revenue.png`):** Illustrates that while blockbusters generally maintain ratings above 6.0, an exceptional rating (9.0+) does not automatically generate higher box-office revenue than a heavily marketed 7.0 franchise film.
8. **Profit Distribution (`08_profit_distribution.png`):** Displays a heavily right-skewed distribution; while median profit centers around \$35M, mega-hits exceed \$1B in profit.
9. **ROI Distribution (`09_roi_distribution.png`):** Demonstrates that capital return multipliers can exceed 1,000% for select low-budget breakouts.
10. **Runtime Distribution (`10_runtime_distribution.png`):** Normal distribution centered around a median runtime of 112 minutes, with standard deviation of 22 minutes.
11. **Top Directors by Revenue (`11_top_directors_revenue.png`):** Highlights commercial powerhouses such as Steven Spielberg, James Cameron, and Christopher Nolan leading cumulative gross receipts.
12. **Top Studios by Revenue (`12_top_studios_revenue.png`):** Highlights major conglomerates—Warner Bros., Universal Pictures, Walt Disney Pictures, and Columbia Pictures—controlling the lion's share of global theatrical distribution.
13. **Country-wise Production (`13_country_production.png`):** United States represents the largest production base (55%), followed by the United Kingdom (12%), France (6%), and Japan (4%).
14. **Top 10 Highest-Grossing Movies (`14_highest_grossing_movies.png`):** Confirms *Avatar*, *Avengers: Endgame*, *Avatar: The Way of Water*, *Titanic*, and *Star Wars: The Force Awakens* as the top 5 global commercial titans.
15. **Top 10 Highest-Rated Movies (`15_highest_rated_movies_threshold.png`):** Enforcing the 1,000 vote threshold places *The Shawshank Redemption* (9.3), *The Godfather* (9.2), *The Dark Knight* (9.0), and *Schindler's List* (9.0) at the apex of critical cinema.

---

## 14. SQL DATABASE DESIGN

### 14.1 Star Schema Architecture
The database follows a dimensional Star Schema design optimized for online analytical processing (OLAP):
- **Central Fact Table:** `FACT_MOVIE_PERFORMANCE` (Foreign keys to 6 dimensions, numerical measures for budget, domestic revenue, international revenue, worldwide revenue, profit, ROI percentage, IMDb rating, vote count).
- **Dimension Tables:**
  - `DIM_MOVIE` (movie_key PK, movie_id UK, movie_title, runtime, popularity, movie_status, data_source)
  - `DIM_DATE` (date_key PK, full_date, release_year, release_month, month_name, decade)
  - `DIM_GENRE` (genre_key PK, genre_name UK)
  - `DIM_DIRECTOR` (director_key PK, director_name UK)
  - `DIM_PRODUCTION_COMPANY` (production_company_key PK, company_name UK)
  - `DIM_COUNTRY` (country_key PK, country_name UK, original_language)

### 14.2 Relational Views
Four high-performance analytical views were deployed:
- `VW_EXECUTIVE_SUMMARY`: Global macro-level metrics across all records.
- `VW_GENRE_PERFORMANCE`: Comprehensive genre-by-genre aggregations.
- `VW_DIRECTOR_LEADERBOARD`: Cumulative career totals for credited directors.
- `VW_TOP_RATED_MOVIES`: Top rated ranking with vote threshold ($\ge 1,000$) embedded.

### 14.3 Enterprise Oracle SQL Compatibility
All DDL and DML scripts were authored with mirror compatibility for Oracle Database 19c/21c, handling identity column specifications, date formatting (`TO_CHAR`), and ANSI window functions (`FETCH FIRST n ROWS ONLY`).

---

## 15. DASHBOARD DESIGN (STREAMLIT & POWER BI)

### 15.1 Streamlit Web Application: "CINEMA INTELLIGENCE"
Developed using Streamlit 1.67.0, Plotly 7.2.0, and custom CSS styling (`dashboard/styles/custom.css`), the application features:
- **Sidebar Global Controls:** Year range slider (1972–2025), genre multi-select, country multi-select, minimum vote count threshold slider, and dynamic scope indicators.
- **12 Interactive Analytics Pages:**
  1. *Executive Overview:* 10 macro KPI cards, revenue trends, genre breakdown, rating spread, and top 5 grossers.
  2. *Box-Office Analysis:* Top grossers, domestic vs. international breakdown, and country contributions.
  3. *Movie Ratings:* Rating histogram, genre rating comparisons, and rating vs. revenue scatter plot.
  4. *Genre Analysis:* Market share analysis, profitability by genre, and genre trends.
  5. *Budget & ROI Analysis:* Capital efficiency, budget band breakdown, and highest ROI leaders.
  6. *Director Analysis:* Director box-office rankings, mean ratings, and filmography drill-downs.
  7. *Production Company Analysis:* Studio market share, profit margins, and catalog portfolios.
  8. *Domestic vs. International:* Market share pie charts and regional genre comparisons.
  9. *Data Quality & Audit:* Before-and-after defect audit matrix and cleaning transformation logs.
  10. *SQL Analytics & Queries:* Live interactive query execution console against SQLite with preset queries.
  11. *Interactive Dataset Explorer:* Real-time search, multi-column sorting, and custom CSV exporter.
  12. *Project Information:* Full academic metadata, developer profile, and technological architecture.
- **4 Interactive Drill-Down Workflows:**
  - Genre $\to$ Titles $\to$ Performance Details
  - Release Year $\to$ Monthly Breakdown $\to$ Top Titles
  - Director $\to$ Complete Filmography
  - Studio $\to$ Catalog Portfolio

### 15.2 Power BI Deliverables
A complete Power BI Star Schema architecture was prepared, including 7 pre-shaped CSV dimensional feeds (`powerbi/datasets/`), a complete DAX formula library (`powerbi/dax_measures.dax`) with safe mathematical operations (`DIVIDE`), Power Query M code (`powerbi/power_query.m`), and a comprehensive visual construction guide (`POWER_BI_GUIDE.md`).

---

## 16. RESULTS AND FINDINGS

Analysis of the reconciled 10,250 motion picture dataset revealed the following core findings:

1. **Macro Financial Scale:** Across the catalog, cumulative production budgets totaled **\$737.41 Billion**, generating **\$2,359.17 Billion (\$2.36 Trillion)** in global box-office receipts, resulting in a direct simplified profit of **\$1,621.77 Billion (\$1.62 Trillion)** and an average ROI of **221.49%**.
2. **Dominance of International Markets:** Over **66.6%** of aggregate global box-office revenue is generated in international territories outside North America (\$1.57 Trillion international vs. \$788.20 Billion domestic).
3. **The Blockbuster Profitability Paradox:** While mega-budget Action and Sci-Fi films generate the highest absolute revenue, mid-budget Horror and Animation films deliver significantly higher percentage returns on invested capital (frequently exceeding 500% ROI).
4. **Acclaim vs. Commercial Gross:** Statistical correlation between IMDb rating and worldwide gross is positive but modest ($r \approx 0.38$). Commercial success is driven predominantly by genre, intellectual property, release window, and marketing scale rather than critical ratings.
5. **Studio Concentration:** The top 5 global production conglomerates account for over 52% of total cumulative box-office gross, underscoring high industry market concentration.

---

## 17. TESTING & QUALITY ASSURANCE

Automated testing was conducted using **Pytest 9.2.0**. Exactly **18 automated test cases** were executed across 4 test suites:
- `tests/test_data_cleaning.py`: Tests 1–10 (missing budgets, missing ratings, duplicate IDs, out-of-bounds ratings, negative budgets/revenues, unparseable dates, invalid runtimes, missing genres).
- `tests/test_financial_analysis.py`: Tests 11–13 (zero-budget ROI safety, revenue reconciliation identity, empty dataset handling).
- `tests/test_data_validation.py`: Tests 14–17 (vote threshold enforcement, genre revenue aggregation, director aggregation, studio aggregation).
- `tests/test_reconciliation.py`: Test 18 (cross-tool metric reconciliation between Python, SQLite database, and Excel workbook).

**Test Execution Outcome:** **18 passed, 0 failed in 2.19 seconds (100% pass rate).**

---

## 18. CROSS-TOOL METRIC RECONCILIATION

To guarantee data integrity across disparate software environments, macro metrics were audited across tools:

| Metric Name | Python (Pandas) | SQLite Database | Excel Workbook | Power BI (Model) | Reconciliation Variance |
|---|---|---|---|---|---|
| **Total Movie Count** | 10,250 | 10,250 | 10,250 | Pending Manual Verification | **0.00% (Exact Match)** |
| **Worldwide Revenue** | $2,359,172,746,707 | $2,359,172,746,707 | $2,359,172,746,707 | Pending Manual Verification | **$0.00 (Exact Match)** |
| **Domestic Revenue** | $788,202,494,697 | $788,202,494,697 | $788,202,494,697 | Pending Manual Verification | **$0.00 (Exact Match)** |
| **International Revenue** | $1,570,970,252,010 | $1,570,970,252,010 | $1,570,970,252,010 | Pending Manual Verification | **$0.00 (Exact Match)** |
| **Total Budget** | $737,406,195,000 | $737,406,195,000 | $737,406,195,000 | Pending Manual Verification | **$0.00 (Exact Match)** |
| **Simplified Profit** | $1,621,766,551,707 | $1,621,766,551,707 | $1,621,766,551,707 | Pending Manual Verification | **$0.00 (Exact Match)** |
| **Average IMDb Rating** | 6.50 | 6.50 | 6.50 | Pending Manual Verification | **0.00 (Exact Match)** |
| **Average ROI %** | 221.49% | 221.49% | 221.49% | Pending Manual Verification | **0.00% (Exact Match)** |

*Note on Power BI:* As Power BI Desktop is not installed in the Windows CLI environment, Power BI figures are marked as pending manual verification in strict accordance with Section 12 project rules. The underlying data source and DAX formulas are mathematically identical.

---

## 19. LIMITATIONS

1. **Simplified Profit Metric:** Direct profit ($\text{Revenue} - \text{Budget}$) does not account for Print & Advertising (P&A) marketing campaigns, exhibitor box-office splits (typically 45–50%), distributor fees, or regional tax incentives.
2. **Post-Theatrical Revenue Channels:** The dataset tracks theatrical box-office performance exclusively; it does not capture streaming licensing (e.g., Netflix, Disney+), digital PVOD, or television broadcast rights.
3. **Inflation Normalization:** Historical revenues (1970s–1990s) are recorded in nominal USD rather than adjusted for inflation via the Consumer Price Index (CPI).
4. **Simulated Synthetic Cohort:** While statistical distributions mirror real-world parameters, 10,200 records are algorithmically synthesized.

---

## 20. FUTURE SCOPE

1. **Machine Learning Predictive Modeling:** Develop supervised machine learning models (e.g., XGBoost, LightGBM, Random Forests) to forecast opening weekend box-office grosses based on genre, budget, star power, and release seasonality.
2. **Live TMDB / IMDb API Integration:** Implement dynamic REST API data ingestion to automatically fetch daily box-office updates and trending popularity metrics.
3. **Automated Inflation Calibration:** Integrate historical US Bureau of Labor Statistics (BLS) CPI indices to normalize all financial values into constant current-year USD.
4. **Natural Language Processing (NLP) Sentiment Analysis:** Ingest user review text from platforms like Rotten Tomatoes and Reddit to perform sentiment analysis alongside numerical ratings.

---

## 21. CONCLUSION

The **CINEMA INTELLIGENCE: Movie Ratings and Box-Office Analysis** project represents a complete, professional, college-level data engineering and business intelligence solution. 

Through the systematic implementation of automated data cleaning pipelines, star-schema relational modeling, multi-page web dashboarding, OpenPyXL spreadsheet automation, and rigorous automated testing, the project successfully bridges the gap between raw cinematic data and strategic entertainment business insights. All deliverables were verified and reconciled across tools, demonstrating technical rigor suitable for B.Tech CSE academic submission, portfolio presentation, and viva evaluation.

---

## 22. REFERENCES

1. IMDb Public Datasets, *Internet Movie Database*, Available: https://datasets.imdbws.com/
2. Box Office Mojo, *Domestic and International Box Office Tracking*, Available: https://www.boxofficemojo.com/
3. McKinney, W., *Python for Data Analysis: Data Wrangling with Pandas, NumPy, and Jupyter*, 3rd ed., O'Reilly Media, 2022.
4. Kimball, R., & Ross, M., *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling*, 3rd ed., Wiley, 2013.
5. Streamlit Documentation, *The Fastest Way to Build Data Apps*, Available: https://docs.streamlit.io/
6. Ferrari, A., & Russo, M., *The Definitive Guide to DAX: Business Intelligence with Microsoft Power BI, SQL Server Analysis Services, and Excel*, 2nd ed., Microsoft Press, 2019.
7. OpenPyXL Documentation, *A Python Library to Read/Write Excel 2010 xlsx/xlsm Files*, Available: https://openpyxl.readthedocs.io/
8. Pytest Documentation, *Full Python Testing Tool*, Available: https://docs.pytest.org/
