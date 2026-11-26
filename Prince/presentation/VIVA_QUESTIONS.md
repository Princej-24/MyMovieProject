# Comprehensive Viva Voce Questions & Answers (35 Questions)

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Candidate:** Prince | ABES Engineering College | B.Tech CSE  

---

## Category 1: Python, Pandas & NumPy Fundamentals

#### Q1: Why did you choose Pandas and NumPy for the ETL and data manipulation pipeline?
**Answer:** Pandas provides fast, flexible DataFrame data structures specifically optimized for tabular manipulation, grouping, and time-series handling. NumPy provides underlying vectorized C-arrays, enabling mathematical calculations (such as safe ROI and currency transformations) to run orders of magnitude faster than native Python loops.

#### Q2: What is the purpose of `np.random.seed(42)` in synthetic data generation?
**Answer:** Setting a fixed pseudo-random seed (`42`) ensures exact reproducibility. Every time the generator executes, it generates the exact same sequence of numbers, guaranteeing identical test cases and datasets across different machines.

#### Q3: How did you handle division-by-zero when calculating Return on Investment (ROI)?
**Answer:** In Python, I used conditional lambda logic: `((worldwide - budget) / budget) * 100` only if `budget > 0`, otherwise returning `np.nan`. In SQL, I used `CASE WHEN budget > 0`, and in Power BI DAX, I utilized the safe `DIVIDE(profit, budget, BLANK())` function.

#### Q4: What does `drop_duplicates(subset=['movie_id'], keep='first')` do?
**Answer:** It scans the DataFrame for duplicate entries in the `movie_id` primary key column and retains only the first occurrence, discarding subsequent duplicate rows.

#### Q5: How did you impute missing movie budgets without biasing the dataset with zeros?
**Answer:** Imputing missing budgets with `0` would artificially inflate ROI percentages to infinity. Instead, I computed genre-specific median budgets (e.g., Action movies have higher medians than Dramas) and imputed missing entries with their respective genre's median cost.

---

## Category 2: SQL, Database Architecture & Star Schema

#### Q6: What is a Star Schema and why is it preferred over a 3NF normalized schema for analytics?
**Answer:** A Star Schema is a dimensional modeling pattern consisting of a central Fact table containing measurable numerical facts, surrounded by de-normalized Dimension tables containing descriptive attributes. It simplifies query syntax, reduces complex multi-table joins, and optimizes OLAP read aggregations.

#### Q7: Describe the Fact and Dimension tables in your database design.
**Answer:** The central table is `FACT_MOVIE_PERFORMANCE` storing budget, domestic, international, and worldwide revenues, profit, ROI, and rating. It connects to 6 dimensions: `DIM_MOVIE`, `DIM_DATE`, `DIM_GENRE`, `DIM_DIRECTOR`, `DIM_PRODUCTION_COMPANY`, and `DIM_COUNTRY`.

#### Q8: Why did you use surrogate integer keys (`movie_key`, `date_key`, etc.) instead of natural string keys?
**Answer:** Integer surrogate keys require less storage, improve join performance via compact B-tree indexes, and decouple the analytical database from source system key changes.

#### Q9: What is the significance of the 1,000 vote threshold for highest-rated movie queries?
**Answer:** Without a vote threshold, an obscure or student film with only 1 or 2 perfect "10.0" ratings would falsely appear at the top of the leaderboard above classics like *The Godfather* or *The Shawshank Redemption*. A minimum threshold ($\ge 1,000$ votes) ensures statistical significance.

#### Q10: How do SQLite and Oracle SQL differ in query limiting?
**Answer:** SQLite uses the `LIMIT n` clause at the end of the query, whereas modern Oracle SQL (19c/21c) uses the ANSI SQL standard `FETCH FIRST n ROWS ONLY` clause.

#### Q11: What is a database View and which views did you create?
**Answer:** A View is a virtual table defined by a stored SQL query. I created `VW_EXECUTIVE_SUMMARY`, `VW_GENRE_PERFORMANCE`, `VW_DIRECTOR_LEADERBOARD`, and `VW_TOP_RATED_MOVIES`.

---

## Category 3: Power BI, DAX & Business Intelligence

#### Q12: What is the difference between a Calculated Column and a DAX Measure in Power BI?
**Answer:** A Calculated Column is computed row-by-row during data refresh and stored in memory. A DAX Measure is dynamic, computed on the fly based on user filter context (slicers and selections), consuming minimal RAM and offering high responsiveness.

#### Q13: What does the DAX function `DIVIDE()` do differently from the forward slash `/` operator?
**Answer:** The `/` operator throws an error or returns infinity on division by zero. The `DIVIDE(numerator, denominator, [alternateResult])` function automatically intercepts zero or blank denominators and returns the safe alternate result (such as `BLANK()` or `0`).

#### Q14: How are relationships configured in your Power BI data model?
**Answer:** All 6 relationships are configured as **One-to-Many ($1:*$)** with single cross-filter direction flowing from the Dimension tables to `fact_movie_performance`.

#### Q15: What is Power Query M language?
**Answer:** M is the functional, case-sensitive mashup language used by Power Query to extract, transform, and load (ETL) data before loading it into the Power BI tabular engine.

