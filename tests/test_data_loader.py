import pytest
import pandas as pd
import numpy as np
from src.data_loader import clean_and_preprocess
import config

def test_clean_and_preprocess_logic():
    """Create a dummy dataframe and verify that the cleaning function works properly."""
    
    # Dummy raw NASA data
    dummy_data = {
        'YEAR': [2020, 2020],
        'MO': [1, 1],
        'DY': [1, 1],
        'HR': [10, 11],
        'ALLSKY_SFC_SW_DWN': [0.5, -999.0],  # One valid, one missing
        'T2M': [15.0, 16.0],
        'RH2M': [50.0, 55.0],
        'PS': [1010.0, 1011.0],
        'WS2M': [2.0, 3.0],
        'PRECTOTCORR': [0.0, 0.0]
    }
    df_raw = pd.DataFrame(dummy_data)
    
    # Run the cleaning function
    df_clean = clean_and_preprocess(df_raw)
    
    # Assertions (Checks)
    assert isinstance(df_clean.index, pd.DatetimeIndex), "Index should be a DatetimeIndex"
    assert 'irradiance' in df_clean.columns, "Column was not renamed"
    assert pd.isna(df_clean['irradiance'].iloc[1]), "-999 was not converted to NaN"
    assert df_clean['is_day'].iloc[0] == True, "Daytime flag is incorrect"
    assert df_clean['is_day'].iloc[1] == False, "Daytime flag for missing value should be False"
    assert 'hour' in df_clean.columns, "Time features were not created"