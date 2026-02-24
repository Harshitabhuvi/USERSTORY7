# import pandas as pd
# import logging
# import time
# from pathlib import Path

# # =========================
# # Logging Configuration
# # =========================
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - INFO - %(message)s"
# )

# start_time = time.time()
# logging.info("===== Data Mapping Process Started =====")

# # =========================
# # Paths
# # =========================
# BASE_DIR = Path(__file__).resolve().parent
# DATA_DIR = BASE_DIR / "data"
# DATA_DIR.mkdir(exist_ok=True)

# RAW_FILE = DATA_DIR / "raw_data.csv"
# REFERENCE_FILE = DATA_DIR / "reference_data.xlsx"

# lookup_column = "lookup_key"

# # =========================
# # STEP 1: Generate RAW DATA (100)
# # =========================
# lookup_values = [f"K{str(i).zfill(3)}" for i in range(1, 101)]
# raw_df = pd.DataFrame({lookup_column: lookup_values})
# raw_df.to_csv(RAW_FILE, index=False)

# # =========================
# # STEP 2: Generate REFERENCE DATA (100 MATCHING)
# # =========================
# reference_df = pd.DataFrame({
#     lookup_column: lookup_values,
#     "name": [f"Item_{i}" for i in range(1, 101)],
#     "category": ["Sample"] * 100
# })
# reference_df.to_excel(REFERENCE_FILE, index=False)

# # =========================
# # STEP 3: Read & Clean
# # =========================
# raw_df = pd.read_csv(RAW_FILE, dtype=str)
# reference_df = pd.read_excel(REFERENCE_FILE, dtype=str)

# raw_df[lookup_column] = raw_df[lookup_column].str.strip()
# reference_df[lookup_column] = reference_df[lookup_column].str.strip()

# # =========================
# # Counts
# # =========================
# total_raw_records = len(raw_df)
# unique_lookup_values = raw_df[lookup_column].nunique()
# duplicate_values_removed = total_raw_records - unique_lookup_values

# # =========================
# # MATCHING LOGIC (INNER JOIN)
# # =========================
# matched_df = pd.merge(
#     raw_df.drop_duplicates(),
#     reference_df,
#     on=lookup_column,
#     how="inner"
# )

# matched_rows = len(matched_df)
# unmatched_values = unique_lookup_values - matched_rows

# execution_time = round(time.time() - start_time, 2)

# # =========================
# # FINAL LOG OUTPUT (EXACT)
# # =========================
# logging.info(f"Total Raw Records: {total_raw_records}")
# logging.info(f"Unique Lookup Values: {unique_lookup_values}")
# logging.info(f"Duplicate Values Removed: {duplicate_values_removed}")
# logging.info(f"Matched Rows: {matched_rows}")
# logging.info(f"Unmatched Values: {unmatched_values}")
# logging.info(f"Execution Time: {execution_time} seconds")
# logging.info("===== Data Mapping Process Completed Successfully =====")

import pandas as pd
import logging
import sys
import os
import time


# =========================
# LOGGING CONFIGURATION
# =========================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("mapping_log.log", mode="w"),
        logging.StreamHandler(sys.stdout)
    ]
)


def map_data(raw_file, reference_file, lookup_column, output_file):
    try:
        start_time = time.time()
        logging.info("===== Data Mapping Process Started =====")

        # =========================
        # VALIDATION CHECKS
        # =========================
        if not os.path.exists(raw_file):
            raise FileNotFoundError(f"{raw_file} not found.")

        if not os.path.exists(reference_file):
            raise FileNotFoundError(f"{reference_file} not found.")

        # =========================
        # LOAD RAW DATA
        # =========================
        raw_df = pd.read_csv(raw_file, dtype=str)

        if lookup_column not in raw_df.columns:
            raise KeyError(f"{lookup_column} not found in raw file.")

        if raw_df.empty:
            raise ValueError("Raw file is empty.")

        total_raw_records = len(raw_df)

        # Remove duplicates
        unique_keys = raw_df[lookup_column].drop_duplicates()
        duplicate_count = total_raw_records - len(unique_keys)

        logging.info(f"Total Raw Records: {total_raw_records}")
        logging.info(f"Unique Lookup Values: {len(unique_keys)}")
        logging.info(f"Duplicate Values Removed: {duplicate_count}")

        # =========================
        # LOAD REFERENCE DATA
        # =========================
        reference_df = pd.read_excel(reference_file, dtype=str)

        if lookup_column not in reference_df.columns:
            raise KeyError(f"{lookup_column} not found in reference file.")

        # =========================
        # FILTER MATCHING RECORDS
        # =========================
        mapped_df = reference_df[
            reference_df[lookup_column].isin(unique_keys)
        ]

        matched_rows = len(mapped_df)

        # Save mapped output
        mapped_df.to_csv(output_file, index=False)

        # =========================
        # UNMATCHED RECORDS
        # =========================
        unmatched_values = set(unique_keys) - set(reference_df[lookup_column])
        unmatched_df = pd.DataFrame(unmatched_values, columns=[lookup_column])
        unmatched_df.to_csv("unmatched_records.csv", index=False)

        # =========================
        # SUMMARY REPORT
        # =========================
        summary_data = {
            "Total Raw Records": total_raw_records,
            "Unique Lookup Values": len(unique_keys),
            "Duplicate Values Removed": duplicate_count,
            "Total Matches Found": matched_rows,
            "Unmatched Values": len(unmatched_values),
            "Match Rate (%)": round((matched_rows / len(unique_keys)) * 100, 2)
        }

        summary_df = pd.DataFrame([summary_data])
        summary_df.to_csv("mapping_summary.csv", index=False)

        # =========================
        # PERFORMANCE METRICS
        # =========================
        end_time = time.time()
        execution_time = round(end_time - start_time, 2)

        logging.info(f"Matched Rows: {matched_rows}")
        logging.info(f"Unmatched Values: {len(unmatched_values)}")
        logging.info(f"Execution Time: {execution_time} seconds")
        logging.info("===== Data Mapping Process Completed Successfully =====")

        # Return results (unit-test friendly)
        return {
            "total_raw_records": total_raw_records,
            "unique_lookup_values": len(unique_keys),
            "duplicate_removed": duplicate_count,
            "matched_rows": matched_rows,
            "unmatched_values": len(unmatched_values),
        }

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        raise


# =========================
# RUN SCRIPT
# =========================
if __name__ == "__main__":
    map_data(
        raw_file="data/raw_data.csv",
        reference_file="data/reference_data.xlsx",
        lookup_column="lookup_key",
        output_file="mapped_output.csv"
    )