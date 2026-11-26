# Microsoft Power BI Report Building Guide

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  
**Environment Status:** Power BI Desktop not installed in current Windows CLI environment. All data assets, M scripts, DAX formulas, and page construction blueprints are provided.

---

## 1. Data Model Architecture (Star Schema)

Import all CSV files located in `powerbi/datasets/`:
- `fact_movie_performance.csv`
- `dim_movie.csv`
- `dim_date.csv`
- `dim_genre.csv`
- `dim_director.csv`
- `dim_production_company.csv`
- `dim_country.csv`

### Relationship Configuration
In the **Model View**, establish the following 6 **One-to-Many ($1:*$)** single-direction relationships:
1. `dim_movie[movie_key]` $\to$ `fact_movie_performance[movie_key]`
2. `dim_date[date_key]` $\to$ `fact_movie_performance[date_key]`
3. `dim_genre[genre_key]` $\to$ `fact_movie_performance[genre_key]`
4. `dim_director[director_key]` $\to$ `fact_movie_performance[director_key]`
5. `dim_production_company[production_company_key]` $\to$ `fact_movie_performance[production_company_key]`
6. `dim_country[country_key]` $\to$ `fact_movie_performance[country_key]`

---

## 2. DAX Measures Ingestion

Create a dedicated measure table `_Measures` or add the formulas directly into `fact_movie_performance` using `powerbi/dax_measures.dax`:
- `[Total Movies]` = `COUNTROWS('fact_movie_performance')`
- `[Total Worldwide Revenue]` = `SUM('fact_movie_performance'[worldwide_revenue])`
- `[Total Domestic Revenue]` = `SUM('fact_movie_performance'[domestic_revenue])`
- `[Total International Revenue]` = `SUM('fact_movie_performance'[international_revenue])`
- `[Total Simplified Profit]` = `SUM('fact_movie_performance'[profit])`
- `[Average IMDb Rating]` = `AVERAGE('fact_movie_performance'[imdb_rating])`
- `[Average ROI Percentage]` = `AVERAGE('fact_movie_performance'[roi_percentage])`

---

## 3. Blueprint for the 5 Report Pages

### Page 1: Executive Summary
- **Top Ribbon:** 5 Card visuals showing `[Total Movies]`, `[Total Worldwide Revenue]`, `[Total Simplified Profit]`, `[Average IMDb Rating]`, and `[Average ROI Percentage]`.
- **Visual 1 (Area Chart):** `dim_date[release_year]` on X-axis, `[Total Worldwide Revenue]` on Y-axis.
- **Visual 2 (Donut Chart):** `dim_genre[genre_name]` in Legend, `[Total Worldwide Revenue]` in Values.
- **Visual 3 (Table):** Top 10 Movies by Worldwide Revenue (`dim_movie[movie_title]`, `dim_date[release_year]`, `[Total Worldwide Revenue]`, `[Total Simplified Profit]`).
- **Slicers:** Slicer on `dim_date[release_year]` (Between slider) and Slicer on `dim_country[country_name]`.

### Page 2: Box-Office Performance
- **Visual 1 (Horizontal Clustered Bar):** `dim_movie[movie_title]` on Y-axis (Filter Top 10 by `[Total Worldwide Revenue]`), `[Total Worldwide Revenue]` on X-axis.
- **Visual 2 (Stacked Bar Chart):** `dim_date[release_year]` on X-axis, `[Total Domestic Revenue]` and `[Total International Revenue]` in Y-axis.
- **Visual 3 (Matrix Visual):** Rows: `dim_country[country_name]`, Values: `[Total Domestic Revenue]`, `[Total International Revenue]`, `[Total Worldwide Revenue]`.

### Page 3: Movie Ratings
- **Visual 1 (Histogram / Column Chart):** Group `fact_movie_performance[imdb_rating]` into bins (0.5 increments), Count of movies.
- **Visual 2 (Bar Chart):** Average Rating by `dim_genre[genre_name]`.
- **Visual 3 (Scatter Chart):** X-axis: `[Average IMDb Rating]`, Y-axis: `[Total Worldwide Revenue]`, Bubble Size: `[Total Budget]`, Details: `dim_movie[movie_title]`.
- **Visual 4 (Table Visual):** Highest-Rated Movies (Filtered `fact_movie_performance[vote_count] >= 1000`).

### Page 4: Budget & ROI
- **Visual 1 (Scatter Chart):** `fact_movie_performance[budget]` vs `fact_movie_performance[worldwide_revenue]`, with trend line.
- **Visual 2 (Bar Chart):** Average ROI by `dim_genre[genre_name]`.
- **Visual 3 (Table Visual):** Top 10 Highest ROI Movies (`dim_movie[movie_title]`, `[Total Budget]`, `[Total Worldwide Revenue]`, `[Average ROI Percentage]`).

### Page 5: Genre & Director Analysis
- **Visual 1 (Treemap):** Category: `dim_genre[genre_name]`, Values: `[Total Worldwide Revenue]`.
- **Visual 2 (Horizontal Bar Chart):** Top 10 Directors by Cumulative Box-Office Revenue (`dim_director[director_name]`).
- **Visual 3 (Clustered Column Chart):** Average IMDb Rating vs Box-Office Gross for Top Directors.
- **Drill-Through Target:** Configured on `dim_director[director_name]` to view filmography details.
