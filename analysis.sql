WITH cohort AS (
 SELECT *, 100.0*returns/admissions AS rate,
        100.0*sum(returns) OVER () / sum(admissions) OVER () AS pooled
 FROM source
)
SELECT condition, admissions, returns, round(rate,2) AS rate_pct,
       round(pooled,2) AS pooled_pct, round(rate-pooled,2) AS gap_pp,
       observation_pct, ed_only_pct
FROM cohort ORDER BY rate DESC;
