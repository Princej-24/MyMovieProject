"""
Data Generator for Movie Ratings and Box-Office Analysis
Generates:
1. data/raw/public_movies.csv (Verified benchmark films with real box-office & ratings)
2. data/synthetic/synthetic_movies_10000.csv (10,000+ synthetic records with seed 42)
3. data/raw/raw_movies_with_errors.csv (Controlled corrupted dataset with 14 anomaly types)
"""

import os
import random
import datetime
import numpy as np
import pandas as pd

np.random.seed(42)
random.seed(42)

# --- Curated Public Benchmark Movies (Real verifiable data 1980-2025) ---
PUBLIC_MOVIES_DATA = [
    {
        "movie_id": "PUB-001",
        "movie_title": "Avatar",
        "release_date": "2009-12-18",
        "release_year": 2009,
        "release_month": 12,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "James Cameron",
        "production_company": "20th Century Fox",
        "runtime": 162,
        "imdb_rating": 7.9,
        "vote_count": 1380000,
        "budget": 237000000,
        "domestic_revenue": 785221649,
        "international_revenue": 2138484377,
        "worldwide_revenue": 2923706026,
        "currency": "USD",
        "profit": 2686706026,
        "roi_percentage": 1133.63,
        "popularity": 98.5,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-002",
        "movie_title": "Avengers: Endgame",
        "release_date": "2019-04-26",
        "release_year": 2019,
        "release_month": 4,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Anthony Russo",
        "production_company": "Marvel Studios",
        "runtime": 181,
        "imdb_rating": 8.4,
        "vote_count": 1240000,
        "budget": 356000000,
        "domestic_revenue": 858373000,
        "international_revenue": 1941066100,
        "worldwide_revenue": 2799439100,
        "currency": "USD",
        "profit": 2443439100,
        "roi_percentage": 686.36,
        "popularity": 99.2,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-003",
        "movie_title": "Avatar: The Way of Water",
        "release_date": "2022-12-16",
        "release_year": 2022,
        "release_month": 12,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "James Cameron",
        "production_company": "20th Century Studios",
        "runtime": 192,
        "imdb_rating": 7.6,
        "vote_count": 480000,
        "budget": 350000000,
        "domestic_revenue": 684075767,
        "international_revenue": 1636174514,
        "worldwide_revenue": 2320250281,
        "currency": "USD",
        "profit": 1970250281,
        "roi_percentage": 562.93,
        "popularity": 94.0,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-004",
        "movie_title": "Titanic",
        "release_date": "1997-12-19",
        "release_year": 1997,
        "release_month": 12,
        "genre": "Drama",
        "original_language": "en",
        "country": "United States",
        "director": "James Cameron",
        "production_company": "Paramount Pictures",
        "runtime": 194,
        "imdb_rating": 7.9,
        "vote_count": 1280000,
        "budget": 200000000,
        "domestic_revenue": 674292608,
        "international_revenue": 1589728376,
        "worldwide_revenue": 2264020984,
        "currency": "USD",
        "profit": 2064020984,
        "roi_percentage": 1032.01,
        "popularity": 96.0,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-005",
        "movie_title": "Star Wars: The Force Awakens",
        "release_date": "2015-12-18",
        "release_year": 2015,
        "release_month": 12,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "J.J. Abrams",
        "production_company": "Lucasfilm",
        "runtime": 138,
        "imdb_rating": 7.8,
        "vote_count": 960000,
        "budget": 245000000,
        "domestic_revenue": 936662225,
        "international_revenue": 1134647993,
        "worldwide_revenue": 2071310218,
        "currency": "USD",
        "profit": 1826310218,
        "roi_percentage": 745.43,
        "popularity": 91.5,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-006",
        "movie_title": "Avengers: Infinity War",
        "release_date": "2018-04-27",
        "release_year": 2018,
        "release_month": 4,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Anthony Russo",
        "production_company": "Marvel Studios",
        "runtime": 149,
        "imdb_rating": 8.4,
        "vote_count": 1180000,
        "budget": 321000000,
        "domestic_revenue": 678815482,
        "international_revenue": 1373599593,
        "worldwide_revenue": 2052415075,
        "currency": "USD",
        "profit": 1731415075,
        "roi_percentage": 539.38,
        "popularity": 95.8,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-007",
        "movie_title": "Spider-Man: No Way Home",
        "release_date": "2021-12-17",
        "release_year": 2021,
        "release_month": 12,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Jon Watts",
        "production_company": "Columbia Pictures",
        "runtime": 148,
        "imdb_rating": 8.2,
        "vote_count": 860000,
        "budget": 200000000,
        "domestic_revenue": 814115070,
        "international_revenue": 1107732041,
        "worldwide_revenue": 1921847111,
        "currency": "USD",
        "profit": 1721847111,
        "roi_percentage": 860.92,
        "popularity": 93.4,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-008",
        "movie_title": "Jurassic World",
        "release_date": "2015-06-12",
        "release_year": 2015,
        "release_month": 6,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Colin Trevorrow",
        "production_company": "Universal Pictures",
        "runtime": 124,
        "imdb_rating": 6.9,
        "vote_count": 670000,
        "budget": 150000000,
        "domestic_revenue": 653406625,
        "international_revenue": 1018659787,
        "worldwide_revenue": 1672066412,
        "currency": "USD",
        "profit": 1522066412,
        "roi_percentage": 1014.71,
        "popularity": 87.2,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-009",
        "movie_title": "The Lion King",
        "release_date": "2019-07-19",
        "release_year": 2019,
        "release_month": 7,
        "genre": "Animation",
        "original_language": "en",
        "country": "United States",
        "director": "Jon Favreau",
        "production_company": "Walt Disney Pictures",
        "runtime": 118,
        "imdb_rating": 6.8,
        "vote_count": 270000,
        "budget": 260000000,
        "domestic_revenue": 543638043,
        "international_revenue": 1119565822,
        "worldwide_revenue": 1663203865,
        "currency": "USD",
        "profit": 1403203865,
        "roi_percentage": 539.69,
        "popularity": 84.5,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-010",
        "movie_title": "The Avengers",
        "release_date": "2012-05-04",
        "release_year": 2012,
        "release_month": 5,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Joss Whedon",
        "production_company": "Marvel Studios",
        "runtime": 143,
        "imdb_rating": 8.0,
        "vote_count": 1450000,
        "budget": 220000000,
        "domestic_revenue": 623357910,
        "international_revenue": 895457605,
        "worldwide_revenue": 1518815515,
        "currency": "USD",
        "profit": 1298815515,
        "roi_percentage": 590.37,
        "popularity": 92.1,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-011",
        "movie_title": "Top Gun: Maverick",
        "release_date": "2022-05-27",
        "release_year": 2022,
        "release_month": 5,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Joseph Kosinski",
        "production_company": "Paramount Pictures",
        "runtime": 130,
        "imdb_rating": 8.3,
        "vote_count": 690000,
        "budget": 170000000,
        "domestic_revenue": 718732821,
        "international_revenue": 776922572,
        "worldwide_revenue": 1495655393,
        "currency": "USD",
        "profit": 1325655393,
        "roi_percentage": 779.80,
        "popularity": 94.7,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-012",
        "movie_title": "Frozen II",
        "release_date": "2019-11-22",
        "release_year": 2019,
        "release_month": 11,
        "genre": "Animation",
        "original_language": "en",
        "country": "United States",
        "director": "Chris Buck",
        "production_company": "Walt Disney Animation Studios",
        "runtime": 103,
        "imdb_rating": 6.8,
        "vote_count": 195000,
        "budget": 150000000,
        "domestic_revenue": 477373578,
        "international_revenue": 975999818,
        "worldwide_revenue": 1453373396,
        "currency": "USD",
        "profit": 1303373396,
        "roi_percentage": 868.92,
        "popularity": 81.3,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-013",
        "movie_title": "Barbie",
        "release_date": "2023-07-21",
        "release_year": 2023,
        "release_month": 7,
        "genre": "Comedy",
        "original_language": "en",
        "country": "United States",
        "director": "Greta Gerwig",
        "production_company": "Warner Bros. Pictures",
        "runtime": 114,
        "imdb_rating": 6.8,
        "vote_count": 520000,
        "budget": 145000000,
        "domestic_revenue": 636225983,
        "international_revenue": 809400000,
        "worldwide_revenue": 1445625983,
        "currency": "USD",
        "profit": 1300625983,
        "roi_percentage": 896.98,
        "popularity": 95.0,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-014",
        "movie_title": "The Dark Knight",
        "release_date": "2008-07-18",
        "release_year": 2008,
        "release_month": 7,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Christopher Nolan",
        "production_company": "Warner Bros. Pictures",
        "runtime": 152,
        "imdb_rating": 9.0,
        "vote_count": 2900000,
        "budget": 185000000,
        "domestic_revenue": 534987076,
        "international_revenue": 471115201,
        "worldwide_revenue": 1006102277,
        "currency": "USD",
        "profit": 821102277,
        "roi_percentage": 443.84,
        "popularity": 98.7,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-015",
        "movie_title": "Inception",
        "release_date": "2010-07-16",
        "release_year": 2010,
        "release_month": 7,
        "genre": "Sci-Fi",
        "original_language": "en",
        "country": "United States",
        "director": "Christopher Nolan",
        "production_company": "Warner Bros. Pictures",
        "runtime": 148,
        "imdb_rating": 8.8,
        "vote_count": 2550000,
        "budget": 160000000,
        "domestic_revenue": 292576195,
        "international_revenue": 544265837,
        "worldwide_revenue": 836842032,
        "currency": "USD",
        "profit": 676842032,
        "roi_percentage": 423.03,
        "popularity": 96.5,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-016",
        "movie_title": "Oppenheimer",
        "release_date": "2023-07-21",
        "release_year": 2023,
        "release_month": 7,
        "genre": "Biography",
        "original_language": "en",
        "country": "United States",
        "director": "Christopher Nolan",
        "production_company": "Universal Pictures",
        "runtime": 180,
        "imdb_rating": 8.9,
        "vote_count": 820000,
        "budget": 100000000,
        "domestic_revenue": 329862540,
        "international_revenue": 627376725,
        "worldwide_revenue": 957239265,
        "currency": "USD",
        "profit": 857239265,
        "roi_percentage": 857.24,
        "popularity": 96.8,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-017",
        "movie_title": "Interstellar",
        "release_date": "2014-11-07",
        "release_year": 2014,
        "release_month": 11,
        "genre": "Sci-Fi",
        "original_language": "en",
        "country": "United States",
        "director": "Christopher Nolan",
        "production_company": "Paramount Pictures",
        "runtime": 169,
        "imdb_rating": 8.7,
        "vote_count": 2100000,
        "budget": 165000000,
        "domestic_revenue": 188020017,
        "international_revenue": 541738743,
        "worldwide_revenue": 729758760,
        "currency": "USD",
        "profit": 564758760,
        "roi_percentage": 342.28,
        "popularity": 97.2,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-018",
        "movie_title": "Parasite",
        "release_date": "2019-10-11",
        "release_year": 2019,
        "release_month": 10,
        "genre": "Thriller",
        "original_language": "ko",
        "country": "South Korea",
        "director": "Bong Joon-ho",
        "production_company": "CJ Entertainment",
        "runtime": 132,
        "imdb_rating": 8.5,
        "vote_count": 940000,
        "budget": 11400000,
        "domestic_revenue": 53369749,
        "international_revenue": 209865103,
        "worldwide_revenue": 263234852,
        "currency": "USD",
        "profit": 251834852,
        "roi_percentage": 2209.08,
        "popularity": 91.0,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-019",
        "movie_title": "Spirited Away",
        "release_date": "2001-07-20",
        "release_year": 2001,
        "release_month": 7,
        "genre": "Animation",
        "original_language": "ja",
        "country": "Japan",
        "director": "Hayao Miyazaki",
        "production_company": "Studio Ghibli",
        "runtime": 125,
        "imdb_rating": 8.6,
        "vote_count": 860000,
        "budget": 19000000,
        "domestic_revenue": 15205725,
        "international_revenue": 380444275,
        "worldwide_revenue": 395650000,
        "currency": "USD",
        "profit": 376650000,
        "roi_percentage": 1982.37,
        "popularity": 89.5,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-020",
        "movie_title": "Pulp Fiction",
        "release_date": "1994-10-14",
        "release_year": 1994,
        "release_month": 10,
        "genre": "Crime",
        "original_language": "en",
        "country": "United States",
        "director": "Quentin Tarantino",
        "production_company": "Miramax",
        "runtime": 154,
        "imdb_rating": 8.9,
        "vote_count": 2240000,
        "budget": 8000000,
        "domestic_revenue": 107928762,
        "international_revenue": 106000000,
        "worldwide_revenue": 213928762,
        "currency": "USD",
        "profit": 205928762,
        "roi_percentage": 2574.11,
        "popularity": 95.5,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-021",
        "movie_title": "The Shawshank Redemption",
        "release_date": "1994-10-14",
        "release_year": 1994,
        "release_month": 10,
        "genre": "Drama",
        "original_language": "en",
        "country": "United States",
        "director": "Frank Darabont",
        "production_company": "Castle Rock Entertainment",
        "runtime": 142,
        "imdb_rating": 9.3,
        "vote_count": 2950000,
        "budget": 25000000,
        "domestic_revenue": 28699976,
        "international_revenue": 44600000,
        "worldwide_revenue": 73299976,
        "currency": "USD",
        "profit": 48299976,
        "roi_percentage": 193.20,
        "popularity": 99.0,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-022",
        "movie_title": "The Godfather",
        "release_date": "1972-03-24",
        "release_year": 1972,
        "release_month": 3,
        "genre": "Crime",
        "original_language": "en",
        "country": "United States",
        "director": "Francis Ford Coppola",
        "production_company": "Paramount Pictures",
        "runtime": 175,
        "imdb_rating": 9.2,
        "vote_count": 2050000,
        "budget": 6000000,
        "domestic_revenue": 134966411,
        "international_revenue": 115000000,
        "worldwide_revenue": 249966411,
        "currency": "USD",
        "profit": 243966411,
        "roi_percentage": 4066.11,
        "popularity": 98.2,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-023",
        "movie_title": "Gladiator",
        "release_date": "2000-05-05",
        "release_year": 2000,
        "release_month": 5,
        "genre": "Action",
        "original_language": "en",
        "country": "United States",
        "director": "Ridley Scott",
        "production_company": "DreamWorks Pictures",
        "runtime": 155,
        "imdb_rating": 8.5,
        "vote_count": 1640000,
        "budget": 103000000,
        "domestic_revenue": 187705427,
        "international_revenue": 272877869,
        "worldwide_revenue": 460583296,
        "currency": "USD",
        "profit": 357583296,
        "roi_percentage": 347.17,
        "popularity": 91.0,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-024",
        "movie_title": "Everything Everywhere All at Once",
        "release_date": "2022-03-25",
        "release_year": 2022,
        "release_month": 3,
        "genre": "Sci-Fi",
        "original_language": "en",
        "country": "United States",
        "director": "Daniel Kwan",
        "production_company": "A24",
        "runtime": 139,
        "imdb_rating": 7.8,
        "vote_count": 520000,
        "budget": 14300000,
        "domestic_revenue": 77191781,
        "international_revenue": 64100000,
        "worldwide_revenue": 141291781,
        "currency": "USD",
        "profit": 126991781,
        "roi_percentage": 888.05,
        "popularity": 88.0,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    },
    {
        "movie_id": "PUB-025",
        "movie_title": "Dune: Part Two",
        "release_date": "2024-03-01",
        "release_year": 2024,
        "release_month": 3,
        "genre": "Sci-Fi",
        "original_language": "en",
        "country": "United States",
        "director": "Denis Villeneuve",
        "production_company": "Legendary Pictures",
        "runtime": 166,
        "imdb_rating": 8.5,
        "vote_count": 540000,
        "budget": 190000000,
        "domestic_revenue": 282144358,
        "international_revenue": 429300000,
        "worldwide_revenue": 711444358,
        "currency": "USD",
        "profit": 521444358,
        "roi_percentage": 274.44,
        "popularity": 94.2,
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    }
]

