import pandas as pd

# Load the provided dataset
df = pd.read_csv("richest_people_2026.csv")

# 1. Extract the first name of each political leader
df["leader_first_name"] = (
    df["political_leader"].astype("string").str.strip()
    .str.extract(r"^(\S+)", expand=False)
)

# 2. Extract the four-digit year safely
df["power_start_year"] = pd.to_numeric(
    df["political_leader"].astype("string")
    .str.extract(r"((?:19|20)\d{2})", expand=False),
    errors="coerce"
).astype("Int64")

# 3. Calculate years in power using 2026
df["years_in_power"] = 2026 - df["power_start_year"]

# 4. Create leader_experience; missing tenure is Unknown
df["leader_experience"] = "Unknown"
df.loc[df["years_in_power"].lt(5).fillna(False), "leader_experience"] = "Beginner"
df.loc[df["years_in_power"].between(5, 10, inclusive="both").fillna(False), "leader_experience"] = "Intermediate"
df.loc[df["years_in_power"].gt(10).fillna(False), "leader_experience"] = "Experienced"

# 5. Display Indian billionaire records
india_billionaires = df[
    df["country_long"].astype("string").str.strip().str.casefold() == "india"
]
print("\\n5. Billionaire records from India:")
print(india_billionaires)

# 6. Count billionaire records in each continent
print("\\n6. Billionaire count by continent:")
print(df["continent"].value_counts(dropna=False))

# 7. Find the top 5 countries by billionaire record count
print("\\n7. Top 5 countries:")
print(df["country_long"].value_counts().head(5))

# 8. Create is_top_10_military.
# This dataset calls the rank column 'military_power' (not 'military_rank').
# Missing ranks are treated as 0, meaning not in the top 10.
military_rank = pd.to_numeric(df["military_power"], errors="coerce")
df["is_top_10_military"] = military_rank.between(1, 10, inclusive="both").astype(int)

# 9. Display leaders whose current tenure started after 2020
leaders_after_2020 = df[df["power_start_year"] > 2020]
print("\\n9. Leaders whose tenure started after 2020:")
print(leaders_after_2020)

# 10. Find the continent with the lowest average military rank
average_rank = military_rank.groupby(df["continent"]).mean()
print("\\n10. Average military rank by continent:")
print(average_rank)
if not average_rank.dropna().empty:
    print("Continent with the lowest average military rank:", average_rank.idxmin())

# 11. Create city_country
df["city_country"] = (
    df["city"].fillna("").astype(str).str.strip()
    + ", "
    + df["country_long"].fillna("").astype(str).str.strip()
).str.strip(", ")

# 12. Count unique political leader names
print("\\n12. Number of unique political leader names:")
print(df["political_leader"].nunique(dropna=True))

# 13. Display records where currency is USD, ignoring case
usd_records = df[
    df["currency"].astype("string").str.strip().str.casefold() == "usd"
]
print("\\n13. Records where currency is USD:")
print(usd_records)

# 14. Create leader_tenure_group
df["leader_tenure_group"] = "Unknown"
df.loc[df["years_in_power"].lt(5).fillna(False), "leader_tenure_group"] = "Short"
df.loc[df["years_in_power"].between(5, 10, inclusive="both").fillna(False), "leader_tenure_group"] = "Medium"
df.loc[df["years_in_power"].gt(10).fillna(False), "leader_tenure_group"] = "Long"

# 15. Export the final dataset without the DataFrame index
df.to_csv("richest_people_2026_engineered.csv", index=False)
print("\\nFinal dataset saved as richest_people_2026_engineered.csv")
