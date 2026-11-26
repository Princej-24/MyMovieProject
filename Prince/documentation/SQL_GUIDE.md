# SQL Query Guide & Analytical Playbook

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Database:** SQLite (`database/sqlite/movie_analytics.db`) & Oracle Compatible  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  

---

## 1. Database Execution Instructions

### 1.1 Running Queries in SQLite (CLI or GUI)
Open SQLite command line or DB Browser for SQLite:
```powershell
sqlite3 database/sqlite/movie_analytics.db
```
To run any of the 11 analytical scripts:
```sql
.read database/sql/04_box_office_analysis.sql
.read database/sql/05_rating_analysis.sql
.read database/sql/10_views.sql
```

### 1.2 Running Queries in Oracle SQL*Plus / SQL Developer
1. Connect to your Oracle schema:
   ```sql
   CONNECT prince/password@localhost:1521/ORCLPDB1;
   ```
2. Execute the Oracle DDL & Views:
   ```sql
   @database/oracle/01_oracle_create_tables.sql;
   @database/oracle/03_oracle_views_and_queries.sql;
   ```

---

## 2. Core Analytical Queries & Query Explanations

### 2.1 Top 10 Highest-Grossing Movies of All Time
Identifies global box-office giants by joining the fact table with title, date, and genre dimensions.
```sql
SELECT 
    m.movie_title,
    d.release_year,
    g.genre_name,
    f.worldwide_revenue,
    f.profit
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
ORDER BY f.worldwide_revenue DESC
LIMIT 10;
```

### 2.2 Top 10 Highest-Rated Movies (Vote Threshold Enforced)
Applies a strict minimum vote count condition ($\ge 1,000$ votes) to eliminate small-sample bias.
```sql
SELECT 
    m.movie_title,
    d.release_year,
    g.genre_name,
    f.imdb_rating,
    f.vote_count
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
WHERE f.vote_count >= 1000
ORDER BY f.imdb_rating DESC, f.vote_count DESC
LIMIT 10;
```

### 2.3 Genre Profitability & Capital Efficiency
Computes aggregate box-office gross, median budgets, total simplified profit, and average return on investment per genre.
```sql
SELECT 
    g.genre_name,
    COUNT(f.fact_id) AS total_films,
    SUM(f.worldwide_revenue) AS total_revenue,
    SUM(f.profit) AS total_profit,
    ROUND(AVG(f.roi_percentage), 2) AS mean_roi,
    ROUND(AVG(f.imdb_rating), 2) AS mean_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
GROUP BY g.genre_name
ORDER BY total_revenue DESC;
```

### 2.4 Top Directors by Cumulative Worldwide Revenue
Aggregates director box-office power while filtering out uncredited or unknown records.
```sql
SELECT 
    dir.director_name,
    COUNT(f.fact_id) AS films_directed,
    SUM(f.worldwide_revenue) AS total_box_office,
    SUM(f.profit) AS total_profit,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_DIRECTOR dir ON f.director_key = dir.director_key
WHERE dir.director_name != 'Unknown Director'
GROUP BY dir.director_name
ORDER BY total_box_office DESC
LIMIT 10;
```

---

## 3. Pre-Built Analytical Views

Four high-performance views are installed:
1. `VW_EXECUTIVE_SUMMARY`: Global macro-level KPIs across all records.
2. `VW_GENRE_PERFORMANCE`: Comprehensive genre-by-genre revenue, budget, and rating aggregates.
3. `VW_DIRECTOR_LEADERBOARD`: Cumulative director metrics.
4. `VW_TOP_RATED_MOVIES`: Filtered top ratings with the $\ge 1,000$ vote threshold baked in.
