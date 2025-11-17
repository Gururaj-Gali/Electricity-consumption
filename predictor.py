"""
Prediction module for future electricity consumption forecasting.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from model_trainer import ModelTrainer


class ElectricityPredictor:
    """Predicts future electricity consumption based on temperature and humidity."""
    
    def __init__(self, model_path: str = 'electricity_model.pkl'):
        """
        Initialize the predictor with a trained model.
        
        Args:
            model_path: Path to the saved model file
        """
        self.model_trainer = ModelTrainer()
        self.model_trainer.load_model(model_path)
        self.feature_columns = None
    
    def predict_single(self, temperature: float, humidity: float, 
                      hour: Optional[int] = None, 
                      day_of_week: Optional[int] = None,
                      month: Optional[int] = None) -> float:
        """
        Predict electricity consumption for a single data point.
        
        Args:
            temperature: Temperature value
            humidity: Humidity value
            hour: Hour of day (optional)
            day_of_week: Day of week (0-6, optional)
            month: Month (1-12, optional)
            
        Returns:
            Predicted electricity consumption
        """
        # Create feature dictionary
        features = {
            'temperature': temperature,
            'humidity': humidity,
            'temp_humidity_interaction': temperature * humidity,
            'temperature_squared': temperature ** 2,
            'humidity_squared': humidity ** 2
        }
        
        # Add time-based features if provided
        if hour is not None:
            features['hour'] = hour
        if day_of_week is not None:
            features['day_of_week'] = day_of_week
        if month is not None:
            features['month'] = month
        
        # Convert to DataFrame
        df = pd.DataFrame([features])
        
        # Predict
        prediction = self.model_trainer.predict(df)
        
        return float(prediction[0])
    
    def predict_batch(self, data: pd.DataFrame) -> np.ndarray:
        """
        Predict electricity consumption for multiple data points.
        
        Args:
            data: DataFrame with temperature and humidity columns
            
        Returns:
            Array of predictions
        """
        # Ensure required columns exist
        required_cols = ['temperature', 'humidity']
        missing_cols = [col for col in required_cols if col not in data.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Create features
        data = data.copy()
        data['temp_humidity_interaction'] = data['temperature'] * data['humidity']
        data['temperature_squared'] = data['temperature'] ** 2
        data['humidity_squared'] = data['humidity'] ** 2
        
        # Add time features if date column exists
        if 'date' in data.columns or 'timestamp' in data.columns:
            date_col = 'date' if 'date' in data.columns else 'timestamp'
            data[date_col] = pd.to_datetime(data[date_col])
            data['hour'] = data[date_col].dt.hour
            data['day_of_week'] = data[date_col].dt.dayofweek
            data['month'] = data[date_col].dt.month
        
        # Get feature columns that the model expects
        # We'll use the model's feature names if available
        if hasattr(self.model_trainer.model, 'feature_names_in_'):
            feature_cols = self.model_trainer.model.feature_names_in_
        else:
            # Default feature columns
            feature_cols = ['temperature', 'humidity', 'temp_humidity_interaction',
                          'temperature_squared', 'humidity_squared']
            if 'hour' in data.columns:
                feature_cols.append('hour')
            if 'day_of_week' in data.columns:
                feature_cols.append('day_of_week')
            if 'month' in data.columns:
                feature_cols.append('month')
        
        # Select only the features the model expects
        available_features = [col for col in feature_cols if col in data.columns]
        X = data[available_features]
        
        # Predict
        predictions = self.model_trainer.predict(X)
        
        return predictions
    
    def predict_future(self, future_temperatures: List[float], 
                      future_humidities: List[float],
                      start_date: Optional[str] = None) -> pd.DataFrame:
        """
        Predict electricity consumption for future dates.
        
        Args:
            future_temperatures: List of future temperature values
            future_humidities: List of future humidity values
            start_date: Starting date for predictions (optional)
            
        Returns:
            DataFrame with predictions
        """
        if len(future_temperatures) != len(future_humidities):
            raise ValueError("Temperature and humidity lists must have the same length")
        
        # Create DataFrame
        data = pd.DataFrame({
            'temperature': future_temperatures,
            'humidity': future_humidities
        })
        
        # Add date column if provided
        if start_date:
            dates = pd.date_range(start=start_date, periods=len(future_temperatures), freq='D')
            data['date'] = dates
        
        # Make predictions
        predictions = self.predict_batch(data)
        data['predicted_consumption'] = predictions
        
        return data

