# Data source: https://wonder.cdc.gov
# Underlying Cause of Death, 2018-2023, Single Race Results
# see code/cdc-wonder-api/underlying-cause-of-death-usa-full-with-groups.xml for API query
#
# Notes:
# - Totals and sub-totals are suppressed when the value falls within scope of the suppression criteria, or when the summary value includes a single suppressed figure, in order to prevent the inadvertent disclosure of suppressed values. 

import pandas as pd

fp = "data/raw/underlying-cause-of-death.csv"
df = pd.read_csv(fp, encoding='latin1')

# Keep only rows before the "---" row that is followed by notes
rows_end_idx = df[df.iloc[:, 0] == '---'].index[0]
df = df.iloc[:rows_end_idx, :]
df = df.reset_index(drop=True)
print(df.shape)

# Clean numeric columns, override "Suppressed" with NaN
df['% of Total Deaths'] = pd.to_numeric(df['% of Total Deaths'].str.replace('%', ''), errors='coerce')
df['Age Adjusted Rate'] = pd.to_numeric(df['Age Adjusted Rate'], errors='coerce')
df['Deaths'] = pd.to_numeric(df['Deaths'], errors='coerce')
df = df.sort_values(['Age Adjusted Rate', 'Deaths'], ascending=False)

# Remap column names
remap_cols = {
    'ICD Chapter': 'icd_chapter',
    'ICD Sub-Chapter': 'icd_subchapter',
    'Cause of death Code': 'icd_code',
    'Cause of death': 'cause_of_death',
    'Age Adjusted Rate': 'age_adjusted_rate',
    'Deaths': 'death_count',
    '% of Total Deaths': 'pct_of_total_deaths'
}
df = df.rename(columns=remap_cols)
main_cols = remap_cols.values()
df = df[main_cols]
df.to_csv("data/processed/underlying-cause-of-death.csv", index=False)