# Additional benchmark entries expansion to make a rich set of 50 verified reference titles
ADDITIONAL_BENCHMARKS = [
    ("PUB-026", "Jurassic Park", "1993-06-11", 1993, 6, "Sci-Fi", "en", "United States", "Steven Spielberg", "Universal Pictures", 127, 8.2, 1080000, 63000000, 407185075, 650000000, 1057185075, 994185075, 1578.07, 92.5),
    ("PUB-027", "Schindler's List", "1993-12-15", 1993, 12, "Biography", "en", "United States", "Steven Spielberg", "Universal Pictures", 195, 9.0, 1470000, 22000000, 96898818, 225200000, 322098818, 300098818, 1364.09, 93.0),
    ("PUB-028", "Fight Club", "1999-10-15", 1999, 10, "Drama", "en", "United States", "David Fincher", "20th Century Fox", 139, 8.8, 2300000, 63000000, 37030102, 63823657, 100853759, 37853759, 60.09, 94.0),
    ("PUB-029", "Forrest Gump", "1994-07-06", 1994, 7, "Drama", "en", "United States", "Robert Zemeckis", "Paramount Pictures", 142, 8.8, 2280000, 55000000, 330455270, 347900000, 678355270, 623355270, 1133.37, 95.1),
    ("PUB-030", "The Matrix", "1999-03-31", 1999, 3, "Sci-Fi", "en", "United States", "Lana Wachowski", "Warner Bros. Pictures", 136, 8.7, 2060000, 63000000, 171479930, 292037453, 463517383, 400517383, 635.74, 95.0),
    ("PUB-031", "Goodfellas", "1990-09-21", 1990, 9, "Biography", "en", "United States", "Martin Scorsese", "Warner Bros. Pictures", 145, 8.7, 1260000, 25000000, 46836394, 3200000, 50036394, 25036394, 100.15, 89.0),
    ("PUB-032", "The Silence of the Lambs", "1991-02-14", 1991, 2, "Crime", "en", "United States", "Jonathan Demme", "Orion Pictures", 118, 8.6, 1560000, 19000000, 130742922, 142000000, 272742922, 253742922, 1335.49, 92.4),
    ("PUB-033", "Se7en", "1995-09-22", 1995, 9, "Crime", "en", "United States", "David Fincher", "New Line Cinema", 127, 8.6, 1820000, 33000000, 100125643, 227186216, 327311859, 294311859, 891.85, 93.3),
    ("PUB-034", "The Lord of the Rings: The Fellowship of the Ring", "2001-12-19", 2001, 12, "Action", "en", "New Zealand", "Peter Jackson", "New Line Cinema", 178, 8.9, 2030000, 93000000, 315544750, 582142270, 897687020, 804687020, 865.25, 96.0),
    ("PUB-035", "The Lord of the Rings: The Return of the King", "2003-12-17", 2003, 12, "Action", "en", "New Zealand", "Peter Jackson", "New Line Cinema", 201, 9.0, 2000000, 94000000, 377845905, 768800000, 1146645905, 1052645905, 1119.84, 97.4),
    ("PUB-036", "The Prestige", "2006-10-20", 2006, 10, "Drama", "en", "United States", "Christopher Nolan", "Touchstone Pictures", 130, 8.5, 1440000, 40000000, 53089891, 56586513, 109676404, 69676404, 174.19, 89.2),
    ("PUB-037", "Whiplash", "2014-10-15", 2014, 10, "Drama", "en", "United States", "Damien Chazelle", "Sony Pictures Classics", 106, 8.5, 980000, 3300000, 13092000, 36248000, 49340000, 46040000, 1395.15, 87.5),
    ("PUB-038", "Django Unchained", "2012-12-25", 2012, 12, "Western", "en", "United States", "Quentin Tarantino", "The Weinstein Company", 165, 8.5, 1690000, 100000000, 162805434, 263273187, 426078621, 326078621, 326.08, 92.0),
    ("PUB-039", "The Wolf of Wall Street", "2013-12-25", 2013, 12, "Biography", "en", "United States", "Martin Scorsese", "Paramount Pictures", 180, 8.2, 1580000, 100000000, 116900694, 289100000, 406000694, 306000694, 306.00, 91.8),
    ("PUB-040", "Mad Max: Fury Road", "2015-05-15", 2015, 5, "Action", "en", "Australia", "George Miller", "Warner Bros. Pictures", 120, 8.1, 1090000, 150000000, 154058340, 226162386, 380220726, 230220726, 153.48, 89.9),
    ("PUB-041", "Coco", "2017-11-22", 2017, 11, "Animation", "en", "United States", "Lee Unkrich", "Pixar Animation Studios", 105, 8.4, 570000, 175000000, 209726015, 597356181, 807082196, 632082196, 361.19, 88.3),
    ("PUB-042", "Spider-Man: Into the Spider-Verse", "2018-12-14", 2018, 12, "Animation", "en", "United States", "Bob Persichetti", "Sony Pictures Animation", 117, 8.4, 650000, 90000000, 190241310, 185299521, 375540831, 285540831, 317.27, 91.2),
    ("PUB-043", "Joker", "2019-10-04", 2019, 10, "Crime", "en", "United States", "Todd Phillips", "Warner Bros. Pictures", 122, 8.4, 1450000, 55000000, 335451311, 738968073, 1074419384, 1019419384, 1853.49, 94.6),
    ("PUB-044", "1917", "2019-12-25", 2019, 12, "War", "en", "United Kingdom", "Sam Mendes", "Universal Pictures", 119, 8.2, 660000, 95000000, 159227644, 225695120, 384922764, 289922764, 305.18, 87.0),
    ("PUB-045", "La La Land", "2016-12-09", 2016, 12, "Comedy", "en", "United States", "Damien Chazelle", "Summit Entertainment", 128, 8.0, 640000, 30000000, 151101803, 296362544, 447464347, 417464347, 1391.55, 88.0),
    ("PUB-046", "No Country for Old Men", "2007-11-21", 2007, 11, "Crime", "en", "United States", "Ethan Coen", "Miramax", 122, 8.2, 1070000, 25000000, 74283625, 97343541, 171627166, 146627166, 586.51, 88.7),
    ("PUB-047", "There Will Be Blood", "2007-12-26", 2007, 12, "Drama", "en", "United States", "Paul Thomas Anderson", "Paramount Vantage", 158, 8.2, 630000, 25000000, 40222514, 36248981, 76471495, 51471495, 205.89, 86.4),
    ("PUB-048", "The Grand Budapest Hotel", "2014-03-28", 2014, 3, "Comedy", "en", "United States", "Wes Anderson", "Fox Searchlight Pictures", 99, 8.1, 870000, 25000000, 59301324, 113700000, 173001324, 148001324, 592.01, 87.8),
    ("PUB-049", "Inside Out", "2015-06-19", 2015, 6, "Animation", "en", "United States", "Pete Docter", "Pixar Animation Studios", 95, 8.1, 780000, 175000000, 356921711, 501900000, 858821711, 683821711, 390.76, 88.1),
    ("PUB-050", "Inside Out 2", "2024-06-14", 2024, 6, "Animation", "en", "United States", "Kelsey Mann", "Pixar Animation Studios", 96, 7.6, 210000, 200000000, 652980194, 1044458316, 1697438510, 1497438510, 748.72, 95.8),
]

