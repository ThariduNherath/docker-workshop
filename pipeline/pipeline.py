import sys
import pandas as pd

print("Arguments:", sys.argv)

# ටර්මිනල් එකෙන් දෙන මාසය ගන්නවා
month = sys.argv[1] 

# 1. ඩේටාෆ්‍රේම් එක හදනවා
df = pd.DataFrame({"day": [1, 2, 3], "passenger": [4, 5, 6]})

# 2. අලුත් තීරුවක් (Column) එකතු කරනවා
df['month'] = month

# 3. CSV එකක් විදිහට සේව් කරනවා
df.to_csv(f"data_{month}.csv", index=False)

# 4. 🔥 මෙන්න මෙතනදී තමයි PARQUET ෆයිල් එකක් විදිහට සේව් කරන්නේ!
df.to_parquet(f"data_{month}.parquet", index=False)

print("\n--- Created CSV and Parquet Files! ---")

# 5. Parquet ෆයිල් එක ආපහු කියවලා ප්‍රින්ට් කරලා බලමු
df_parquet = pd.read_parquet(f"data_{month}.parquet")
print(df_parquet.head())

print("Processing data completed for month:", month)