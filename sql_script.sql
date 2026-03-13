CREATE DATABASE happiness_db;

CREATE TABLE world_happiness (
    id SERIAL PRIMARY KEY,
    year INT NOT NULL,
    happiness_score FLOAT,
    gdp_per_capita FLOAT,
    social_support FLOAT,
    healthy_life_expectancy FLOAT,
    freedom FLOAT,
    generosity FLOAT,
    corruption FLOAT
);
