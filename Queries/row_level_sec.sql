--Row level access policy 


-- 1. Haryana Cadre Access
CREATE OR REPLACE ROW ACCESS POLICY hr_cadre_rls
ON `amex-risk-gov-prod.ledger_sovereignty_zone.central_ledger_txns`
GRANT TO ('group:hr_auditors_cadre@co.com', 'user:reg_director_hr@co.com')
FILTER USING (cadre_cd = 'HR');

-- 2. Punjab Cadre Access
CREATE OR REPLACE ROW ACCESS POLICY pb_cadre_rls
ON `amex-risk-gov-prod.ledger_sovereignty_zone.central_ledger_txns`
GRANT TO ('group:pb_auditors_cadre@co.com', 'user:reg_director_pb@co.com')
FILTER USING (cadre_cd = 'PB');

-- 3. Global CISO Override (Cross-Regional Audits)
CREATE OR REPLACE ROW ACCESS POLICY global_exec_override
ON `amex-risk-gov-prod.ledger_sovereignty_zone.central_ledger_txns`
GRANT TO ('group:ciso_data_governance_prod@co.com')
FILTER USING (1=1); -- Evaluates as TRUE for all rows, granting global visibility