import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from sympy import false

import mapping

DATA_PATH = "data"

dataframes = []

for file in os.listdir(DATA_PATH):
    if file.endswith(".csv"):
        year = file.replace(".csv", "")
        df = pd.read_csv(os.path.join(DATA_PATH, file))
        df["year"] = int(year)
        df = mapping.harmonize_column(df)
        df = df[[col for col in df.columns if col in mapping.final_column()]]

        dataframes.append(df)

for i in range(len(dataframes)) :
    df= dataframes[i]
    year=dataframes[i]['year'].iloc[0]
    print(f"Year {year}")
    print(df.columns)
    print(len(df.columns))

print(dataframes)

#concat dataframes
df_all = pd.concat(dataframes, ignore_index=True)
df_all = df_all.select_dtypes(include=["number"])

print("world happiness projet by Ruben\n")
print(df_all.head())
print(df_all.info())


# Histogramm über verschiedene Felder

for column in df_all.columns:
    if column != "year":
        plt.figure()
        df_all[column].hist(bins=30)
        plt.title(f"Histogram of {column}")
        plt.xlabel(column)
        plt.ylabel("Frequency")
        plt.show()

#Histogramm pro Jahr je Felder
for year in df_all["year"].unique():
    for column in df_all.columns :
        if column != "year":
            df_year = df_all[df_all["year"] == year]
            plt.figure()
            df_year[column].hist(bins=30)
            plt.title(f"Histogramm of  {column} – {year}")
            plt.xlabel(column)
            plt.ylabel("Frequency")
            plt.show()

#Analyse de corrélation + Heatmap-Diagramm
correlation = df_all.corr()
plt.figure(figsize=(12,8))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title(f"Correlation Heatmap – World Happiness")
plt.show()

#Heatmap-diagramm pro Jahr
for i in range(len(dataframes)) :
    year = dataframes[i]["year"].iloc[0]
    df_year = dataframes[i]
    df_year=df_year.select_dtypes(include=["number"])
    correlation = df_year.corr()
    plt.figure(figsize=(12, 8))
    sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title(f"Correlation Heatmap – World Happiness - {year}")
    plt.show()


#Postgres Verbindung
load_dotenv()  # lit le fichier .env (jamais publié, voir .env.example)
engine = create_engine(
    URL.create(
        "postgresql+psycopg2",
        username=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
        host=os.environ["PGHOST"],
        port=int(os.environ["PGPORT"]),
        database=os.environ["PGDATABASE"],
    )
)
#Daten schereiben
df_all.to_sql(
    "happiness",
    engine,
    if_exists="append",
    index=False
)

print("✅ Données insérées avec succès")
