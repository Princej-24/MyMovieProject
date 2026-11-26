-- 09_production_company_analysis.sql
-- Studio & Production House Analytics

-- Top 10 Production Companies by Cumulative Worldwide Revenue
SELECT 
    p.company_name,
    COUNT(f.fact_id) AS portfolio_size,
    SUM(f.worldwide_revenue) AS cumulative_revenue,
    SUM(f.budget) AS cumulative_budget,
    SUM(f.profit) AS cumulative_profit,
    ROUND(AVG(f.roi_percentage), 2) AS average_roi_percentage,
    ROUND(AVG(f.imdb_rating), 2) AS average_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_PRODUCTION_COMPANY p ON f.production_company_key = p.production_company_key
WHERE p.company_name != 'Independent / Unknown'
GROUP BY p.company_name
ORDER BY cumulative_revenue DESC
LIMIT 10;

-- Studio Profit Margins
SELECT 
    p.company_name,
    COUNT(f.fact_id) AS movie_count,
    SUM(f.worldwide_revenue) AS total_revenue,
    SUM(f.profit) AS total_profit,
    ROUND((SUM(f.profit) * 100.0 / SUM(f.worldwide_revenue)), 2) AS profit_margin_pct
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_PRODUCTION_COMPANY p ON f.production_company_key = p.production_company_key
WHERE p.company_name != 'Independent / Unknown'
GROUP BY p.company_name
ORDER BY total_profit DESC
LIMIT 10;
