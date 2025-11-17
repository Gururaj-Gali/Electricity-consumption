"""
Generate sample data for electricity consumption prediction.
Creates synthetic data with realistic relationships between temperature,
humidity, and electricity consumption.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def generate_sample_data(n_samples: int = 1000, 
                         start_date: str = '2023-01-01',
                         output_file: str = 'electricity_data.csv') -> pd.DataFrame:
    """
    Generate sample electricity consumption data.
    
    Args:
        n_samples: Number of samples to generate
        start_date: Starting date for the data
        output_file: Output CSV file path
        
    Returns:
        DataFrame with generated data
    """
    np.random.seed(42)
    
    # Generate dates
    start = pd.to_datetime(start_date)
    dates = [start + timedelta(days=i) for i in range(n_samples)]
    
    # Generate temperature (seasonal pattern)
    days = np.arange(n_samples)
    temperature_base = 20 + 10 * np.sin(2 * np.pi * days / 365)  # Seasonal variation
    temperature = temperature_base + np.random.normal(0, 3, n_samples)
    temperature = np.clip(temperature, -5, 40)  # Reasonable temperature range
    
    # Generate humidity (inverse relationship with temperature)
    humidity_base = 60 - 0.5 * (temperature - 20)  # Higher temp = lower humidity
    humidity = humidity_base + np.random.normal(0, 10, n_samples)
    humidity = np.clip(humidity, 20, 100)  # Reasonable humidity range
    
    # Generate electricity consumption
    # Base consumption with seasonal variation
    base_consumption = 100 + 30 * np.sin(2 * np.pi * days / 365)
    
    # Temperature effect (more AC/heating needed at extremes)
    temp_effect = 2 * np.abs(temperature - 22)  # Optimal around 22°C
    
    # Humidity effect (higher humidity may increase consumption)
    humidity_effect = 0.5 * (humidity - 50)
    
    # Interaction effect
    interaction_effect = 0.1 * temperature * humidity / 100
    
    # Random noise
    noise = np.random.normal(0, 10, n_samples)
    
    # Combine all effects
    electricity_consumption = (base_consumption + 
                              temp_effect + 
                              humidity_effect + 
                              interaction_effect + 
                              noise)
    
    # Ensure positive values
    electricity_consumption = np.maximum(electricity_consumption, 20)
    
    # Create DataFrame
    df = pd.DataFrame({
        'date': dates,
        'temperature': temperature,
        'humidity': humidity,
        'electricity_consumption': electricity_consumption
    })
    
    # Round values for readability
    df['temperature'] = df['temperature'].round(2)
    df['humidity'] = df['humidity'].round(2)
    df['electricity_consumption'] = df['electricity_consumption'].round(2)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"Sample data generated and saved to {output_file}")
    print(f"Data shape: {df.shape}")
    print(f"\nData preview:")
    print(df.head())
    print(f"\nData statistics:")
    print(df.describe())
    
    return df


if __name__ == '__main__':
    # Generate sample data
    generate_sample_data(n_samples=1000, output_file='electricity_data.csv')

