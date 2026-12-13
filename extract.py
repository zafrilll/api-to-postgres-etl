
import requests
import pandas as pd


# ==========================================
# 1. API CONFIGURATION
# ==========================================

API_URL = "https://jsonplaceholder.typicode.com/posts"


# ==========================================
# 2. EXTRACT DATA FROM API
# ==========================================

def extract_data():

    print("Connecting to API...")

    try:
        response = requests.get(API_URL, timeout=30)

        # Check whether HTTP request was successful
        response.raise_for_status()

        # Convert JSON response into Python data
        data = response.json()

        print(f"Successfully extracted {len(data)} records")

        return data

    except requests.exceptions.RequestException as error:

        print(f"API request failed: {error}")

        return []


# ==========================================
# 3. TRANSFORM DATA
# ==========================================

def transform_data(data):

    print("\nTransforming data...")

    # Convert list of dictionaries into DataFrame
    df = pd.DataFrame(data)

    print("Data transformation completed")

    return df


# ==========================================
# 4. DATA QUALITY CHECKS
# ==========================================

def validate_data(df):

    print("\n========== DATA QUALITY CHECKS ==========")

    # Check dataset dimensions
    print("\nDataset shape:")
    print(df.shape)

    # Check missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Check duplicate records
    print("\nDuplicate records:")
    print(df.duplicated().sum())

    # Check column data types
    print("\nColumn data types:")
    print(df.dtypes)

    print("\n========== VALIDATION COMPLETED ==========")


# ==========================================
# 5. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    # STEP 1: EXTRACT
    posts = extract_data()

    if posts:

        # Inspect Python data types
        print("\nPython data types:")
        print(type(posts))
        print(type(posts[0]))

        # STEP 2: TRANSFORM
        df = transform_data(posts)

        # STEP 3: DATA QUALITY CHECKS
        validate_data(df)

        # Display first 5 records
        print("\nFirst 5 records:")
        print(df.head())

        # Display dataset information
        print("\nDataset information:")
        df.info()

    else:

        print("\nNo data available. Pipeline stopped.")
