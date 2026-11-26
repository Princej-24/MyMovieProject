// ==============================================================================
// POWER QUERY M SCRIPT: CINEMA INTELLIGENCE ETL PIPELINE
// Imports and shapes the Star Schema dimensional tables in Power BI Desktop
// ==============================================================================

// --- Query: fact_movie_performance ---
let
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Prince\powerbi\datasets\fact_movie_performance.csv"), [Delimiter=",", Columns=15, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{
        {"fact_id", Int64.Type}, {"movie_id", type text}, {"movie_key", Int64.Type}, 
        {"date_key", Int64.Type}, {"genre_key", Int64.Type}, {"director_key", Int64.Type}, 
        {"production_company_key", Int64.Type}, {"country_key", Int64.Type}, 
        {"budget", Int64.Type}, {"domestic_revenue", Int64.Type}, {"international_revenue", Int64.Type}, 
        {"worldwide_revenue", Int64.Type}, {"profit", Int64.Type}, {"roi_percentage", type number}, 
        {"imdb_rating", type number}, {"vote_count", Int64.Type}
    })
in
    #"Changed Type"

// --- Query: dim_movie ---
let
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Prince\powerbi\datasets\dim_movie.csv"), [Delimiter=",", Columns=7, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{
        {"movie_key", Int64.Type}, {"movie_id", type text}, {"movie_title", type text}, 
        {"runtime", Int64.Type}, {"popularity", type number}, {"movie_status", type text}, 
        {"data_source", type text}
    })
in
    #"Changed Type"

// --- Query: dim_date ---
let
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Prince\powerbi\datasets\dim_date.csv"), [Delimiter=",", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{
        {"date_key", Int64.Type}, {"full_date", type date}, {"release_year", Int64.Type}, 
        {"release_month", Int64.Type}, {"month_name", type text}, {"decade", type text}
    })
in
    #"Changed Type"

// --- Query: dim_genre ---
let
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Prince\powerbi\datasets\dim_genre.csv"), [Delimiter=",", Columns=2, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"genre_key", Int64.Type}, {"genre_name", type text}})
in
    #"Changed Type"

// --- Query: dim_director ---
let
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Prince\powerbi\datasets\dim_director.csv"), [Delimiter=",", Columns=2, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"director_key", Int64.Type}, {"director_name", type text}})
in
    #"Changed Type"

// --- Query: dim_production_company ---
let
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Prince\powerbi\datasets\dim_production_company.csv"), [Delimiter=",", Columns=2, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"production_company_key", Int64.Type}, {"company_name", type text}})
in
    #"Changed Type"

// --- Query: dim_country ---
let
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Prince\powerbi\datasets\dim_country.csv"), [Delimiter=",", Columns=3, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"country_key", Int64.Type}, {"country_name", type text}, {"original_language", type text}})
in
    #"Changed Type"
