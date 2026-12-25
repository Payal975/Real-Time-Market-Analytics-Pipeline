CREATE TABLE live_stock_data (
    id SERIAL PRIMARY KEY,
    ticker VARCHAR(20),
    current_price FLOAT,
    open_price FLOAT,
    high_price FLOAT,
    low_price FLOAT,
    volume BIGINT,
    price_change_pct FLOAT,
    recorded_at TIMESTAMP
);
select * from live_stock_data
