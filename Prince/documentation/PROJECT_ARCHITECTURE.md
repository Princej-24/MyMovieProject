# System Architecture & Technical Topology

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  

---

## 1. High-Level Architectural Flow

The CINEMA INTELLIGENCE platform integrates an automated pipeline transitioning raw movie records through ETL transformation, dimensional relational modeling, statistical data visualization, and multi-tier interactive presentation.

```mermaid
flowchart TD
    subgraph Data_Layer ["1. Data Acquisition & Staging"]
        A1["Public Benchmark Films (50 Films)"] --> A3["Raw Corrupted Dataset (10,300 Records)"]
        A2["Synthetic Generator (10,200 Records)"] --> A3
    end

    subgraph ETL_Layer ["2. Data Engineering & Cleansing"]
        A3 --> B1["Cleaning & Remediation Engine (src/data_cleaning.py)"]
        B1 --> B2["Schema & Anomaly Validator (src/data_validation.py)"]
        B2 --> B3["Reconciled Production Dataset (cleaned_movies.csv: 10,250 Records)"]
    end

    subgraph Modeling_Layer ["3. Relational Dimensional Modeling"]
        B3 --> C1["SQLite Database Builder (database/build_database.py)"]
        C1 --> C2[("FACT_MOVIE_PERFORMANCE (Star Schema)")]
        C2 --> C3["Analytical Views (VW_EXECUTIVE_SUMMARY, etc.)"]
        C2 --> C4["Oracle 19c/21c DDL Scripts (database/oracle/)"]
    end

    subgraph Presentation_Layer ["4. Multi-Tool Analytics & Dashboards"]
        B3 --> D1["Streamlit Application: CINEMA INTELLIGENCE (app.py)"]
        B3 --> D2["Excel Dashboard (Movie_Analytics_Dashboard.xlsx)"]
        C2 --> D3["Power BI Data Model & DAX Measures (powerbi/)"]
        B3 --> D4["EDA Visualizations Engine (visualizations/)"]
    end

    subgraph QA_Layer ["5. Quality Assurance & Auditing"]
        B3 & C2 & D2 --> E1["Pytest Automated Harness (18 Test Cases)"]
        E1 --> E2["Reconciliation Report (reconciliation_report.md)"]
    end
```

---

## 2. Component Design & Interoperability

1. **Storage Tier:**
   - Raw CSV artifacts preserved in `data/raw/` to ensure full auditability.
   - Reconciled CSV in `data/processed/` acting as the single immutable source of truth.
   - Relational Star Schema database in `database/sqlite/movie_analytics.db` with indexed foreign keys and virtual views.
2. **Business Logic Tier (`src/`):**
   - Pure functional separation across data extraction, validation, financial safety, genre trends, director career metrics, and studio portfolios.
3. **Application & Dashboard Tier:**
   - Dynamic Streamlit application with custom CSS styling, Plotly interactivity, and 4 multi-level drill-down workflows.
   - Complete Power BI model assets ready for executive reporting.
   - Self-contained 12-sheet Excel analytics workbook with formulas and KPI cards.
