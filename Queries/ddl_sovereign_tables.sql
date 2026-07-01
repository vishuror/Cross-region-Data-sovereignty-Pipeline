-- DDL for the sovereign tables
-- And Double check with the Legal team if the 7-year TTL still applies to the MH cadre under new guidelines.

CREATE OR REPLACE TABLE `amex-risk-gov-prod.ledger_sovereignty_zone.central_ledger_txns`
(
    txn_id STRING NOT NULL,
    acct_id INT64 NOT NULL,
    amount_inr FLOAT64 NOT NULL, -- Normalized to base currency upstream
    cadre_cd STRING NOT NULL,    -- Routing code (HR, PB, MH)
    merchant_cat STRING,
    event_ts TIMESTAMP NOT NULL
)
PARTITION BY DATE(event_ts)
CLUSTER BY cadre_cd, merchant_cat
OPTIONS (
    require_partition_filter = true,
    partition_expiration_days = 2555 
);