COLUMN_MAPPING = {

    # ----------------------------
    # HAPPINESS SCORE
    # ----------------------------
    "happiness_score": "happiness_score",  # 2015–2017
    "score": "happiness_score",  # 2018–2019
    "ladder_score": "happiness_score",  # versions récentes

    # ----------------------------
    # GDP / ECONOMY
    # ----------------------------
    "economy_gdp_per_capita_": "gdp_per_capita",  # 2015–2017
    "gdp_per_capita": "gdp_per_capita",  # 2018+
    "logged_gdp_per_capita": "gdp_per_capita",  # versions récentes

    # ----------------------------
    # SOCIAL SUPPORT
    # ----------------------------
    "family": "social_support",  # 2015
    "social_support": "social_support",  # 2016+

    # ----------------------------
    # HEALTH / LIFE EXPECTANCY
    # ----------------------------
    "health_life_expectancy_": "healthy_life_expectancy",  # 2015–2017
    "healthy_life_expectancy": "healthy_life_expectancy",  # 2018+
    "life_expectancy": "healthy_life_expectancy",  # variantes

    # ----------------------------
    # FREEDOM
    # ----------------------------
    "freedom": "freedom",  # toutes années
    "freedom_to_make_life_choices": "freedom",

    # ----------------------------
    # GENEROSITY
    # ----------------------------
    "generosity": "generosity",  # toutes années

    # ----------------------------
    # CORRUPTION / TRUST
    # ----------------------------
    "trust_government_corruption_": "corruption",  # 2015–2016
    "perceptions_of_corruption": "corruption",  # 2017+
    "corruption": "corruption" , # fallback

    # Country
    "country_or_region" : "country" #2018-2019
}

def harmonize_column(df) :
    """
        1. Normalise les noms de colonnes (lowercase, underscores)
        2. Applique le mapping métier World Happiness
        """
    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(r"[^\w]+", "_", regex=True)
    )

    df = df.rename(columns=COLUMN_MAPPING)
    return df

def final_column() :
    FINAL_COLUMNS = [
        "country",
        "happiness_score",
        "gdp_per_capita",
        "social_support",
        "healthy_life_expectancy",
        "freedom",
        "generosity",
        "corruption",
        "year"
    ]
    return FINAL_COLUMNS