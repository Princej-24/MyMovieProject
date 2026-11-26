# CINEMA INTELLIGENCE: Data Dictionary & Schema Specification

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  
**Environment:** Python 3.15.1, SQLite 3.53.4, Power BI, Excel  

---

## 1. Dataset Overview

The project utilizes three distinct datasets to ensure rigorous analytical modeling, automated cleaning verification, and cross-tool metric integrity:

1. **`data/raw/public_movies.csv`**: 50 benchmark motion pictures (1972–2025) with verified real-world box-office receipts, IMDb ratings, production budgets, and official studio attributions.
2. **`data/synthetic/synthetic_movies_10000.csv`**: 10,200 synthetic movie records generated using a fixed random seed (`42`) following realistic domain distributions (lognormal budgets, correlated revenues, realistic IMDb rating spreads).
3. **`data/raw/raw_movies_with_errors.csv`**: Corrupted benchmark and synthetic records with 14 controlled data quality issues to test and demonstrate the automated cleaning pipeline.
4. **`data/processed/cleaned_movies.csv`** & **`data/processed/movie_analytics.csv`**: Production-grade reconciled dataset (10,250 records) serving as the single source of truth across Python, SQL, Streamlit, Power BI, and Excel.

---

## 2. Field Specifications

| Column Name | Data Type (Python / SQL) | Nullable? | Description | Example Value | Validation Rules |
|---|---|---|---|---|---|
| `movie_id` | `VARCHAR(16)` / `str` | NO | Unique alphanumeric identifier for each film record | `PUB-001`, `SYN-000142` | Primary Key, must be unique |
| `movie_title` | `VARCHAR(255)` / `str` | NO | Official release title of the motion picture | `Avatar`, `The Matrix` | Non-empty string |
| `release_date` | `DATE` / `str` (ISO-8601) | NO | Theatrical premiere date (`YYYY-MM-DD`) | `2009-12-18` | Valid calendar date between 1970-01-01 and 2026-12-31 |
| `release_year` | `INTEGER` / `int64` | NO | Calendar year of theatrical premiere | `2009` | Reconciled with `release_date` year component |
| `release_month` | `INTEGER` / `int64` | NO | Calendar month of premiere (1–12) | `12` | Value must be between 1 and 12 |
| `genre` | `VARCHAR(64)` / `str` | NO | Primary cinematographic genre classification | `Action`, `Sci-Fi`, `Drama` | Standardized title case, 16 core categories |
| `original_language` | `VARCHAR(8)` / `str` | NO | ISO 639-1 two-letter language code | `en`, `ko`, `ja`, `fr` | Lowercase 2-letter standard code |
| `country` | `VARCHAR(64)` / `str` | NO | Primary country of origin / production base | `United States`, `South Korea` | Standardized sovereign country naming |
| `director` | `VARCHAR(128)` / `str` | NO | Primary credited film director | `Christopher Nolan`, `Bong Joon-ho` | Defaults to `"Unknown Director"` if missing |
| `production_company` | `VARCHAR(128)` / `str` | NO | Primary studio or production house | `Warner Bros. Pictures`, `A24` | Defaults to `"Independent / Unknown"` if missing |
| `runtime` | `INTEGER` / `int64` | NO | Total theatrical running duration in minutes | `148` | Positive integer, typically between 60 and 240 |
| `imdb_rating` | `FLOAT` / `float64` | NO | Weighted public user rating (0.0 to 10.0 scale) | `8.8` | Bounded strictly in range $[0.0, 10.0]$ |
| `vote_count` | `INTEGER` / `int64` | NO | Total user ratings submitted on IMDb platform | `2550000` | Non-negative integer. Threshold $\ge 1,000$ for top rankings |
| `budget` | `BIGINT` / `int64` | NO | Estimated production budget in USD | `160000000` | Non-negative currency integer |
| `domestic_revenue` | `BIGINT` / `int64` | NO | North American domestic box-office gross in USD | `292576195` | Non-negative currency integer |
| `international_revenue`| `BIGINT` / `int64` | NO | Box-office gross outside North America in USD | `544265837` | Non-negative currency integer |
| `worldwide_revenue` | `BIGINT` / `int64` | NO | Combined global gross box-office receipts in USD | `836842032` | Must equal `domestic_revenue + international_revenue` |
| `currency` | `VARCHAR(4)` / `str` | NO | Normalized currency code | `USD` | Fixed standard value |
| `profit` | `BIGINT` / `int64` | NO | Simplified theatrical gross profit in USD | `676842032` | Calculated: $\text{Worldwide Revenue} - \text{Budget}$ |
| `roi_percentage` | `FLOAT` / `float64` | NO | Percentage return on production investment | `423.03` | Calculated: $((\text{Worldwide Revenue} - \text{Budget}) / \text{Budget}) \times 100$ |
| `popularity` | `FLOAT` / `float64` | NO | Scaled composite audience interest score (0–100) | `96.5` | Bounded floating point score |
| `movie_status` | `VARCHAR(32)` / `str` | NO | Release status of the feature | `Released` | Status indicator |
| `data_source` | `VARCHAR(32)` / `str` | NO | Provenance identifier (`Public Benchmark` or `Synthetic`)| `Public Benchmark` | Distinguishes real verified from synthetic data |

---

## 3. Financial Assumptions & Mathematical Definitions

1. **Simplified Profit Calculation:**
   $$\text{Profit} = \text{Worldwide Revenue} - \text{Budget}$$
   *Academic Disclaimer:* The simplified profit formula reflects gross theatrical revenue less direct production budget. It does not account for print & advertising (P&A) overheads, exhibitor theatrical splits (typically 45–50%), regional licensing fees, ancillary streaming rights, or corporate tax distributions.

2. **Safe ROI (Return On Investment) Formulation:**
   $$\text{ROI} (\%) = \begin{cases} \left(\frac{\text{Worldwide Revenue} - \text{Budget}}{\text{Budget}}\right) \times 100 & \text{if } \text{Budget} > 0 \\ \text{NULL / NaN} & \text{if } \text{Budget} \le 0 \text{ or Missing} \end{cases}$$
   *Zero Division Defense:* Any record with budget equal to zero, negative, or null is protected from division-by-zero errors.

3. **Reconciliation Law:**
   $$\text{Worldwide Revenue} = \text{Domestic Revenue} + \text{International Revenue}$$
   Where domestic or international components deviate from the reported worldwide total, the cleaning pipeline recalibrates the values using verified domestic shares.

4. **Minimum Vote Threshold for Rating Leadership:**
   - Any query or chart displaying "Top Rated Movies" enforces a filter of:
     $$\text{Vote Count} \ge 1,000$$
   - This prevents niche or sample films with single isolated 10.0 ratings from distorting ranking analytics.