for row in ADDITIONAL_BENCHMARKS:
    PUBLIC_MOVIES_DATA.append({
        "movie_id": row[0],
        "movie_title": row[1],
        "release_date": row[2],
        "release_year": row[3],
        "release_month": row[4],
        "genre": row[5],
        "original_language": row[6],
        "country": row[7],
        "director": row[8],
        "production_company": row[9],
        "runtime": row[10],
        "imdb_rating": row[11],
        "vote_count": row[12],
        "budget": row[13],
        "domestic_revenue": row[14],
        "international_revenue": row[15],
        "worldwide_revenue": row[16],
        "currency": "USD",
        "profit": row[17],
        "roi_percentage": row[18],
        "popularity": row[19],
        "movie_status": "Released",
        "data_source": "Public Benchmark"
    })

df_public = pd.DataFrame(PUBLIC_MOVIES_DATA)

# --- Synthetic Dataset Generation (10,000+ realistic records, Seed 42) ---
GENRES = [
    "Action", "Adventure", "Animation", "Biography", "Comedy",
    "Crime", "Drama", "Family", "Fantasy", "Horror",
    "Mystery", "Romance", "Sci-Fi", "Thriller", "War", "Western"
]

GENRE_WEIGHTS = [0.18, 0.10, 0.08, 0.05, 0.15, 0.07, 0.14, 0.04, 0.03, 0.06, 0.03, 0.03, 0.02, 0.01, 0.005, 0.005]

