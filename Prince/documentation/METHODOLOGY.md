# Analytical Methodology & Mathematical Framework

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  

---

## 1. Data Cleaning & Normalization Methodology

### 1.1 Deduplication
Primary keys (`movie_id`) are unique per theatrical feature. Deduplication is executed preserving the initial record instance:
$$\text{Deduplicated Data} = \{ r \in \text{Dataset} \mid \text{first\_occurrence}(r.\text{movie\_id}) \}$$

### 1.2 Categorical Normalization
Genre and sovereign country strings are standardized using deterministic dictionary mappings:
- $f_{\text{genre}}: \text{raw\_genre} \to \text{Standard Genre} \in \{\text{Action, Comedy, Drama, Sci-Fi, ...}\}$
- $f_{\text{country}}: \text{raw\_country} \to \text{Standard Sovereign Nation} \in \{\text{United States, United Kingdom, France, ...}\}$

### 1.3 Rating Imputation & Bounding
User scores are bounded strictly to the interval $[0.0, 10.0]$. Missing or invalid values are imputed using the verified domain median:
$$\text{Rating}_{\text{clean}} = \begin{cases} \text{Median}(\text{Rating}) & \text{if } \text{Rating} \text{ is NaN or } < 0.0 \text{ or } > 10.0 \\ \text{Rating} & \text{otherwise} \end{cases}$$

---

## 2. Financial Analytics & Safety Constraints

### 2.1 Direct Theatrical Profit
$$\text{Profit} = \text{Worldwide Revenue} - \text{Budget}$$
*Academic Clarification:* This represents gross simplified theatrical profit. It excludes downstream print & advertising (P&A), theater splits, streaming rights, and tax liabilities.

### 2.2 Safe Return on Investment (ROI)
$$\text{ROI} (\%) = \begin{cases} \left(\frac{\text{Worldwide Revenue} - \text{Budget}}{\text{Budget}}\right) \times 100 & \text{if } \text{Budget} > 0 \\ \text{NULL / Protected} & \text{if } \text{Budget} \le 0 \end{cases}$$
Zero budgets are protected against division-by-zero exceptions across Python, SQL, and DAX.

### 2.3 Box-Office Revenue Reconciliation
$$\text{Worldwide Revenue} = \text{Domestic Revenue} + \text{International Revenue}$$
Any discrepancies in raw records are mathematically reconciled.

---

## 3. Rating Leadership Vote Threshold

To eliminate the "sample size bias" wherein a low-budget or obscure movie with one 10/10 rating ranks above legendary cinematic masterpieces:
$$\text{Qualified for Top Rankings} \iff \text{Vote Count} \ge 1,000$$
This condition is embedded across SQL views (`VW_TOP_RATED_MOVIES`), Streamlit rating filters, Power BI DAX formulas, and automated test cases.
