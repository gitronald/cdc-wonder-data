# CDC Wonder Data

## Underlying Cause of Death (UCOD) Data

Obtain and process data on "Underlying Cause of Death, 2018-2023, Single Race Results" from [CDC Wonder](https://wonder.cdc.gov).

To obtain the raw data from the CDC interface:
1. Visit [this link](https://wonder.cdc.gov/ucd-icd10-expanded.html) and agree to the terms of use.
2. On the Request Form page, group results by ICD Chapter, ICD Sub-Chapter, and Cause of death.
3. Select all of the Measures checkboxes.
4. Press the Send button once and wait for the request to process.
5. Click the Quick Options button and then click "Show suppressed rows"
6. Click the Quick Options button again and then click "Show zero rows"
7. Click the Export button, select CSV, then click the Download button and save the file as `data/raw/underlying-cause-of-death.csv`.
8. Click the API Options button then the Export API button to download the XML and save the file as `code/underlying-cause-of-death.xml`

After obtaining the raw data, process it by running:
```sh
poetry run python code/process_ucod_data.py
```

Which produces `data/processed/underlying-cause-of-death.csv` with a subset of cleaned columns for further processing or annotation.