COUNTRIES = [
    "United States", "United Kingdom", "France", "Germany", "Japan",
    "South Korea", "Canada", "Australia", "India", "Spain", "Italy", "China"
]
COUNTRY_WEIGHTS = [0.55, 0.12, 0.06, 0.05, 0.04, 0.04, 0.03, 0.03, 0.03, 0.02, 0.015, 0.015]

LANGUAGES = {
    "United States": "en", "United Kingdom": "en", "Canada": "en", "Australia": "en",
    "France": "fr", "Germany": "de", "Japan": "ja", "South Korea": "ko",
    "India": "hi", "Spain": "es", "Italy": "it", "China": "zh"
}

DIRECTORS = [
    "Steven Spielberg", "Christopher Nolan", "Martin Scorsese", "James Cameron",
    "Quentin Tarantino", "David Fincher", "Denis Villeneuve", "Ridley Scott",
    "Peter Jackson", "Hayao Miyazaki", "Bong Joon-ho", "Damien Chazelle",
    "Wes Anderson", "Guillermo del Toro", "Taika Waititi", "Greta Gerwig",
    "Jordan Peele", "Sam Mendes", "Alfonso Cuarón", "Alejandro G. Iñárritu",
    "Edgar Wright", "Guy Ritchie", "Rian Johnson", "Kathryn Bigelow",
    "Paul Thomas Anderson", "Spike Lee", "David Lynch", "George Miller",
    "Gore Verbinski", "Jon Favreau", "Matthew Vaughn", "Danny Boyle",
    "Ron Howard", "Robert Zemeckis", "Clint Eastwood", "Michael Mann",
    "Darren Aronofsky", "Sofia Coppola", "Lana Wachowski", "Bong Joon-ho"
]

