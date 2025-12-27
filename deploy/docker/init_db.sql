-- ALPHA PRIME DATA SCHEMA
-- Optimizado para series temporales de Solana
-- Ing. + Antigravity (Hybrid Entity)

CREATE TABLE IF NOT EXISTS token_metadata (
    mint_address TEXT PRIMARY KEY,
    symbol TEXT,
    name TEXT,
    decimals INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS token_metrics_history (
    id SERIAL PRIMARY KEY,
    mint_address TEXT REFERENCES token_metadata(mint_address),
    price_usd NUMERIC(20, 10),
    liquidity_usd NUMERIC(20, 2),
    volume_24h NUMERIC(20, 2),
    market_cap NUMERIC(20, 2),
    buy_ratio_5m NUMERIC(5, 4),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS rpc_node_health (
    id SERIAL PRIMARY KEY,
    node_name TEXT,
    latency_ms INTEGER,
    current_slot BIGINT,
    status TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_metrics_timestamp ON token_metrics_history(timestamp DESC);
CREATE INDEX idx_metrics_mint ON token_metrics_history(mint_address);
