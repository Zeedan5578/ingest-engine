import csv
import uuid
import pandas as pd
from datetime import datetime
from pathlib import Path
import numpy as np
from ..db.connection import get_connection


def load_company_csv(file_path):
    """
    Loads company data from a CSV or Excel file into the test_companies table.
    
    Args:
        file_path (str or Path): Path to the CSV or Excel file containing company data
        
    Returns:
        int: Number of rows loaded
    """
    file_path = Path(file_path)
    
    # Read the file based on extension and prepare data for insertion
    companies_data = []
    
    # Determine file type and read accordingly
    if file_path.suffix.lower() in ['.xlsx', '.xls']:
        # Read Excel file using pandas
        df = pd.read_excel(file_path, dtype=str)  # Read all as strings to handle mixed types
    elif file_path.suffix.lower() == '.csv':
        # Read CSV file using pandas
        df = pd.read_csv(file_path, dtype=str)  # Read all as strings to handle mixed types
    else:
        raise ValueError(f"Unsupported file format: {file_path.suffix}. Only CSV, XLSX, and XLS are supported.")
    
    # Helper function to handle NaN values
    def get_value(row, col):
        """Convert pandas NaN/None to Python None, otherwise return string value."""
        val = row.get(col)
        if pd.isna(val) or val == 'nan' or val == '':
            return None
        return str(val).strip() if str(val).strip() else None
    
    # Convert DataFrame to list of dictionaries with all columns
    for row_num, (_, row) in enumerate(df.iterrows(), start=2):  # Start at 2 since header is row 1
        company_data = {
            'stateCode': get_value(row, 'stateCode'),
            'rocName': get_value(row, 'rocName'),
            'cin': get_value(row, 'cin'),
            'company': get_value(row, 'company'),
            'companyType': get_value(row, 'companyType'),
            'companyOrigin': get_value(row, 'companyOrigin'),
            'registrationNumber': get_value(row, 'registrationNumber'),
            'dateOfIncorporation': get_value(row, 'dateOfIncorporation'),
            'emailAddress': get_value(row, 'emailAddress'),
            'whetherListedOrNot': get_value(row, 'whetherListedOrNot'),
            'companyCategory': get_value(row, 'companyCategory'),
            'companySubcategory': get_value(row, 'companySubcategory'),
            'classOfCompany': get_value(row, 'classOfCompany'),
            'authorisedCapital': get_value(row, 'authorisedCapital'),
            'paidUpCapital': get_value(row, 'paidUpCapital'),
            'contribution': get_value(row, 'contribution'),
            'mainDivision': get_value(row, 'mainDivision'),
            'mainDivisionDescription': get_value(row, 'mainDivisionDescription'),
            'streetAddress': get_value(row, 'streetAddress'),
            'streetAddress2': get_value(row, 'streetAddress2'),
            'city': get_value(row, 'city'),
            'state': get_value(row, 'state'),
            'postalCode': get_value(row, 'postalCode'),
            'addressType': get_value(row, 'addressType'),
            'DirectorDIN': get_value(row, 'DirectorDIN'),
            'DirectorFirstName': get_value(row, 'DirectorFirstName'),
            'DirectorLastName': get_value(row, 'DirectorLastName'),
            'DirectorEmailAddress': get_value(row, 'DirectorEmailAddress'),
            'DirectorMobileNumber': get_value(row, 'DirectorMobileNumber'),
            'DirectorPermanentAddressLine2': get_value(row, 'DirectorPermanentAddressLine2'),
            'DirectorPermanentCity': get_value(row, 'DirectorPermanentCity'),
            'DirectorPermanentState': get_value(row, 'DirectorPermanentState'),
            'DirectorPermanentPincode': get_value(row, 'DirectorPermanentPincode'),
            'DirectorPresentAddressLine2': get_value(row, 'DirectorPresentAddressLine2'),
            'DirectorPresentCity': get_value(row, 'DirectorPresentCity'),
            'DirectorPresentState': get_value(row, 'DirectorPresentState'),
            'DirectorPresentPincode': get_value(row, 'DirectorPresentPincode'),
            'DirectorGender': get_value(row, 'DirectorGender'),
            'DirectorNationality': get_value(row, 'DirectorNationality'),
            'DirectorResidentOfIndia': get_value(row, 'DirectorResidentOfIndia'),
            'DirectorCitizenOfIndia': get_value(row, 'DirectorCitizenOfIndia'),
            'row_number': row_num,
            'is_valid': True,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        companies_data.append(company_data)
    
    # Insert data into test_companies table
    insert_into_test_companies(companies_data)
    
    print(f"Loaded {len(companies_data)} rows from CSV file into test_companies")
    return len(companies_data)


def parse_date(date_str):
    """Parse date string into datetime object."""
    if not date_str or date_str.lower() in ['null', 'n/a', '']:
        return None
    
    # Try common date formats
    date_formats = [
        '%Y-%m-%d',
        '%d/%m/%Y',
        '%m/%d/%Y',
        '%d-%m-%Y',
        '%m-%d-%Y',
        '%Y/%m/%d',
        '%d.%m.%Y',
        '%Y%m%d'
    ]
    
    for fmt in date_formats:
        try:
            return datetime.strptime(date_str.strip(), fmt)
        except ValueError:
            continue
    
    # If no format works, return None
    return None


def parse_numeric(num_str):
    """Parse numeric string into integer or float."""
    if not num_str or num_str.lower() in ['null', 'n/a', '']:
        return None
    
    try:
        # Remove common formatting characters
        clean_str = num_str.replace(',', '').replace('$', '').strip()
        # Check if it's an integer or float
        if '.' in clean_str:
            return float(clean_str)
        else:
            return int(clean_str)
    except ValueError:
        return None


def insert_into_test_companies(companies_data):
    """
    Insert company data into the test_companies table with all CSV columns.
    
    Args:
        companies_data (list): List of dictionaries containing all company data
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            # Prepare SQL for inserting all columns
            insert_sql = """
            INSERT INTO test_companies (
                stateCode, rocName, cin, company, companyType, companyOrigin, 
                registrationNumber, dateOfIncorporation, emailAddress, whetherListedOrNot,
                companyCategory, companySubcategory, classOfCompany, authorisedCapital, 
                paidUpCapital, contribution, mainDivision, mainDivisionDescription,
                streetAddress, streetAddress2, city, state, postalCode, addressType,
                DirectorDIN, DirectorFirstName, DirectorLastName, DirectorEmailAddress,
                DirectorMobileNumber, DirectorPermanentAddressLine2, DirectorPermanentCity,
                DirectorPermanentState, DirectorPermanentPincode, DirectorPresentAddressLine2,
                DirectorPresentCity, DirectorPresentState, DirectorPresentPincode,
                DirectorGender, DirectorNationality, DirectorResidentOfIndia,
                DirectorCitizenOfIndia, row_number, is_valid, created_at, updated_at
            ) VALUES (
                %(stateCode)s, %(rocName)s, %(cin)s, %(company)s, %(companyType)s, %(companyOrigin)s,
                %(registrationNumber)s, %(dateOfIncorporation)s, %(emailAddress)s, %(whetherListedOrNot)s,
                %(companyCategory)s, %(companySubcategory)s, %(classOfCompany)s, %(authorisedCapital)s,
                %(paidUpCapital)s, %(contribution)s, %(mainDivision)s, %(mainDivisionDescription)s,
                %(streetAddress)s, %(streetAddress2)s, %(city)s, %(state)s, %(postalCode)s, %(addressType)s,
                %(DirectorDIN)s, %(DirectorFirstName)s, %(DirectorLastName)s, %(DirectorEmailAddress)s,
                %(DirectorMobileNumber)s, %(DirectorPermanentAddressLine2)s, %(DirectorPermanentCity)s,
                %(DirectorPermanentState)s, %(DirectorPermanentPincode)s, %(DirectorPresentAddressLine2)s,
                %(DirectorPresentCity)s, %(DirectorPresentState)s, %(DirectorPresentPincode)s,
                %(DirectorGender)s, %(DirectorNationality)s, %(DirectorResidentOfIndia)s,
                %(DirectorCitizenOfIndia)s, %(row_number)s, %(is_valid)s, %(created_at)s, %(updated_at)s
            )
            """
            
            # Execute batch insert
            cur.executemany(insert_sql, companies_data)
            conn.commit()


if __name__ == "__main__":
    # For testing purposes
    import sys
    if len(sys.argv) > 1:
        rows_loaded = load_company_csv(sys.argv[1])
        print(f"Loaded {rows_loaded} rows into test_companies")