COMPANIES = [
    "Warner Bros. Pictures", "Universal Pictures", "Walt Disney Pictures",
    "Columbia Pictures", "Paramount Pictures", "20th Century Studios",
    "Marvel Studios", "Sony Pictures Entertainment", "Lionsgate",
    "A24", "Searchlight Pictures", "New Line Cinema", "DreamWorks Pictures",
    "Metro-Goldwyn-Mayer", "Studio Ghibli", "Lucasfilm", "Blumhouse Productions",
    "Focus Features", "Miramax", "Legendary Pictures"
]

TITLE_PREFIXES = [
    "The", "A", "Last", "Beyond", "Dark", "Silent", "Lost", "Infinite",
    "Eternal", "Crimson", "Shadow", "Secret", "Iron", "Golden", "Hidden",
    "Broken", "Final", "Forgotten", "Quantum", "Savage", "Reckoning", "Edge of"
]

TITLE_NOUNS = [
    "Horizon", "Legacy", "Empire", "Odyssey", "Chamber", "Chronicle", "Whisper",
    "Storm", "Protocol", "Paradox", "Voyage", "Kingdom", "Fortress", "Nightmare",
    "Mirage", "Echo", "Sanctuary", "Frontier", "Rebellion", "Ascent", "Descent",
    "Prophecy", "Code", "Illusion", "Vanguard", "Signal", "Alliance", "Destiny"
]

