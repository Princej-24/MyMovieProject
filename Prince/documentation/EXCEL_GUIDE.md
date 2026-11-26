# Microsoft Excel Analytics Workbook Guide

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Workbook:** `excel/Movie_Analytics_Dashboard.xlsx`  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  
**Tooling:** OpenPyXL 3.1.5 automated pipeline generator  

---

## 1. Workbook Architecture & Sheet Catalog

The workbook is structured into 12 dedicated worksheets:

| Sheet Tab # | Sheet Name | Purpose & Contents | Formulas / Features |
|---|---|---|---|
| 1 | **`Dashboard`** | Executive-level visualization canvas with stylized KPI cards, high-contrast banner, and top-grossing movie summary. | Styled KPI blocks, currency formatting, borders |
| 2 | **`Raw_Data`** | Curated sample (500 records) of the raw corrupted dataset illustrating the initial state prior to cleaning. | Raw strings, freeze panes on header row |
| 3 | **`Cleaned_Data`** | 1,000 production-ready records with complete attributes, currency styles, and normalized categories. | Freeze panes, number formatting (`$#,##0`, `0.00%`) |
| 4 | **`Data_Dictionary`** | Full schema definition detailing all 22 attributes, data types, nullability, descriptions, and validation rules. | Reference table, formatted headers |
| 5 | **`Data_Quality`** | Formal audit matrix documenting all 14 anomaly types, raw defect counts, remediated counts, and fix logic. | Before-and-after audit table |
| 6 | **`KPI_Summary`** | Global macro metrics calculated dynamically using live Excel formulas. | `=COUNTA(...)`, `=SUM(...)`, `=AVERAGE(...)` |
| 7 | **`Pivot_Analysis`** | Chronological performance aggregated by release decade (1970s through 2020s). | Decade aggregation, mean budget, average profit |
| 8 | **`Genre_Analysis`** | Tabular summary for all 16 genres showing release count, total gross, average revenue, budget, profit, and ROI. | Genre-level aggregates, formatted currency |
| 9 | **`Rating_Analysis`** | Breakdown across 4 rating tiers (Exceptional, Good, Average, Low) analyzing box-office performance. | Rating distribution buckets |
| 10 | **`Financial_Analysis`**| Categorization of films across 5 budget bands (Micro to Blockbuster) with profit margins and ROI %. | Capital efficiency metrics |
| 11 | **`Director_Analysis`** | Career leaderboard of top 20 directors ranked by cumulative box-office gross and average rating. | Director career performance |
| 12 | **`Production_Company_Analysis`** | Studio performance matrix showing catalog size, cumulative gross, and studio profit margins. | Studio margin percentages |

---

## 2. Formatting & Standards Applied

1. **Number Formatting:**
   - Currency: `$#,##0` (e.g., `$1,250,000,000`)
   - Percentages: `0.00%` or `0.00` (e.g., `539.38%`)
   - Ratings: `0.0` or `0.00` (e.g., `8.40`)
2. **Visual Ergonomics:**
   - Palette: Deep Navy (`#1E3C72`) and Classic Steel Blue (`#2A5298`) with white high-contrast typography.
   - Freeze Panes enabled on data tables (`A2` anchor) for effortless vertical scrolling.
   - Auto-fitted column widths ensuring no truncated text or `###` overflow flags.
