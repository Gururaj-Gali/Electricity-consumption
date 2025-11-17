"""
Data processing module for electricity consumption prediction.
Handles data loading, cleaning, and feature engineering.
"""

import pandas as pd
import numpy as np
from typing import Tuple, Optional


class DataProcessor:
    """Processes and prepares data for model training."""
    
    def __init__(self):
        self.scaler = None
        self.feature_columns = ['temperature', 'humidity']
        self.target_column = 'electricity_consumption'
    
    def load_data(self, file_path: str) -> pd.DataFrame:
        """
        Load data from CSV file.
        
        Args:
            file_path: Path to the CSV file
            
        Returns:
            DataFrame with the loaded data
        """
        try:
            df = pd.read_csv(file_path)
            print(f"Data loaded successfully. Shape: {df.shape}")
            return df
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {file_path}")
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean the dataset by handling missing values and outliers.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Cleaned DataFrame
        """
        df = df.copy()
        
        # Check for required columns
        required_cols = self.feature_columns + [self.target_column]
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Remove duplicates
        initial_shape = df.shape[0]
        df = df.drop_duplicates()
        print(f"Removed {initial_shape - df.shape[0]} duplicate rows")
        
        # Handle missing values
        missing_before = df.isnull().sum().sum()
        df = df.dropna()
        print(f"Removed {missing_before} missing values")
        
        # Remove outliers using IQR method
        for col in required_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        
        print(f"Final data shape after cleaning: {df.shape}")
        return df
    
    def create_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Create additional features from existing data.
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with additional features
        """
        df = df.copy()
        
        # Create time-based features if date column exists
        if 'date' in df.columns or 'timestamp' in df.columns:
            date_col = 'date' if 'date' in df.columns else 'timestamp'
            df[date_col] = pd.to_datetime(df[date_col])
            df['hour'] = df[date_col].dt.hour
            df['day_of_week'] = df[date_col].dt.dayofweek
            df['month'] = df[date_col].dt.month
            self.feature_columns.extend(['hour', 'day_of_week', 'month'])
        
        # Create interaction features
        df['temp_humidity_interaction'] = df['temperature'] * df['humidity']
        self.feature_columns.append('temp_humidity_interaction')
        
        # Create polynomial features
        df['temperature_squared'] = df['temperature'] ** 2
        df['humidity_squared'] = df['humidity'] ** 2
        self.feature_columns.extend(['temperature_squared', 'humidity_squared'])
        
        return df
    
    def prepare_data(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
        """
        Prepare data for model training by selecting features and target.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Tuple of (features, target)
        """
        # Ensure all feature columns exist
        available_features = [col for col in self.feature_columns if col in df.columns]
        
        X = df[available_features]
        y = df[self.target_column]
        
        return X, y
    
    def split_data(self, X: pd.DataFrame, y: pd.Series, 
                   test_size: float = 0.2, random_state: int = 42) -> Tuple:
        """
        Split data into training and testing sets.
        
        Args:
            X: Features
            y: Target
            test_size: Proportion of data for testing
            random_state: Random seed
            
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        from sklearn.model_selection import train_test_split
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )
        
        print(f"Training set size: {X_train.shape[0]}")
        print(f"Testing set size: {X_test.shape[0]}")
        
        return X_train, X_test, y_train, y_test