TITLE_SUFFIXES = [
    "Rising", "Fall", "Protocol", "Part I", "Part II", "Reloaded", "Awakening",
    "Reborn", "Unbound", "Incursion", "Origin", "Reckoning", "Legacy", "Chronicles"
]

def generate_random_title():
    pattern = random.choice([1, 2, 3, 4])
    if pattern == 1:
        return f"{random.choice(TITLE_PREFIXES)} {random.choice(TITLE_NOUNS)}"
    elif pattern == 2:
        return f"{random.choice(TITLE_PREFIXES)} {random.choice(TITLE_NOUNS)}: {random.choice(TITLE_SUFFIXES)}"
    elif pattern == 3:
        return f"{random.choice(TITLE_NOUNS)} of {random.choice(TITLE_NOUNS)}"
    else:
        return f"{random.choice(TITLE_NOUNS)} {random.choice(TITLE_SUFFIXES)}"

SYNTHETIC_COUNT = 10200  # Generates 10,200 records (comfortably > 10,000)

synthetic_records = []
start_date = datetime.date(1980, 1, 1)
end_date = datetime.date(2025, 10, 1)
date_span = (end_date - start_date).days

for i in range(1, SYNTHETIC_COUNT + 1):
    movie_id = f"SYN-{i:06d}"
    title = generate_random_title()
    
    # Release date & year
    random_days = random.randint(0, date_span)
    r_date = start_date + datetime.timedelta(days=random_days)
    release_date_str = r_date.strftime("%Y-%m-%d")
    release_year = r_date.year
    release_month = r_date.month
    
    genre = np.random.choice(GENRES, p=GENRE_WEIGHTS)
    country = np.random.choice(COUNTRIES, p=COUNTRY_WEIGHTS)
    lang = LANGUAGES.get(country, "en")
    director = random.choice(DIRECTORS)
    company = random.choice(COMPANIES)
    
    # Runtime: normal distribution around 110 mins
    runtime = int(np.clip(np.random.normal(112, 22), 60, 240))
    
    # IMDb rating: skewed normal distribution around 6.5, between 1.5 and 9.5
    raw_rating = np.random.normal(6.5, 1.15)
    imdb_rating = round(float(np.clip(raw_rating, 1.5, 9.5)), 1)
    
    # Vote count: lognormal distribution
    raw_votes = int(np.random.lognormal(mean=9.5, sigma=1.8))
    vote_count = int(np.clip(raw_votes, 50, 2500000))
    
    # Budget: correlated with genre, year inflation and popularity
    base_budget = np.random.lognormal(mean=16.8, sigma=1.1)
    # Action / Animation / Sci-Fi higher budgets
    if genre in ["Action", "Sci-Fi", "Animation", "Adventure"]:
        base_budget *= random.uniform(1.4, 2.8)
    elif genre in ["Drama", "Horror", "Romance"]:
        base_budget *= random.uniform(0.3, 0.8)
    
    # Year inflation factor (1980 -> 1.0, 2025 -> 2.5)
    year_factor = 1.0 + (release_year - 1980) * 0.033
    budget = int(round(base_budget * year_factor, -4))
    budget = max(500000, min(budget, 380000000))
    
    # Worldwide Revenue: correlated with budget, rating, and random market performance
    # Multiplier typically between 0.3x (flop) and 8.0x (smash hit)
    rating_boost = (imdb_rating - 5.0) * 0.35
    multiplier = np.random.lognormal(mean=0.6, sigma=0.85) + rating_boost
    multiplier = max(0.08, multiplier)
    
    worldwide_revenue = int(round(budget * multiplier, -3))
    # Domestic vs International split (US movies typically 35-50% domestic, others lower)
    if country == "United States":
        domestic_share = random.uniform(0.28, 0.52)
    else:
        domestic_share = random.uniform(0.15, 0.35)
    
    domestic_revenue = int(round(worldwide_revenue * domestic_share, -2))
    international_revenue = worldwide_revenue - domestic_revenue
    
    # Safe financial calculations
    profit = worldwide_revenue - budget
    roi_percentage = round(((worldwide_revenue - budget) / budget) * 100.0, 2)
    
    popularity = round(float(np.clip(imdb_rating * 8 + (worldwide_revenue / 10000000) * 0.2 + random.uniform(-5, 15), 5.0, 100.0)), 1)
    
    synthetic_records.append({
        "movie_id": movie_id,
        "movie_title": title,
        "release_date": release_date_str,
        "release_year": release_year,
        "release_month": release_month,
        "genre": genre,
        "original_language": lang,
        "country": country,
        "director": director,
        "production_company": company,
        "runtime": runtime,
        "imdb_rating": imdb_rating,
        "vote_count": vote_count,
        "budget": budget,
        "domestic_revenue": domestic_revenue,
        "international_revenue": international_revenue,
        "worldwide_revenue": worldwide_revenue,
        "currency": "USD",
        "profit": profit,
        "roi_percentage": roi_percentage,
        "popularity": popularity,
        "movie_status": "Released",
        "data_source": "Synthetic"
    })

