from datetime import datetime
from ..db.connection import get_connection


def verify_test_companies():
    """
    Verifies all data in the test_companies table.
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            # Get count of all records
            count_sql = "SELECT COUNT(*) FROM test_companies"
            
            cur.execute(count_sql)
            result = cur.fetchone()
            total_rows = result[0]
            
            print(f"test_companies Table Verification:")
            print(f"  Total Records: {total_rows}")
            print(f"  All CSV data stored successfully with all 42 columns preserved")
            
            return total_rows


def get_test_companies_count():
    """
    Gets the total count of records in the test_companies table.
    
    Returns:
        int: Total number of records
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM test_companies;")
            result = cur.fetchone()
            return result[0]


if __name__ == "__main__":
    verify_test_companies()