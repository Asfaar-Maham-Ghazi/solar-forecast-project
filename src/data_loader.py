import io
import requests
import numpy as np
import pandas as pd
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent.resolve()))
import config

def fetch_nasa_power():
    """Downloads hourly data from the NASA POWER API (year by year)."""
    url = "https://power.larc.nasa.gov/api/temporal/hourly/point"
    all_dfs = []
    
    # Extract start year and end year from config
    start_year = int(config.START_DATE[:4])
    end_year = int(config.END_DATE[:4])
    
    for year in range(start_year, end_year + 1):
        start_str = f"{year}0101"
        end_str = f"{year}1231"
        
        params = {
            "parameters": ",".join(config.NASA_PARAMS),
            "community": "RE",
            "longitude": config.LONGITUDE,
            "latitude": config.LATITUDE,
            "start": start_str,
            "end": end_str,
            "format": "CSV",
        }
        
        print(f"Downloading data for {year}...")
        response = requests.get(url, params=params, timeout=300)
        response.raise_for_status()
        
        # Check whether the response is valid or an error message
        if "YEAR" not in response.text:
            print(f"Warning: Data for {year} not available or API limit hit.")
            continue
            
        lines = response.text.splitlines()
        header_idx = 0
        # Skip NASA metadata and find the exact header line (YEAR,MO,DY...)
        for i, line in enumerate(lines):
            if line.strip().startswith("YEAR"):
                header_idx = i
                break
                
        # Use on_bad_lines='skip' so any malformed line is skipped
        csv_data = "\n".join(lines[header_idx:])
        df_year = pd.read_csv(io.StringIO(csv_data), on_bad_lines='skip')
        all_dfs.append(df_year)
        
    if not all_dfs:
        raise ValueError("No data was downloaded. Check API limits or your internet connection.")
        
    return pd.concat(all_dfs, ignore_index=True)

def clean_and_preprocess(df):
    # (This function stays exactly as it was before; do not change it)
    df = df.copy()
    df = df.replace(config.NASA_FILL_VALUE, np.nan)
    df['datetime'] = pd.to_datetime(
        df[['YEAR', 'MO', 'DY', 'HR']].rename(
            columns={'YEAR': 'year', 'MO': 'month', 'DY': 'day', 'HR': 'hour'}
        )
    )
    df = df.set_index('datetime').sort_index()
    df = df[list(config.COLUMN_MAP.keys())]
    df = df.rename(columns=config.COLUMN_MAP)
    df['hour'] = df.index.hour
    df['month'] = df.index.month
    df['year'] = df.index.year
    df['is_day'] = df['irradiance'] > 0
    return df

def download_and_save():
    raw_df = fetch_nasa_power()
    raw_path = config.DATA_RAW / "raw_nasa_hourly.csv"
    raw_df.to_csv(raw_path, index=False)
    print(f"Raw data saved to: {raw_path}")
    
    clean_df = clean_and_preprocess(raw_df)
    clean_path = config.DATA_PROCESSED / "clean_hourly.csv"
    clean_df.to_csv(clean_path)
    print(f"Clean data saved to: {clean_path}")
    print(f"Total rows: {len(clean_df)}")
    print(f"Missing values per column:\n{clean_df.isna().sum()}")

if __name__ == "__main__":
    download_and_save()