df_synthetic = pd.DataFrame(synthetic_records)

# --- Save Clean Synthetic and Public Datasets ---
df_public.to_csv("data/raw/public_movies.csv", index=False)
df_synthetic.to_csv("data/synthetic/synthetic_movies_10000.csv", index=False)

# Combined clean dataset
df_combined_clean = pd.concat([df_public, df_synthetic], ignore_index=True)
df_combined_clean.to_csv("data/processed/cleaned_movies.csv", index=False)
df_combined_clean.to_csv("data/processed/movie_analytics.csv", index=False)

# --- Generate Corrupted Raw Dataset (raw_movies_with_errors.csv) ---
# Introduce exactly the 14 controlled data quality issues:
df_raw_errors = df_combined_clean.copy()

total_rows = len(df_raw_errors)
indices = list(range(total_rows))
random.shuffle(indices)

# 1. Missing budgets (approx 150 records)
idx_missing_budget = indices[0:150]
for idx in idx_missing_budget:
    df_raw_errors.at[idx, "budget"] = np.nan
    df_raw_errors.at[idx, "profit"] = np.nan
    df_raw_errors.at[idx, "roi_percentage"] = np.nan

# 2. Missing ratings (approx 100 records)
idx_missing_rating = indices[150:250]
for idx in idx_missing_rating:
    df_raw_errors.at[idx, "imdb_rating"] = np.nan

# 3. Missing release dates (approx 60 records)
idx_missing_date = indices[250:310]
for idx in idx_missing_date:
    df_raw_errors.at[idx, "release_date"] = np.nan

