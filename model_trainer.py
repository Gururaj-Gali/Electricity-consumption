"""
Model training module for electricity consumption prediction.
Trains and evaluates machine learning models.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib
import os
from typing import Tuple, Dict


class ModelTrainer:
    """Trains and evaluates models for electricity consumption prediction."""
    
    def __init__(self, model_type: str = 'random_forest'):
        """
        Initialize the model trainer.
        
        Args:
            model_type: Type of model to use ('random_forest' or 'linear')
        """
        self.model_type = model_type
        self.model = None
        self.model_params = {}
        
    def create_model(self, **kwargs):
        """Create a model instance based on model_type."""
        if self.model_type == 'random_forest':
            self.model = RandomForestRegressor(
                n_estimators=kwargs.get('n_estimators', 100),
                max_depth=kwargs.get('max_depth', 10),
                min_samples_split=kwargs.get('min_samples_split', 2),
                min_samples_leaf=kwargs.get('min_samples_leaf', 1),
                random_state=kwargs.get('random_state', 42),
                n_jobs=-1
            )
        elif self.model_type == 'linear':
            self.model = LinearRegression()
        else:
            raise ValueError(f"Unknown model type: {self.model_type}")
        
        self.model_params = kwargs
        print(f"Created {self.model_type} model")
    
    def train(self, X_train: pd.DataFrame, y_train: pd.Series):
        """
        Train the model on the training data.
        
        Args:
            X_train: Training features
            y_train: Training target
        """
        if self.model is None:
            self.create_model()
        
        print(f"Training {self.model_type} model...")
        self.model.fit(X_train, y_train)
        print("Model training completed!")
    
    def evaluate(self, X_test: pd.DataFrame, y_test: pd.Series) -> Dict[str, float]:
        """
        Evaluate the model on test data.
        
        Args:
            X_test: Test features
            y_test: Test target
            
        Returns:
            Dictionary with evaluation metrics
        """
        if self.model is None:
            raise ValueError("Model has not been trained yet!")
        
        y_pred = self.model.predict(X_test)
        
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        metrics = {
            'MSE': mse,
            'RMSE': rmse,
            'MAE': mae,
            'R2 Score': r2
        }
        
        print("\nModel Evaluation Metrics:")
        print("-" * 40)
        for metric, value in metrics.items():
            print(f"{metric}: {value:.4f}")
        print("-" * 40)
        
        return metrics
    
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """
        Make predictions on new data.
        
        Args:
            X: Features for prediction
            
        Returns:
            Array of predictions
        """
        if self.model is None:
            raise ValueError("Model has not been trained yet!")
        
        return self.model.predict(X)
    
    def save_model(self, file_path: str = 'electricity_model.pkl'):
        """
        Save the trained model to disk.
        
        Args:
            file_path: Path to save the model
        """
        if self.model is None:
            raise ValueError("No model to save!")
        
        joblib.dump(self.model, file_path)
        print(f"Model saved to {file_path}")
    
    def load_model(self, file_path: str = 'electricity_model.pkl'):
        """
        Load a trained model from disk.
        
        Args:
            file_path: Path to the model file
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Model file not found: {file_path}")
        
        self.model = joblib.load(file_path)
        print(f"Model loaded from {file_path}")
    
    def get_feature_importance(self) -> pd.DataFrame:
        """
        Get feature importance from the trained model.
        
        Returns:
            DataFrame with feature importance
        """
        if self.model is None:
            raise ValueError("Model has not been trained yet!")
        
        if self.model_type != 'random_forest':
            print("Feature importance is only available for Random Forest models")
            return None
        
        importances = self.model.feature_importances_
        feature_names = self.model.feature_names_in_ if hasattr(self.model, 'feature_names_in_') else None
        
        if feature_names is None:
            feature_names = [f'feature_{i}' for i in range(len(importances))]
        
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        }).sort_values('importance', ascending=False)
        
        return importance_df

