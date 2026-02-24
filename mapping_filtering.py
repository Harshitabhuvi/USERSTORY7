import pandas as pd
import logging
import time


def setup_logging():
    """
    Configure logging to console + file.
    Overwrites log file every run.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - INFO - %(message)s",
        handlers=[
            logging.FileHandler("mapping_log.log", mode="w"),
            logging.StreamHandler()
        ]
    )


def run_mapping():
    start_time = time.time()

    logging.info("===== Data Mapping Process Started =====")

    raw_file = "data/raw_data.csv"
    reference_file = "data/reference_data.xlsx"
    output_file = "mapped_output.csv"
    lookup_column = "lookup_key"

    # Load raw data
    raw_df = pd.read_csv(raw_file, dtype=str)
    total_raw_records = len(raw_df)

    unique_keys = raw_df[lookup_column].drop_duplicates()
    duplicate_removed = total_raw_records - len(unique_keys)

    # Load reference data
    reference_df = pd.read_excel(reference_file, dtype=str)

    # Match rows
    matched_df = reference_df[
        reference_df[lookup_column].isin(unique_keys)
    ]
    matched_rows = len(matched_df)

    unmatched_values = len(unique_keys) - matched_rows

    # Save mapped output
    matched_df.to_csv(output_file, index=False)

    execution_time = round(time.time() - start_time, 2)

    # Logging output
    logging.info(f"Total Raw Records: {total_raw_records}")
    logging.info(f"Unique Lookup Values: {len(unique_keys)}")
    logging.info(f"Duplicate Values Removed: {duplicate_removed}")
    logging.info(f"Matched Rows: {matched_rows}")
    logging.info(f"Unmatched Values: {unmatched_values}")
    logging.info(f"Execution Time: {execution_time} seconds")
    logging.info("===== Data Mapping Process Completed Successfully =====")

    # Write summary file (overwrite each run)
    with open("mapping_summary.txt", "w") as f:
        f.write("===== Mapping Summary =====\n")
        f.write(f"Total Raw Records: {total_raw_records}\n")
        f.write(f"Unique Lookup Values: {len(unique_keys)}\n")
        f.write(f"Duplicate Values Removed: {duplicate_removed}\n")
        f.write(f"Matched Rows: {matched_rows}\n")
        f.write(f"Unmatched Values: {unmatched_values}\n")
        f.write(f"Execution Time: {execution_time} seconds\n")

    # Return results for unit testing
    return {
        "total_raw_records": total_raw_records,
        "unique_lookup_values": len(unique_keys),
        "duplicate_removed": duplicate_removed,
        "matched_rows": matched_rows,
        "unmatched_values": unmatched_values,
    }


if __name__ == "__main__":
    setup_logging()
    run_mapping()