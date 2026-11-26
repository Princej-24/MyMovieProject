-- 01_create_tables.sql
-- Star Schema DDL for Cinema Intelligence Platform (SQLite & ANSI Standard)

DROP TABLE IF EXISTS FACT_MOVIE_PERFORMANCE;
DROP TABLE IF EXISTS DIM_MOVIE;
DROP TABLE IF EXISTS DIM_DATE;
DROP TABLE IF EXISTS DIM_GENRE;
DROP TABLE IF EXISTS DIM_DIRECTOR;
DROP TABLE IF EXISTS DIM_PRODUCTION_COMPANY;
DROP TABLE IF EXISTS DIM_COUNTRY;

-- Dimension: DIM_MOVIE
CREATE TABLE DIM_MOVIE (
    movie_key INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id VARCHAR(16) UNIQUE NOT NULL,
    movie_title VARCHAR(255) NOT NULL,
    runtime INTEGER NOT NULL,
    popularity REAL NOT NULL,
    movie_status VARCHAR(32) DEFAULT 'Released',
    data_source VARCHAR(32) DEFAULT 'Synthetic'
);

-- Dimension: DIM_DATE
CREATE TABLE DIM_DATE (
    date_key INTEGER PRIMARY KEY,
    full_date DATE NOT NULL,
    release_year INTEGER NOT NULL,
    release_month INTEGER NOT NULL,
    month_name VARCHAR(16) NOT NULL,
    decade VARCHAR(16) NOT NULL
);

-- Dimension: DIM_GENRE
CREATE TABLE DIM_GENRE (
    genre_key INTEGER PRIMARY KEY AUTOINCREMENT,
    genre_name VARCHAR(64) UNIQUE NOT NULL
);

-- Dimension: DIM_DIRECTOR
CREATE TABLE DIM_DIRECTOR (
    director_key INTEGER PRIMARY KEY AUTOINCREMENT,
    director_name VARCHAR(128) UNIQUE NOT NULL
);

-- Dimension: DIM_PRODUCTION_COMPANY
CREATE TABLE DIM_PRODUCTION_COMPANY (
    production_company_key INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name VARCHAR(128) UNIQUE NOT NULL
);

-- Dimension: DIM_COUNTRY
CREATE TABLE DIM_COUNTRY (
    country_key INTEGER PRIMARY KEY AUTOINCREMENT,
    country_name VARCHAR(64) UNIQUE NOT NULL,
    original_language VARCHAR(8) NOT NULL
);

-- Fact Table: FACT_MOVIE_PERFORMANCE
CREATE TABLE FACT_MOVIE_PERFORMANCE (
    fact_id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id VARCHAR(16) NOT NULL,
    movie_key INTEGER NOT NULL,
    date_key INTEGER NOT NULL,
    genre_key INTEGER NOT NULL,
    director_key INTEGER NOT NULL,
    production_company_key INTEGER NOT NULL,
    country_key INTEGER NOT NULL,
    budget BIGINT NOT NULL,
    domestic_revenue BIGINT NOT NULL,
    international_revenue BIGINT NOT NULL,
    worldwide_revenue BIGINT NOT NULL,
    profit BIGINT NOT NULL,
    roi_percentage REAL,
    imdb_rating REAL NOT NULL,
    vote_count BIGINT NOT NULL,
    FOREIGN KEY (movie_key) REFERENCES DIM_MOVIE(movie_key),
    FOREIGN KEY (date_key) REFERENCES DIM_DATE(date_key),
    FOREIGN KEY (genre_key) REFERENCES DIM_GENRE(genre_key),
    FOREIGN KEY (director_key) REFERENCES DIM_DIRECTOR(director_key),
    FOREIGN KEY (production_company_key) REFERENCES DIM_PRODUCTION_COMPANY(production_company_key),
    FOREIGN KEY (country_key) REFERENCES DIM_COUNTRY(country_key)
);

-- Index creation for high-performance aggregation
CREATE INDEX idx_fact_movie ON FACT_MOVIE_PERFORMANCE(movie_key);
CREATE INDEX idx_fact_date ON FACT_MOVIE_PERFORMANCE(date_key);
CREATE INDEX idx_fact_genre ON FACT_MOVIE_PERFORMANCE(genre_key);
CREATE INDEX idx_fact_director ON FACT_MOVIE_PERFORMANCE(director_key);
CREATE INDEX idx_fact_studio ON FACT_MOVIE_PERFORMANCE(production_company_key);
CREATE INDEX idx_fact_country ON FACT_MOVIE_PERFORMANCE(country_key);
CREATE INDEX idx_fact_rating ON FACT_MOVIE_PERFORMANCE(imdb_rating);
CREATE INDEX idx_fact_revenue ON FACT_MOVIE_PERFORMANCE(worldwide_revenue);