---

## Category 4: Excel Modeling & OpenPyXL

#### Q16: How did you generate the Excel workbook without installing Microsoft Office?
**Answer:** I used the Python library `openpyxl`, which builds genuine OpenXML `.xlsx` files programmatically, configuring cell formatting, formulas, sheet tabs, and freeze panes directly in Python.

#### Q17: Which dynamic Excel formulas were included in `KPI_Summary`?
**Answer:** I utilized `=COUNTA(Cleaned_Data!A2:A1001)` for movie counts, `=SUM(Cleaned_Data!Q2:Q1001)` for worldwide box office, and `=AVERAGE(Cleaned_Data!L2:L1001)` for average ratings.

#### Q18: What is the advantage of enabling Freeze Panes on large data sheets?
**Answer:** Freeze panes lock the top header row in place, allowing users to scroll down through thousands of records while keeping column titles visible.

---

## Category 5: Streamlit Application & Interactivity

#### Q19: What is Streamlit and how does its execution model work?
**Answer:** Streamlit is an open-source Python framework for building interactive data applications. Every time a user interacts with a widget (slider, selectbox), Streamlit re-runs the Python script from top to bottom, updating the interface based on the latest state.

#### Q20: How do you prevent slow performance during frequent re-runs in Streamlit?
**Answer:** By utilizing `@st.cache_data`. This decorator caches the output of expensive data loading or transformation functions in memory, skipping re-computation when parameters remain unchanged.

#### Q21: What interactive drill-downs did you implement in the dashboard?
**Answer:** Four multi-level drill-downs:
1. Genre $\to$ Titles $\to$ Movie Details
2. Release Year $\to$ Monthly Breakdown $\to$ Top Titles
3. Director $\to$ Complete Filmography
4. Production Studio $\to$ Catalog Portfolio

---

## Category 6: Domain Findings & Financial Analytics

#### Q22: What is the formula for Simplified Profit?
**Answer:**
$$\text{Simplified Profit} = \text{Worldwide Revenue} - \text{Production Budget}$$

#### Q23: Why is Simplified Profit called "simplified"?
**Answer:** It accounts only for gross box-office revenue minus direct production budget. It excludes marketing and advertising costs (P&A), theater exhibitor splits (typically 45–50%), distributor fees, and regional taxes.

#### Q24: What is the mathematical definition of ROI Percentage?
**Answer:**
$$\text{ROI} (\%) = \left(\frac{\text{Worldwide Revenue} - \text{Budget}}{\text{Budget}}\right) \times 100$$

#### Q25: What is the Domestic vs International box-office split in modern cinema?
**Answer:** Historically, North American domestic revenue represented the majority of studio receipts. In modern cinema (post-2000), international markets account for over **58% to 65%** of total worldwide revenue for major blockbusters.

#### Q26: Which movie genres show the highest capital efficiency (ROI)?
**Answer:** Low-to-medium budget Horror and Animation films frequently yield the highest ROI percentages because they require modest production budgets (\$5M–\$20M) but can generate massive global theatrical box-office returns.

#### Q27: Does higher IMDb rating guarantee higher box-office revenue?
**Answer:** No. While there is a modest positive correlation, box-office performance is primarily dictated by IP franchise recognition, marketing budgets, PG-13 family accessibility, and theatrical release windows rather than critical ratings.

---

## Category 7: Data Quality & Software Testing

#### Q28: How many tests did your automated test harness execute, and what framework was used?
**Answer:** Exactly 18 automated tests were executed using `pytest 9.2.0`, achieving a 100% pass rate.

#### Q29: Name 5 data quality defects that were intentionally injected into the raw dataset.
**Answer:** Duplicate movie IDs, ratings outside 0–10, negative budgets, negative worldwide revenues, and revenue reconciliation mismatches.

#### Q30: What is cross-tool reconciliation and why is it critical?
**Answer:** Cross-tool reconciliation verifies that core business metrics (such as Total Revenue: \$2,359,172,746,707 and Movie Count: 10,250) yield identical results across Python, SQL, Excel, and Power BI, proving data integrity across the organization.

#### Q31: What happens if an empty DataFrame is passed into the cleaning pipeline?
**Answer:** The pipeline contains a zero-length guard clause that immediately returns an empty DataFrame and zeroed metrics without throwing index or median conversion errors.

#### Q32: What is the role of `data_source` in the dataset schema?
**Answer:** It acts as a provenance flag distinguishing verified historical benchmark movies (`Public Benchmark`) from algorithmically simulated records (`Synthetic`).

#### Q33: How did you ensure consistent currency representation?
**Answer:** All monetary fields (budget, domestic, international, worldwide revenue, profit) were normalized into US Dollars (USD).

#### Q34: What are the primary technical limitations of this project?
**Answer:** Lack of real-time streaming rights data (Netflix, Disney+), absence of inflation adjustment across historical decades, and simplification of theatrical profit margins.

#### Q35: If given another month, what future enhancements would you implement?
**Answer:** I would implement a machine learning predictive model (using XGBoost or Random Forest) to predict box-office gross prior to release, integrate TMDB Live API streaming, and implement automated inflation adjustment using historical CPI indices.
