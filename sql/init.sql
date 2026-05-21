CREATE TABLE weather_snapshots (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP,
    temperature FLOAT,
    precipitation FLOAT,
    showers FLOAT,
    city TEXT
);