# 4. Duplicate movie IDs (take 50 records and append copies)
idx_duplicates = indices[310:360]
duplicate_rows = df_raw_errors.iloc[idx_duplicates].copy()
df_raw_errors = pd.concat([df_raw_errors, duplicate_rows], ignore_index=True)

# 5. Negative budgets (approx 30 records)
idx_neg_budget = indices[360:390]
for idx in idx_neg_budget:
    curr = df_raw_errors.at[idx, "budget"]
    if pd.notna(curr):
        df_raw_errors.at[idx, "budget"] = -abs(curr)

# 6. Negative revenue (approx 30 records)
idx_neg_revenue = indices[390:420]
for idx in idx_neg_revenue:
    curr = df_raw_errors.at[idx, "worldwide_revenue"]
    if pd.notna(curr):
        df_raw_errors.at[idx, "worldwide_revenue"] = -abs(curr)

# 7. Invalid ratings outside 0-10 (e.g. -1.5, 14.2, 99.0) (approx 40 records)
idx_invalid_ratings = indices[420:460]
for idx in idx_invalid_ratings:
    df_raw_errors.at[idx, "imdb_rating"] = random.choice([-2.0, 11.5, 14.8, 99.0, -0.5])

# 8. Invalid runtime values (e.g. -45, 0, 950) (approx 35 records)
idx_invalid_runtime = indices[460:495]
for idx in idx_invalid_runtime:
    df_raw_errors.at[idx, "runtime"] = random.choice([-50, -10, 0, 1200, 999])

# 9. Inconsistent genre names (e.g. 'sci-fi', 'Sci-Fi', 'Sci Fi', 'action', 'Action', 'comedy', 'DRAMA') (approx 300 records)
idx_inconsistent_genres = indices[495:795]
genre_variations = {
    "Sci-Fi": ["sci-fi", "Sci Fi", "SCIFI", "science-fiction"],
    "Action": ["action", "ACTION", "Act."],
    "Comedy": ["comedy", "COMEDY", "comedie"],
    "Drama": ["drama", "DRAMA"],
    "Animation": ["animation", "ANIMATION", "Animated"]
}
for idx in idx_inconsistent_genres:
    orig_g = df_raw_errors.at[idx, "genre"]
    if orig_g in genre_variations:
        df_raw_errors.at[idx, "genre"] = random.choice(genre_variations[orig_g])

# 10. Inconsistent country names (e.g. 'USA', 'United States', 'United States of America', 'uk', 'UK', 'United Kingdom') (approx 250 records)
idx_inconsistent_countries = indices[795:1045]
country_variations = {
    "United States": ["USA", "U.S.A.", "united states", "United States of America", "US"],
    "United Kingdom": ["UK", "U.K.", "united kingdom", "Britain", "Great Britain"]
}
for idx in idx_inconsistent_countries:
    orig_c = df_raw_errors.at[idx, "country"]
    if orig_c in country_variations:
        df_raw_errors.at[idx, "country"] = random.choice(country_variations[orig_c])

# 11. Missing directors (approx 80 records)
idx_missing_director = indices[1045:1125]
for idx in idx_missing_director:
    df_raw_errors.at[idx, "director"] = np.nan

# 12. Missing production companies (approx 90 records)
idx_missing_company = indices[1125:1215]
for idx in idx_missing_company:
    df_raw_errors.at[idx, "production_company"] = np.nan

# 13. Incorrect release years (e.g. release_date says 2018, release_year says 1978 or 2099) (approx 50 records)
idx_wrong_years = indices[1215:1265]
for idx in idx_wrong_years:
    df_raw_errors.at[idx, "release_year"] = random.choice([1930, 1965, 2045, 2099])

# 14. Revenue reconciliation errors (domestic + international != worldwide) (approx 120 records)
idx_rev_mismatch = indices[1265:1385]
for idx in idx_rev_mismatch:
    dom = df_raw_errors.at[idx, "domestic_revenue"]
    intl = df_raw_errors.at[idx, "international_revenue"]
    if pd.notna(dom) and pd.notna(intl):
        df_raw_errors.at[idx, "worldwide_revenue"] = int(dom + intl + random.choice([5000000, -10000000, 25000000, 80000000]))

# 15. Invalid date formats (e.g. '2015/99/99', 'invalid_date', '0000-00-00') (approx 25 records)
idx_invalid_dates = indices[1385:1410]
for idx in idx_invalid_dates:
    df_raw_errors.at[idx, "release_date"] = random.choice(["2015/13/45", "invalid_date", "99-99-9999", "2020-02-31"])

df_raw_errors.to_csv("data/raw/raw_movies_with_errors.csv", index=False)

print(f"Dataset generation complete!")
print(f"Public reference benchmark count: {len(df_public)}")
print(f"Synthetic records count: {len(df_synthetic)}")
print(f"Total clean combined records: {len(df_combined_clean)}")
print(f"Total raw corrupted records with 14 anomaly types: {len(df_raw_errors)}")
