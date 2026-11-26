# 5-Minute Practical Demonstration Script

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Presenter:** Prince  
**Institution:** ABES Engineering College | B.Tech CSE  
**Platform:** Windows 11 | Streamlit | SQLite | Power BI | Excel  

---

## Demonstrator Timing Breakdown (Total: 5 Minutes)

### Minute 0:00 – 0:45 | Introduction & Problem Formulation
- **Speaker:**  
  *"Good morning respected evaluators. My name is Prince, and I am presenting Project Number 22: 'Movie Ratings and Box-Office Analysis: Cinema Intelligence Platform'.*  
  *In the entertainment industry, studios invest hundreds of millions of dollars into theatrical productions. However, studios and analysts struggle with answering core business questions: Does critical acclaim guarantee commercial success? Which genres provide the safest return on capital? And how significant is the international market compared to domestic North American receipts?*  
  *To answer these questions, I engineered an end-to-end data analytics platform utilizing Python, SQLite, Microsoft Power BI, Excel, and an interactive Streamlit application."*

---

### Minute 0:45 – 1:45 | Data Pipeline & Automated Cleaning
- **Speaker:**  
  *"The project incorporates 10,250 production movie records, combining verified public blockbuster reference films from 1972 to 2025 with a reproducible 10,200 synthetic cohort.*  
  *To demonstrate real-world data engineering, I created a corrupted raw dataset with 14 controlled quality anomalies—including duplicate movie IDs, out-of-range IMDb ratings, negative budgets, and revenue reconciliation mismatches.*  
  *As demonstrated in my automated test suite, my Python cleaning pipeline purges duplicates, normalizes genres and sovereign countries, reconciles Worldwide Revenue as the sum of Domestic and International gross, and uses genre-median imputation for unrecorded budgets.*  
  *All 18 automated test cases in Pytest pass with 100% success."*

---

### Minute 1:45 – 2:30 | Database Engineering & Star Schema
- **Speaker:**  
  *"On the database tier, I designed a dimensional Star Schema centered on `FACT_MOVIE_PERFORMANCE`, surrounded by 6 dimension tables: `DIM_MOVIE`, `DIM_DATE`, `DIM_GENRE`, `DIM_DIRECTOR`, `DIM_PRODUCTION_COMPANY`, and `DIM_COUNTRY`.*  
  *I implemented this on SQLite for local execution, with comprehensive Oracle SQL 19c/21c DDL and analytical scripts prepared for enterprise deployment. I created high-performance views including `VW_EXECUTIVE_SUMMARY` and `VW_TOP_RATED_MOVIES`, where I enforced a critical business rule: a minimum threshold of 1,000 votes to eliminate sample size distortion in rating rankings."*

---

### Minute 2:30 – 4:00 | Live Streamlit Dashboard Demonstration ("CINEMA INTELLIGENCE")
- **Action:** Open browser to `http://localhost:8501`.
- **Speaker:**  
  *"Here is our live web platform, CINEMA INTELLIGENCE, built using Streamlit and Plotly:*  
  1. *On the **Executive Overview**, we see real-time KPI cards totaling 10,250 films, \$2.36 Trillion in global box-office gross, and an average IMDb rating of 6.5.*  
  2. *Navigating to **Box-Office Analysis**, we observe the revenue trajectory over time and the critical finding that over 58% of box-office revenue comes from international markets.*  
  3. *On **Movie Ratings**, our scatter plot proves that while ratings and revenue are positively correlated, commercial success is predominantly dictated by genre and distribution scale rather than critical praise.*  
  4. *Let's demonstrate an interactive drill-down: In **Genre Analysis**, selecting 'Sci-Fi' instantly recalibrates all KPIs, charts, and surfaces the top-performing titles.*  
  5. *In our **SQL Analytics** page, evaluators can inspect and execute live SQL queries directly against our SQLite database with instant tabular output.*  
  6. *Finally, the **Dataset Explorer** allows users to filter, search, and download custom sliced datasets as CSV."*

---

### Minute 4:00 – 4:35 | Power BI & Excel Deliverables
- **Speaker:**  
  *"In addition to the web app, I engineered:*  
  1. *A 12-sheet Excel workbook generated via OpenPyXL (`Movie_Analytics_Dashboard.xlsx`), complete with formatted tables, freeze panes, currency styling, and dynamic `=SUM()` and `=AVERAGE()` formulas.*  
  2. *A full Power BI Star Schema data model with dedicated CSV feeds, Power Query M scripts, and advanced DAX measures protecting against division-by-zero errors."*

---

### Minute 4:35 – 5:00 | Conclusion & Q&A Transition
- **Speaker:**  
  *"In conclusion, this project demonstrates end-to-end data analytics competence—from ETL pipeline design to dimensional modeling, automated cross-tool metric reconciliation, and modern interactive dashboarding.*  
  *Thank you for your time. I am now open to any viva questions."*
