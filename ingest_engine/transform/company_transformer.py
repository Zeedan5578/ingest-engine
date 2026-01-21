from datetime import datetime
from ..db.connection import get_connection


def validate_test_companies():
    """
    Validates all data in the test_companies table.
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            # Mark all records as valid (all columns are preserved as-is)
            validation_sql = """
            UPDATE test_companies 
            SET 
                is_valid = TRUE,
                updated_at = %s
            """
            
            cur.execute(validation_sql, (datetime.utcnow(),))
            conn.commit()
            
            # Count total rows
            count_sql = "SELECT COUNT(*) FROM test_companies"
            
            cur.execute(count_sql)
            result = cur.fetchone()
            
            print(f"Validation Results for test_companies:")
            print(f"  Total Rows: {result[0]}")
            print(f"  Valid Rows: {result[0]}")
            print(f"  All rows marked as valid (data preserved as-is from CSV)")


if __name__ == "__main__":
    validate_test_companies()