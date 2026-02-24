# Data Mapping and Filtering Using Reference Excel Sheet

## 📌 Project Overview

This project implements data mapping and filtering based on the following user story:

> As a developer, I want to filter rows from a reference Excel file based on values present in a raw_data file so that I can generate a mapped output dataset.

The script reads a raw dataset (`raw_data.csv`), matches values against the `lookup_key` column in a master reference file (`reference_data.xlsx`), extracts the matching rows, and generates a mapped output file.

-------

## 🗂 Project Structure
Mapping-Filtering/
│
├── data/
│ ├── raw_data.csv
│ └── reference_data.xlsx
│
├── mapped_output.csv
├── unmatched_records.csv
├── mapping_summary.csv
├── mapping_log.log
│
├── Mapping_Filtering.py
├── test_mapping.py
└── README.md

---

## ⚙️ How It Works

1. Load `raw_data.csv`.
2. Remove duplicate lookup values.
3. Load `reference_data.xlsx`.
4. Match `lookup_key` values.
5. Extract full matching rows from reference file.
6. Generate:
   - `mapped_output.csv` (matched records)
   - `unmatched_records.csv` (unmatched keys)
   - `mapping_summary.csv` (summary report)
7. Log execution details in `mapping_log.log`.

---

## 📊 Acceptance Criteria Covered

✔ Only matching rows are fetched  
✔ Output contains all columns from reference Excel  
✔ Output row count equals number of matched values  
✔ Duplicate lookup values are removed  
✔ Unmatched values are reported separately  

---

## ▶️ How To Run

### Step 1: Activate Virtual Environment

Windows:
venv\Scripts\activate

### Step 2: Install Dependencies
pip install pandas openpyxl
### Step 3: Run Mapping Script

python Mapping_Filtering.py
### Step 4: Run Unit Tests

python -m unittest test_mapping.py

All tests should pass before submission.

---

## 🧪 Unit Tests Included

The project contains 5 automated test cases:

- test_total_records  
- test_unique_lookup_values  
- test_no_duplicates  
- test_all_rows_matched  
- test_no_unmatched_values  

These tests validate:

- Total record count
- Duplicate removal
- Matching accuracy
- Unmatched detection
- Acceptance criteria compliance

---

## 🛠 Technologies Used

- Python 3.12
- Pandas
- OpenPyXL
- Unittest
- Logging

---

## 🧠 Key Design Decisions

- `.isin()` is used for efficient filtering of matching lookup keys.
- Duplicate removal ensures no repeated mapped records.
- Logging provides execution traceability.
- Summary reporting improves validation transparency.
- Unit testing ensures reliability and correctness.

---

## 🏁 Conclusion

This implementation fully satisfies the user story requirements by:

- Performing accurate data mapping
- Preserving all reference columns
- Ensuring no duplicate output records
- Providing unmatched reporting
- Validating functionality via automated unit tests

The project is clean, testable, and ready for submission.