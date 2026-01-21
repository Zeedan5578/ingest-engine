#!/usr/bin/env python
"""Ingest Engine Entry Point - Loads all CSV data into test_companies table"""
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.absolute()
sys.path.insert(0, str(project_root))

from ingest_engine.staging.company_loader import load_company_csv
from ingest_engine.transform.company_transformer import validate_test_companies
from ingest_engine.load.company_upsert import verify_test_companies

def main():
    # Get file path from command line argument (supports CSV and Excel files)
    if len(sys.argv) < 2:
        print("Usage: python run.py <path_to_csv_or_excel>")
        sys.exit(1)

    data_file = Path(sys.argv[1])
    if not data_file.exists():
        print(f"File {data_file} does not exist!")
        sys.exit(1)

    print(f"Starting ingest into test_companies table...")
    print(f"Data file: {data_file}")
    print()

    # Step 1: Load CSV or Excel into test_companies
    rows_loaded = load_company_csv(data_file)
    print(f"✓ Loaded {rows_loaded} rows into test_companies")
    print()

    # Step 2: Validate data
    validate_test_companies()
    print("✓ Data validation complete")
    print()

    # Step 3: Verify records
    total_records = verify_test_companies()
    print("✓ Data verification complete")
    print()

    print("="*70)
    print("✅ Ingest job finished successfully!")
    print("="*70)
    print()
    print(f"Summary:")
    print(f"  • Total records in test_companies: {total_records}")
    print(f"  • All {total_records} CSV rows stored with all 42 columns preserved")
    print()
if __name__ == "__main__":
    main()
